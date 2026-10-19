from __future__ import annotations

import argparse
from collections import defaultdict, deque
from dataclasses import asdict
from datetime import datetime, timezone
from decimal import Decimal
import hashlib
import hmac
from http import HTTPStatus
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import logging
import mimetypes
import os
from pathlib import Path
import secrets
import sys
import threading
import time
from typing import Any
from urllib.parse import unquote, urlparse
import uuid

from .report import generate_report
from .executive_outputs import bind_executive_outputs, load_executive_output_registry
from .qer import evaluate_qualified_outputs, evaluate_relationship_states
from .respondent_language import bind_direct_es4_outputs, load_direct_es4_language_projection
from .store import AssessmentRecord, AssessmentStore, Conflict, NotFound


ROOT = Path(__file__).resolve().parents[1]
SERVER_ROOT = ROOT / "server"
CLOSED_ENGINE_ROOT = SERVER_ROOT / "closed_engine"
sys.path.insert(0, str(CLOSED_ENGINE_ROOT))

from pfi_engine import AssessmentError, PFIEngine  # noqa: E402


LOGGER = logging.getLogger("pfi")
MAX_BODY_BYTES = 96 * 1024
SESSION_COOKIE = "pfi_session"
BASE_PATH = "/pfi"
QUESTIONNAIRE_VERSION = "43q-v0.7.4"
EXPECTED_ENGINE_SHA256 = "3468311600ec2606ad51b547f4d52b0a2bcf92114c96a2f33eda992cdee601c9"
EXPECTED_REGISTRY_SHA256 = "3df9f1bb3e59b5863a295939cb4356eafa829c9b32bd95bc8900274a2b4caa56"


def verified_hash(path: Path, expected: str, label: str) -> str:
    if not path.is_file():
        raise ValueError(f"Required closed {label} file is missing.")
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if not hmac.compare_digest(actual, expected):
        raise ValueError(f"Closed {label} integrity verification failed.")
    return actual


class RateLimiter:
    def __init__(self, limit: int, window_seconds: int = 60):
        self.limit = limit
        self.window = window_seconds
        self.events: dict[str, deque[float]] = defaultdict(deque)
        self.lock = threading.Lock()

    def allow(self, key: str) -> bool:
        now = time.monotonic()
        with self.lock:
            queue = self.events[key]
            while queue and queue[0] <= now - self.window:
                queue.popleft()
            if len(queue) >= self.limit:
                return False
            queue.append(now)
            return True


class PFIApplication:
    def __init__(self, *, database_path: Path, static_root: Path, secret: str, dev: bool = False):
        if len(secret) < 32:
            raise ValueError("PFI_SESSION_SECRET must contain at least 32 characters.")
        self.store = AssessmentStore(database_path)
        self.static_root = static_root
        self.secret = secret.encode("utf-8")
        self.dev = dev
        engine_path = CLOSED_ENGINE_ROOT / "pfi_engine" / "engine.py"
        registry_path = CLOSED_ENGINE_ROOT / "pfi_registry_v1.1.1.json"
        self.engine_sha256 = verified_hash(engine_path, EXPECTED_ENGINE_SHA256, "Phase 2 engine")
        self.registry_sha256 = verified_hash(registry_path, EXPECTED_REGISTRY_SHA256, "registry")
        self.engine = PFIEngine(registry_path)
        self.executive_output_registry = load_executive_output_registry()
        self.direct_es4_language_projection = load_direct_es4_language_projection()
        self.questions = json.loads((SERVER_ROOT / "data" / "questions_43.json").read_text(encoding="utf-8"))
        self.question_by_id = {item["construct_id"]: item for item in self.questions}
        self.dimensions = list(self.engine.dimensions.values())
        self.rate_limiter = RateLimiter(int(os.environ.get("PFI_RATE_LIMIT_PER_MINUTE", "180")))
        if len(self.questions) != 43 or set(self.question_by_id) != set(self.engine.constructs):
            raise ValueError("Questionnaire and closed engine registry do not bind exactly to 43 constructs.")
        for question in self.questions:
            construct = self.engine.constructs[question["construct_id"]]
            actual = [option["value"] for option in question["options"]]
            expected = [option["level"] for option in construct["response_anchors"]]
            if actual != expected:
                raise ValueError(f"Questionnaire level binding drift for {question['construct_id']}.")

    def session_hash(self, session_id: str) -> str:
        return hmac.new(self.secret, session_id.encode("ascii"), hashlib.sha256).hexdigest()

    def csrf(self, session_id: str) -> str:
        return hmac.new(self.secret, f"csrf:{session_id}".encode("ascii"), hashlib.sha256).hexdigest()

    def respondent_result(self, result: dict[str, Any]) -> dict[str, Any]:
        respondent_qes = []
        for evidence in result["qes"]:
            item = dict(evidence)
            if item["response_state"] == "numeric":
                level = item["level"]
                question = self.question_by_id[item["construct_id"]]
                option = question["options"][level]
                if option["value"] != level:
                    raise ValueError(f"Questionnaire level binding drift for {item['construct_id']}.")
                item["anchor_text"] = option["text"]
            else:
                item["anchor_text"] = None
            respondent_qes.append(item)
        return {**result, "qes": respondent_qes}

    def canonical_result(self, assessment_id: str, engine_result: dict[str, Any], completed_at: str) -> dict[str, Any]:
        return self.respondent_result({
            **engine_result,
            "published_dimension_results": {
                code: self.engine.publish_midpoint_exceedance(Decimal(str(value)))
                for code, value in engine_result["dimension_results"].items()
            },
            "assessment_id": assessment_id,
            "completed_at": completed_at,
            "questionnaire_version": QUESTIONNAIRE_VERSION,
            "engine_sha256": self.engine_sha256,
            "registry_sha256": self.registry_sha256,
        })


class PFIRequestHandler(BaseHTTPRequestHandler):
    server_version = "PFI/1.0"

    @property
    def app(self) -> PFIApplication:
        return self.server.app  # type: ignore[attr-defined]

    def log_message(self, format: str, *args: Any) -> None:
        LOGGER.info(
            "request",
            extra={
                "method": self.command,
                "path": urlparse(self.path).path,
                "remote": self.client_address[0],
                "status_message": format % args,
            },
        )

    def _security_headers(self) -> None:
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "strict-origin-when-cross-origin")
        self.send_header("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
        self.send_header(
            "Content-Security-Policy",
            "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; "
            "font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'",
        )
        self.send_header("Cache-Control", "no-store" if "/api/" in self.path else "public, max-age=300")

    def end_headers(self) -> None:
        self._security_headers()
        super().end_headers()

    def _json(self, value: Any, status: int = 200, *, cookie: str | None = None) -> None:
        body = json.dumps(value, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        if cookie:
            self.send_header("Set-Cookie", cookie)
        self.end_headers()
        self.wfile.write(body)

    def _error(self, status: int, code: str, message: str) -> None:
        self._json({"error": {"code": code, "message": message}}, status)

    def _session(self, *, create: bool = False) -> tuple[str | None, str | None]:
        cookie = SimpleCookie(self.headers.get("Cookie", ""))
        morsel = cookie.get(SESSION_COOKIE)
        session_id = morsel.value if morsel and len(morsel.value) == 43 else None
        set_cookie = None
        if not session_id and create:
            session_id = secrets.token_urlsafe(32)
            secure = "" if self.app.dev else "; Secure"
            set_cookie = (
                f"{SESSION_COOKIE}={session_id}; Path={BASE_PATH}; HttpOnly; SameSite=Lax; "
                f"Max-Age=2592000{secure}"
            )
        return session_id, set_cookie

    def _require_session(self) -> tuple[str, str]:
        session_id, _ = self._session()
        if not session_id:
            raise PermissionError("Your assessment session is unavailable. Start or resume from this browser.")
        return session_id, self.app.session_hash(session_id)

    def _require_csrf(self, session_id: str) -> None:
        supplied = self.headers.get("X-PFI-CSRF", "")
        if not hmac.compare_digest(supplied, self.app.csrf(session_id)):
            raise PermissionError("The request could not be verified. Refresh and try again.")

    def _read_json(self) -> dict[str, Any]:
        try:
            size = int(self.headers.get("Content-Length", "0"))
        except ValueError as exc:
            raise ValueError("Invalid Content-Length.") from exc
        if size <= 0 or size > MAX_BODY_BYTES:
            raise ValueError("Request body is missing or too large.")
        if not self.headers.get("Content-Type", "").lower().startswith("application/json"):
            raise ValueError("Content-Type must be application/json.")
        try:
            value = json.loads(self.rfile.read(size))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ValueError("Request body must be valid JSON.") from exc
        if not isinstance(value, dict):
            raise ValueError("Request body must be a JSON object.")
        return value

    @staticmethod
    def _assessment_payload(record: AssessmentRecord) -> dict[str, Any]:
        return {
            "id": record.id,
            "status": record.status,
            "responses": record.responses,
            "version": record.version,
            "createdAt": record.created_at,
            "updatedAt": record.updated_at,
            "completedAt": record.completed_at,
            "completedCount": len(record.responses),
        }

    def _validate_draft_response(self, construct_id: str, response: Any) -> Any:
        question = self.app.question_by_id.get(construct_id)
        if not question:
            raise ValueError("Unknown assessment construct.")
        if not isinstance(response, dict) or set(response) - {"state", "level", "path"}:
            raise ValueError("Response must use the canonical state, level and optional path fields.")
        state = response.get("state")
        if state == "structural_na":
            if not question["structural_na_allowed"] or construct_id not in {"BL1", "BL2"}:
                raise ValueError("Structural N/A is not authorized for this construct.")
            if set(response) != {"state"}:
                raise ValueError("Structural N/A cannot carry a score or response path.")
            return {"state": "structural_na"}
        if state != "numeric" or isinstance(response.get("level"), bool) or response.get("level") not in range(6):
            raise ValueError("Numeric responses require one governed level from 0 through 5.")
        normalized: dict[str, Any] = {"state": "numeric", "level": response["level"]}
        path = response.get("path")
        if path is not None:
            if not question["intentional_choice_eligible"] or construct_id not in {"NS1", "NS2", "NS3"}:
                raise ValueError("Intentional Choice is not authorized for this construct.")
            if path not in {"capability", "intentional_choice"}:
                raise ValueError("Unknown response path.")
            if path == "intentional_choice" and response["level"] < 3:
                raise ValueError("Intentional Choice cannot recode Levels 0 through 2.")
            normalized["path"] = path
        return normalized

    def do_GET(self) -> None:
        started = time.monotonic()
        path = unquote(urlparse(self.path).path)
        try:
            if not self.app.rate_limiter.allow(self.client_address[0]):
                return self._error(429, "rate_limited", "Too many requests. Try again shortly.")
            if path == "/healthz":
                return self._json({"status": "ok", "service": "pfi"})
            if path == "/readyz":
                self.app.engine.validate_registry()
                return self._json({"status": "ready", "engineVersion": "0.4.0"})
            if path == f"{BASE_PATH}/api/session":
                session_id, cookie = self._session(create=True)
                assert session_id
                latest = self.app.store.latest(self.app.session_hash(session_id))
                return self._json(
                    {
                        "csrfToken": self.app.csrf(session_id),
                        "latestAssessment": self._assessment_payload(latest) if latest else None,
                    },
                    cookie=cookie,
                )
            if path == f"{BASE_PATH}/api/questionnaire":
                return self._json(
                    {
                        "version": QUESTIONNAIRE_VERSION,
                        "dimensions": self.app.dimensions,
                        "questions": self.app.questions,
                    }
                )
            if path.startswith(f"{BASE_PATH}/api/assessments/"):
                _, session_hash = self._require_session()
                assessment_id = path.rsplit("/", 1)[-1]
                record = self.app.store.get(assessment_id, session_hash)
                return self._json(self._assessment_payload(record))
            if path.startswith(f"{BASE_PATH}/api/results/") and path.endswith("/report.pdf"):
                _, session_hash = self._require_session()
                assessment_id = path.removesuffix("/report.pdf").rsplit("/", 1)[-1]
                record = self.app.store.get(assessment_id, session_hash)
                if record.status != "complete" or not record.result or not record.completed_at:
                    return self._error(409, "result_unavailable", "Complete the assessment before generating a report.")
                pdf = generate_report(self.app.respondent_result(record.result), self.app.dimensions, record.id, record.completed_at)
                self.send_response(200)
                self.send_header("Content-Type", "application/pdf")
                self.send_header("Content-Disposition", f'attachment; filename="PFI-Report-{record.id[:8].upper()}.pdf"')
                self.send_header("Content-Length", str(len(pdf)))
                self.send_header("ETag", hashlib.sha256(pdf).hexdigest())
                self.end_headers()
                self.wfile.write(pdf)
                return
            if path.startswith(f"{BASE_PATH}/api/results/"):
                _, session_hash = self._require_session()
                assessment_id = path.rsplit("/", 1)[-1]
                record = self.app.store.get(assessment_id, session_hash)
                if record.status != "complete" or not record.result:
                    return self._error(409, "result_unavailable", "Complete the assessment before viewing results.")
                return self._json(self.app.respondent_result(record.result))
            return self._serve_static(path)
        except PermissionError as exc:
            self._error(403, "session_invalid", str(exc))
        except NotFound as exc:
            self._error(404, "not_found", str(exc))
        except Exception:
            LOGGER.exception("unhandled GET failure", extra={"path": path, "elapsed_ms": int((time.monotonic() - started) * 1000)})
            self._error(500, "internal_error", "The request could not be completed.")

    def do_POST(self) -> None:
        self._handle_mutation("POST")

    def do_PUT(self) -> None:
        self._handle_mutation("PUT")

    def _handle_mutation(self, method: str) -> None:
        started = time.monotonic()
        path = unquote(urlparse(self.path).path)
        try:
            if not self.app.rate_limiter.allow(self.client_address[0]):
                return self._error(429, "rate_limited", "Too many requests. Try again shortly.")
            session_id, session_hash = self._require_session()
            self._require_csrf(session_id)
            if method == "POST" and path == f"{BASE_PATH}/api/assessments":
                payload = self._read_json()
                if payload:
                    raise ValueError("New assessment requests do not accept additional fields.")
                record = self.app.store.create(str(uuid.uuid4()), session_hash)
                return self._json(self._assessment_payload(record), 201)
            if method == "PUT" and "/responses/" in path and path.startswith(f"{BASE_PATH}/api/assessments/"):
                payload = self._read_json()
                if set(payload) != {"response", "version"} or not isinstance(payload["version"], int):
                    raise ValueError("Response writes require response and version.")
                prefix, construct_id = path.rsplit("/responses/", 1)
                assessment_id = prefix.rsplit("/", 1)[-1]
                response = self._validate_draft_response(construct_id, payload["response"])
                record = self.app.store.save_response(
                    assessment_id,
                    session_hash,
                    construct_id,
                    response,
                    payload["version"],
                )
                return self._json(self._assessment_payload(record))
            if method == "POST" and path.endswith("/submit") and path.startswith(f"{BASE_PATH}/api/assessments/"):
                payload = self._read_json()
                if set(payload) != {"version"} or not isinstance(payload["version"], int):
                    raise ValueError("Submission requires the current assessment version.")
                assessment_id = path.removesuffix("/submit").rsplit("/", 1)[-1]
                record = self.app.store.get(assessment_id, session_hash)
                if record.status == "complete" and record.result:
                    return self._json(self.app.respondent_result(record.result))
                if len(record.responses) != 43:
                    raise ValueError(f"All 43 questions are required; {len(record.responses)} are complete.")
                relationship_states = evaluate_relationship_states(record.responses)
                engine_result = self.app.engine.evaluate_request(
                    {"responses": record.responses, "relationship_states": relationship_states}
                )
                engine_result = bind_executive_outputs(
                    engine_result,
                    evaluate_qualified_outputs(record.responses),
                    self.app.executive_output_registry,
                )
                engine_result = bind_direct_es4_outputs(
                    engine_result,
                    self.app.direct_es4_language_projection,
                )
                completed_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
                canonical = self.app.canonical_result(assessment_id, engine_result, completed_at)
                completed = self.app.store.complete(assessment_id, session_hash, payload["version"], canonical)
                return self._json(completed.result)
            return self._error(404, "not_found", "Route not found.")
        except PermissionError as exc:
            self._error(403, "csrf_or_session_invalid", str(exc))
        except NotFound as exc:
            self._error(404, "not_found", str(exc))
        except Conflict as exc:
            self._error(409, "conflict", str(exc))
        except (ValueError, AssessmentError) as exc:
            self._error(400, "invalid_request", str(exc))
        except Exception:
            LOGGER.exception("unhandled mutation failure", extra={"method": method, "path": path, "elapsed_ms": int((time.monotonic() - started) * 1000)})
            self._error(500, "internal_error", "The request could not be completed.")

    def _serve_static(self, path: str) -> None:
        if path == "/":
            self.send_response(308)
            self.send_header("Location", f"{BASE_PATH}/")
            self.end_headers()
            return
        if not path.startswith(BASE_PATH):
            return self._error(404, "not_found", "Route not found.")
        relative = path[len(BASE_PATH):].lstrip("/")
        candidate = (self.app.static_root / relative).resolve()
        static_root = self.app.static_root.resolve()
        if static_root not in candidate.parents and candidate != static_root:
            return self._error(404, "not_found", "Route not found.")
        if candidate.is_file():
            return self._file(candidate)
        if "." not in Path(relative).name:
            index = static_root / "index.html"
            if index.is_file():
                return self._file(index)
        self._error(404, "not_found", "Route not found.")

    def _file(self, path: Path) -> None:
        body = path.read_bytes()
        content_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        if path.suffix == ".js":
            content_type = "text/javascript"
        self.send_response(200)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8" if content_type.startswith(("text/", "application/javascript")) else content_type)
        self.send_header("Content-Length", str(len(body)))
        if path.name != "index.html":
            self.send_header("Cache-Control", "public, max-age=31536000, immutable")
        self.end_headers()
        self.wfile.write(body)


class PFIServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True

    def __init__(self, address: tuple[str, int], app: PFIApplication):
        self.app = app
        super().__init__(address, PFIRequestHandler)


def create_application(*, dev: bool = False, database_path: Path | None = None, static_root: Path | None = None) -> PFIApplication:
    secret = os.environ.get("PFI_SESSION_SECRET")
    if not secret:
        if not dev:
            raise ValueError("PFI_SESSION_SECRET is required outside development.")
        secret = "development-only-secret-change-before-production"
    return PFIApplication(
        database_path=database_path or Path(os.environ.get("PFI_DATABASE_PATH", ROOT / "data" / "pfi.sqlite3")),
        static_root=static_root or Path(os.environ.get("PFI_STATIC_ROOT", ROOT / "dist" / "pfi")),
        secret=secret,
        dev=dev,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="PFI production application server")
    parser.add_argument("--host", default=os.environ.get("PFI_HOST", "127.0.0.1"))
    parser.add_argument("--port", type=int, default=int(os.environ.get("PORT", "8765")))
    parser.add_argument("--dev", action="store_true")
    args = parser.parse_args()
    logging.basicConfig(level=os.environ.get("LOG_LEVEL", "INFO"), format="%(asctime)s %(levelname)s %(name)s %(message)s")
    app = create_application(dev=args.dev)
    server = PFIServer((args.host, args.port), app)
    LOGGER.info("PFI server ready on %s:%s", args.host, args.port)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
