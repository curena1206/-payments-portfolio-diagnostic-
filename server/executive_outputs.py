from __future__ import annotations

import hashlib
import hmac
import json
from pathlib import Path
from typing import Any


REGISTRY_VERSION = "1.0.0"
REGISTRY_SHA256 = "29b9872b8f8e297ef4680a48f04e301982c0e33ef1c7862e8fe44d769627c830"
REGISTRY_PATH = Path(__file__).resolve().parent / "governance" / "PFI_Executive_Output_Binding_Registry_v1.0.0.json"


def load_executive_output_registry() -> dict[str, Any]:
    if not REGISTRY_PATH.is_file():
        raise ValueError("Approved Executive Output Binding Registry v1.0.0 is missing.")
    raw = REGISTRY_PATH.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if not hmac.compare_digest(digest, REGISTRY_SHA256):
        raise ValueError("Executive Output Binding Registry integrity verification failed.")
    registry = json.loads(raw)
    if registry.get("version") != REGISTRY_VERSION or registry.get("status") != "APPROVED FOR GOVERNANCE BINDING":
        raise ValueError("Executive Output Binding Registry authority metadata is invalid.")
    objects = registry.get("objects", [])
    ids = [item.get("output_id") for item in objects]
    if len(objects) != 89 or len(set(ids)) != 89:
        raise ValueError("Executive Output Binding Registry must contain 89 unique governed objects.")
    return registry


def bind_executive_outputs(
    engine_result: dict[str, Any], qualified_outputs: list[dict[str, Any]], registry: dict[str, Any]
) -> dict[str, Any]:
    """Attach approved language by stable QERO identity without changing engine semantics."""

    objects = {item["output_id"]: item for item in registry["objects"]}
    bindings: list[dict[str, Any]] = []
    for qualified in qualified_outputs:
        output_id = qualified["output_id"]
        if output_id not in objects:
            raise ValueError(f"Approved executive output is missing for {output_id}.")
        bindings.append({
            **objects[output_id],
            "relationship_id": qualified["relationship_id"],
            "relationship_state": qualified["relationship_state"],
            "proposition_id": qualified.get("proposition_id"),
        })

    by_relationship_state: dict[tuple[str, str], list[str]] = {}
    for item in bindings:
        key = (item["relationship_id"], item["relationship_state"])
        by_relationship_state.setdefault(key, []).append(item["output_id"])

    for evaluation in engine_result["qer_evaluations"]:
        key = (evaluation["relationship_id"], evaluation["relationship_state"])
        output_ids = by_relationship_state.get(key, [])
        if output_ids:
            evaluation["output_ids"] = output_ids

    by_id = {item["output_id"]: item for item in bindings}
    for agenda_item in engine_result["examination_agenda"]:
        agenda_output_ids: list[str] = []
        for provenance in agenda_item["provenance"]:
            if provenance["source_family"] != "ES-2":
                continue
            output_ids = by_relationship_state.get((provenance["source_id"], "Disconnect"), [])
            if output_ids:
                provenance["output_ids"] = output_ids
                for output_id in output_ids:
                    if output_id not in agenda_output_ids:
                        agenda_output_ids.append(output_id)
        if agenda_output_ids:
            agenda_item["executive_outputs"] = [by_id[output_id] for output_id in agenda_output_ids]

    engine_result["qer_executive_outputs"] = bindings
    engine_result["executive_output_authority"] = {
        "registry": "PFI_Executive_Output_Binding_Registry_v1.0.0",
        "version": REGISTRY_VERSION,
        "sha256": REGISTRY_SHA256,
    }
    return engine_result
