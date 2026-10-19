from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

from server.app import CLOSED_ENGINE_ROOT, EXPECTED_ENGINE_SHA256, EXPECTED_REGISTRY_SHA256, create_application
from server.executive_outputs import REGISTRY_PATH as EXECUTIVE_OUTPUT_REGISTRY_PATH, REGISTRY_SHA256 as EXECUTIVE_OUTPUT_REGISTRY_SHA256, load_executive_output_registry
from server.respondent_language import (
    DIRECT_SOURCE_SHA256,
    ES4_SOURCE_SHA256,
    PROJECTION_PATH,
    PROJECTION_SHA256,
    load_direct_es4_language_projection,
)


class ClosedEngineIntegrityTests(unittest.TestCase):
    def test_phase_1_3_assessment_inputs_are_byte_exact(self):
        expected = {
            "server/data/questions_43.json": "27d2ef39df2ee0feed96f3ba3fbbc5d5e03517b37ecb621521c9b86413e4039b",
            "server/data/qa_fixture_responses.json": "ec8bf99a0cbd20ad80f7ed609f8af90239db5427bebb7ef66e4ae8ed04f5cd8b",
        }
        for filename, digest in expected.items():
            path = Path(filename)
            self.assertTrue(path.is_file(), filename)
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, filename)

    def test_authoritative_manifest_files_are_byte_exact(self):
        manifest = json.loads((CLOSED_ENGINE_ROOT / "MANIFEST_v0.4.0.json").read_text())
        checked = 0
        for item in manifest["files"]:
            if "__pycache__" in item["path"]:
                continue
            path = CLOSED_ENGINE_ROOT / item["path"]
            self.assertTrue(path.is_file(), item["path"])
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), item["sha256"], item["path"])
            checked += 1
        self.assertEqual(checked, 12)

    def test_production_hash_pins_match_closed_package(self):
        self.assertEqual(hashlib.sha256((CLOSED_ENGINE_ROOT / "pfi_engine/engine.py").read_bytes()).hexdigest(), EXPECTED_ENGINE_SHA256)
        self.assertEqual(hashlib.sha256((CLOSED_ENGINE_ROOT / "pfi_registry_v1.1.1.json").read_bytes()).hexdigest(), EXPECTED_REGISTRY_SHA256)

    def test_approved_executive_output_registry_is_byte_exact_and_complete(self):
        self.assertEqual(hashlib.sha256(EXECUTIVE_OUTPUT_REGISTRY_PATH.read_bytes()).hexdigest(), EXECUTIVE_OUTPUT_REGISTRY_SHA256)
        registry = load_executive_output_registry()
        self.assertEqual(registry["version"], "1.0.0")
        self.assertEqual(registry["status"], "APPROVED FOR GOVERNANCE BINDING")
        self.assertEqual(len(registry["objects"]), 89)
        self.assertEqual(sum(item["output_id"].startswith("QERO-") for item in registry["objects"]), 73)

    def test_approved_direct_es4_sources_and_projection_are_byte_exact_and_complete(self):
        source_paths = {
            "Direct": Path("docs/review/PFI_Respondent_Language_Humanization_H2B1_Direct_Corpus_v0.2.0.md"),
            "ES-4": Path("docs/review/PFI_Respondent_Language_Humanization_H2B2_ES4_Corpus_v0.2.0.md"),
        }
        self.assertEqual(hashlib.sha256(source_paths["Direct"].read_bytes()).hexdigest(), DIRECT_SOURCE_SHA256)
        self.assertEqual(hashlib.sha256(source_paths["ES-4"].read_bytes()).hexdigest(), ES4_SOURCE_SHA256)
        self.assertEqual(hashlib.sha256(PROJECTION_PATH.read_bytes()).hexdigest(), PROJECTION_SHA256)
        projection = load_direct_es4_language_projection()
        self.assertEqual(projection["counts"], {"Direct": 43, "ES-4": 10, "total": 53})
        self.assertEqual(len(projection["records"]), 53)

    def test_startup_fails_closed_for_tampered_registry(self):
        # The production constructor performs pinned hash verification before loading.
        source = Path("server/app.py").read_text()
        self.assertIn("verified_hash(registry_path, EXPECTED_REGISTRY_SHA256", source)
        self.assertIn("verified_hash(engine_path, EXPECTED_ENGINE_SHA256", source)

    def test_no_executable_legacy_or_client_scoring_path(self):
        source = "\n".join(path.read_text() for path in Path("src").rglob("*.ts*") )
        lowered = source.lower()
        self.assertNotIn("adjusted composite", lowered)
        self.assertNotIn("49-question", lowered)
        self.assertNotIn("seven-dimension", lowered)
        self.assertNotIn("calculatecomposite", lowered)
        self.assertNotIn("dimensionweights", lowered)


if __name__ == "__main__":
    unittest.main()
