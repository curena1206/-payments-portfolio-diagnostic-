from __future__ import annotations

import hashlib
import hmac
import json
from pathlib import Path
from typing import Any


PROJECTION_VERSION = "1.0.0"
PROJECTION_SHA256 = "d6063ce0060df77fcf8e793304d50dc3e2d61d9e96cf42db5f1cdf6929e5eb62"
PROJECTION_PATH = Path(__file__).resolve().parent / "governance" / "PFI_Direct_ES4_Respondent_Language_Projection_v1.0.0.json"
DIRECT_SOURCE_SHA256 = "3a15890276321a6908a1a9ade6394be900098d20df653307fcf079e8552bc2f6"
ES4_SOURCE_SHA256 = "fdea86f2b4ea5d8a3dd7aa49d4f3dc5b4dae9a52e3984bb08ab77dbaf53e9e0e"
EXPECTED_IDS = [f"ETR-D{index:02d}" for index in range(1, 44)] + [f"E4-{index:02d}" for index in range(1, 11)]
EXPECTED_FIELDS = {
    "output_id",
    "family",
    "title",
    "explanation",
    "examination_direction",
    "protection_classification",
}
PROTECTION_CLASSIFICATIONS = {
    "Section-level boundary.",
    "Bounded wording.",
    "Explicit item-level limitation.",
}


def load_direct_es4_language_projection() -> dict[str, Any]:
    if not PROJECTION_PATH.is_file():
        raise ValueError("Approved Direct/ES-4 respondent-language projection is missing.")
    raw = PROJECTION_PATH.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if not hmac.compare_digest(digest, PROJECTION_SHA256):
        raise ValueError("Direct/ES-4 respondent-language projection integrity verification failed.")
    projection = json.loads(raw)
    if (
        projection.get("version") != PROJECTION_VERSION
        or projection.get("status") != "GENERATED NONEDITABLE RUNTIME PROJECTION"
        or projection.get("counts") != {"Direct": 43, "ES-4": 10, "total": 53}
    ):
        raise ValueError("Direct/ES-4 respondent-language projection authority metadata is invalid.")
    sources = {item.get("family"): item for item in projection.get("source_authorities", [])}
    if (
        sources.get("Direct", {}).get("sha256") != DIRECT_SOURCE_SHA256
        or sources.get("ES-4", {}).get("sha256") != ES4_SOURCE_SHA256
    ):
        raise ValueError("Direct/ES-4 approved source authority hash metadata is invalid.")
    records = projection.get("records", [])
    if [record.get("output_id") for record in records] != EXPECTED_IDS:
        raise ValueError("Direct/ES-4 projection must contain the complete canonical identity set in order.")
    for record in records:
        if set(record) != EXPECTED_FIELDS:
            raise ValueError(f"{record.get('output_id')}: respondent-language projection fields are invalid.")
        expected_family = "Direct" if record["output_id"].startswith("ETR-D") else "ES-4"
        if record["family"] != expected_family:
            raise ValueError(f"{record['output_id']}: respondent-language family is invalid.")
        if any(not isinstance(record[field], str) or not record[field] for field in EXPECTED_FIELDS):
            raise ValueError(f"{record['output_id']}: respondent-language fields must be non-empty strings.")
        if record["protection_classification"] not in PROTECTION_CLASSIFICATIONS:
            raise ValueError(f"{record['output_id']}: protection classification is invalid.")
    return projection


def bind_direct_es4_outputs(engine_result: dict[str, Any], projection: dict[str, Any]) -> dict[str, Any]:
    """Attach approved Direct/ES-4 language by stable provenance identity.

    The engine's convergence, ordering and provenance are preserved. Repeated routes to
    one stable atomic output retain every provenance entry but produce one language binding.
    QER and Pattern behavior is outside this binder.
    """

    by_id = {record["output_id"]: record for record in projection["records"]}
    for agenda_item in engine_result["examination_agenda"]:
        output_ids: list[str] = []
        for provenance in agenda_item["provenance"]:
            source_family = provenance["source_family"]
            if source_family in {"ES-1S", "ES-1U"}:
                output_id = provenance.get("route_id")
                if not isinstance(output_id, str) or not output_id.startswith("ETR-D"):
                    raise ValueError("Qualified Direct provenance is missing its stable ETR-D identity.")
            elif source_family == "ES-4":
                output_id = provenance.get("source_id")
                if (
                    not isinstance(output_id, str)
                    or not output_id.startswith("E4-")
                    or provenance.get("route_id") != output_id
                ):
                    raise ValueError("Qualified ES-4 provenance is missing a consistent stable E4 identity.")
            else:
                continue
            if output_id not in by_id:
                raise ValueError(f"Approved respondent language is missing for qualified output {output_id}.")
            if output_id not in output_ids:
                output_ids.append(output_id)
        if output_ids:
            agenda_item["atomic_language_outputs"] = [dict(by_id[output_id]) for output_id in output_ids]
    engine_result["direct_es4_language_authority"] = {
        "projection": PROJECTION_PATH.name,
        "version": PROJECTION_VERSION,
        "sha256": PROJECTION_SHA256,
        "source_sha256": {"Direct": DIRECT_SOURCE_SHA256, "ES-4": ES4_SOURCE_SHA256},
    }
    return engine_result
