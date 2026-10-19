from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
OUTPUT_PATH = Path(__file__).resolve().parent / "PFI_Direct_ES4_Respondent_Language_Projection_v1.0.0.json"
SOURCES = (
    {
        "family": "Direct",
        "path": ROOT / "docs/review/PFI_Respondent_Language_Humanization_H2B1_Direct_Corpus_v0.2.0.md",
        "sha256": "3a15890276321a6908a1a9ade6394be900098d20df653307fcf079e8552bc2f6",
        "id_pattern": r"ETR-D\d{2}",
        "count": 43,
    },
    {
        "family": "ES-4",
        "path": ROOT / "docs/review/PFI_Respondent_Language_Humanization_H2B2_ES4_Corpus_v0.2.0.md",
        "sha256": "fdea86f2b4ea5d8a3dd7aa49d4f3dc5b4dae9a52e3984bb08ab77dbaf53e9e0e",
        "id_pattern": r"E4-\d{2}",
        "count": 10,
    },
)
FIELD_PATTERNS = {
    "title": r"^- \*\*Proposed title:\*\* (.+)$",
    "explanation": r"^- \*\*Proposed explanation:\*\* (.+)$",
    "examination_direction": r"^- \*\*Proposed examination direction:\*\* (.+)$",
    "protection_classification": r"^- \*\*(?:Boundary-protection mechanism|Protection mechanism):\*\* (.+)$",
}


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def extract_source(source: dict[str, Any]) -> list[dict[str, str]]:
    path = source["path"]
    actual_hash = _sha256(path)
    if actual_hash != source["sha256"]:
        raise ValueError(f"Approved {source['family']} source hash mismatch: {actual_hash}")
    text = path.read_text(encoding="utf-8")
    section_pattern = re.compile(
        rf"^## (?P<output_id>{source['id_pattern']})\b.*?$(?P<body>.*?)(?=^## |\Z)",
        re.MULTILINE | re.DOTALL,
    )
    records: list[dict[str, str]] = []
    for match in section_pattern.finditer(text):
        body = match.group("body")
        record = {"output_id": match.group("output_id"), "family": source["family"]}
        for field, pattern in FIELD_PATTERNS.items():
            field_match = re.search(pattern, body, re.MULTILINE)
            if not field_match:
                raise ValueError(f"{record['output_id']}: missing approved {field}")
            record[field] = field_match.group(1)
        records.append(record)
    expected_ids = (
        [f"ETR-D{index:02d}" for index in range(1, 44)]
        if source["family"] == "Direct"
        else [f"E4-{index:02d}" for index in range(1, 11)]
    )
    if [record["output_id"] for record in records] != expected_ids or len(records) != source["count"]:
        raise ValueError(f"Approved {source['family']} source identity set or ordering is incomplete")
    return records


def build_projection() -> dict[str, Any]:
    records = [record for source in SOURCES for record in extract_source(source)]
    if len(records) != 53 or len({record["output_id"] for record in records}) != 53:
        raise ValueError("Direct/ES-4 projection must contain exactly 53 unique records")
    return {
        "artifact_id": "PFI-DIRECT-ES4-RESPONDENT-LANGUAGE-PROJECTION-01",
        "version": "1.0.0",
        "status": "GENERATED NONEDITABLE RUNTIME PROJECTION",
        "generation_rule": "Mechanically extracted exact approved fields; edit the approved source corpus, never this projection.",
        "source_authorities": [
            {
                "family": source["family"],
                "path": str(source["path"].relative_to(ROOT)),
                "sha256": source["sha256"],
                "record_count": source["count"],
            }
            for source in SOURCES
        ],
        "counts": {"Direct": 43, "ES-4": 10, "total": 53},
        "records": records,
    }


def render_projection() -> str:
    return json.dumps(build_projection(), ensure_ascii=False, indent=2) + "\n"


def main() -> None:
    OUTPUT_PATH.write_text(render_projection(), encoding="utf-8")
    print(f"{hashlib.sha256(OUTPUT_PATH.read_bytes()).hexdigest()}  {OUTPUT_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
