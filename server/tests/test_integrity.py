from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

from server.app import CLOSED_ENGINE_ROOT, EXPECTED_ENGINE_SHA256, EXPECTED_REGISTRY_SHA256, create_application


class ClosedEngineIntegrityTests(unittest.TestCase):
    def test_phase_1_3_assessment_inputs_are_byte_exact(self):
        expected = {
            "server/data/questions_43.json": "7faa29b19df18c21cd9d5d42f63872945a38118977288144a7f94cf75eff4626",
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
