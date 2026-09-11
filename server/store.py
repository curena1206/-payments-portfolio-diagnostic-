from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
import json
from pathlib import Path
import sqlite3
import threading
from typing import Any, Iterator


class StoreError(RuntimeError):
    pass


class NotFound(StoreError):
    pass


class Conflict(StoreError):
    pass


@dataclass(frozen=True)
class AssessmentRecord:
    id: str
    status: str
    responses: dict[str, Any]
    result: dict[str, Any] | None
    version: int
    created_at: str
    updated_at: str
    completed_at: str | None


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class AssessmentStore:
    """Small transactional SQLite repository with session-scoped ownership."""

    def __init__(self, database_path: str | Path):
        self.path = str(database_path)
        Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        self._schema_lock = threading.Lock()
        self._initialize()

    @contextmanager
    def connection(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(self.path, timeout=10)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        connection.execute("PRAGMA journal_mode = WAL")
        try:
            yield connection
        finally:
            connection.close()

    def _initialize(self) -> None:
        with self._schema_lock, self.connection() as connection:
            connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS assessments (
                    id TEXT PRIMARY KEY,
                    session_hash TEXT NOT NULL,
                    status TEXT NOT NULL CHECK(status IN ('in_progress','complete')),
                    responses_json TEXT NOT NULL,
                    result_json TEXT,
                    version INTEGER NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    completed_at TEXT
                );
                CREATE INDEX IF NOT EXISTS assessments_session_updated
                    ON assessments(session_hash, updated_at DESC);
                CREATE TABLE IF NOT EXISTS schema_migrations (
                    version INTEGER PRIMARY KEY,
                    applied_at TEXT NOT NULL
                );
                """
            )
            connection.execute(
                "INSERT OR IGNORE INTO schema_migrations(version, applied_at) VALUES (1, ?)",
                (utc_now(),),
            )
            connection.commit()

    @staticmethod
    def _record(row: sqlite3.Row) -> AssessmentRecord:
        return AssessmentRecord(
            id=row["id"],
            status=row["status"],
            responses=json.loads(row["responses_json"]),
            result=json.loads(row["result_json"]) if row["result_json"] else None,
            version=row["version"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
            completed_at=row["completed_at"],
        )

    def create(self, assessment_id: str, session_hash: str) -> AssessmentRecord:
        now = utc_now()
        with self.connection() as connection:
            connection.execute(
                """INSERT INTO assessments
                   (id, session_hash, status, responses_json, result_json, version,
                    created_at, updated_at, completed_at)
                   VALUES (?, ?, 'in_progress', '{}', NULL, 1, ?, ?, NULL)""",
                (assessment_id, session_hash, now, now),
            )
            connection.commit()
        return self.get(assessment_id, session_hash)

    def get(self, assessment_id: str, session_hash: str) -> AssessmentRecord:
        with self.connection() as connection:
            row = connection.execute(
                "SELECT * FROM assessments WHERE id = ? AND session_hash = ?",
                (assessment_id, session_hash),
            ).fetchone()
        if not row:
            raise NotFound("Assessment not found or no longer available.")
        return self._record(row)

    def latest(self, session_hash: str) -> AssessmentRecord | None:
        with self.connection() as connection:
            row = connection.execute(
                """SELECT * FROM assessments WHERE session_hash = ?
                   ORDER BY updated_at DESC LIMIT 1""",
                (session_hash,),
            ).fetchone()
        return self._record(row) if row else None

    def save_response(
        self,
        assessment_id: str,
        session_hash: str,
        construct_id: str,
        response: Any,
        expected_version: int,
    ) -> AssessmentRecord:
        with self.connection() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT * FROM assessments WHERE id = ? AND session_hash = ?",
                (assessment_id, session_hash),
            ).fetchone()
            if not row:
                raise NotFound("Assessment not found or no longer available.")
            if row["status"] == "complete":
                raise Conflict("A completed assessment cannot be changed. Start a new assessment.")
            if row["version"] != expected_version:
                raise Conflict("This assessment changed in another tab. Reload before saving.")
            responses = json.loads(row["responses_json"])
            responses[construct_id] = response
            now = utc_now()
            updated = connection.execute(
                """UPDATE assessments SET responses_json = ?, version = version + 1,
                   updated_at = ? WHERE id = ? AND session_hash = ? AND version = ?""",
                (
                    json.dumps(responses, separators=(",", ":"), sort_keys=True),
                    now,
                    assessment_id,
                    session_hash,
                    expected_version,
                ),
            )
            if updated.rowcount != 1:
                raise Conflict("This assessment changed in another tab. Reload before saving.")
            connection.commit()
        return self.get(assessment_id, session_hash)

    def complete(
        self,
        assessment_id: str,
        session_hash: str,
        expected_version: int,
        result: dict[str, Any],
    ) -> AssessmentRecord:
        with self.connection() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT * FROM assessments WHERE id = ? AND session_hash = ?",
                (assessment_id, session_hash),
            ).fetchone()
            if not row:
                raise NotFound("Assessment not found or no longer available.")
            if row["status"] == "complete":
                connection.rollback()
                return self._record(row)
            if row["version"] != expected_version:
                raise Conflict("This assessment changed in another tab. Reload before submitting.")
            now = utc_now()
            updated = connection.execute(
                """UPDATE assessments SET status = 'complete', result_json = ?,
                   version = version + 1, updated_at = ?, completed_at = ?
                   WHERE id = ? AND session_hash = ? AND version = ?""",
                (
                    json.dumps(result, separators=(",", ":"), sort_keys=True),
                    now,
                    now,
                    assessment_id,
                    session_hash,
                    expected_version,
                ),
            )
            if updated.rowcount != 1:
                raise Conflict("This assessment changed in another tab. Reload before submitting.")
            connection.commit()
        return self.get(assessment_id, session_hash)
