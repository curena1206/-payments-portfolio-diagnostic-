from __future__ import annotations

import copy
import hashlib
import unittest

from server.governance.generate_direct_es4_language_projection import OUTPUT_PATH, render_projection
from server.respondent_language import (
    DIRECT_SOURCE_SHA256,
    ES4_SOURCE_SHA256,
    EXPECTED_IDS,
    PROJECTION_SHA256,
    bind_direct_es4_outputs,
    load_direct_es4_language_projection,
)


class DirectEs4RespondentLanguageTests(unittest.TestCase):
    def setUp(self):
        self.projection = load_direct_es4_language_projection()

    def test_projection_is_exact_mechanical_render_of_approved_sources(self):
        self.assertEqual(OUTPUT_PATH.read_text(encoding="utf-8"), render_projection())
        self.assertEqual(hashlib.sha256(OUTPUT_PATH.read_bytes()).hexdigest(), PROJECTION_SHA256)
        self.assertEqual(
            {item["family"]: item["sha256"] for item in self.projection["source_authorities"]},
            {"Direct": DIRECT_SOURCE_SHA256, "ES-4": ES4_SOURCE_SHA256},
        )

    def test_projection_contains_complete_unique_identity_sets_and_exact_fields(self):
        records = self.projection["records"]
        self.assertEqual(len(records), 53)
        self.assertEqual([record["output_id"] for record in records], EXPECTED_IDS)
        self.assertEqual(len({record["output_id"] for record in records}), 53)
        self.assertEqual(sum(record["family"] == "Direct" for record in records), 43)
        self.assertEqual(sum(record["family"] == "ES-4" for record in records), 10)
        self.assertTrue(all(record["title"] and record["explanation"] and record["examination_direction"] for record in records))

    def test_binding_preserves_all_distinct_atomic_identities_in_one_converged_item(self):
        result = {
            "examination_agenda": [{
                "topic_id": "ET43-01",
                "md_id": "MD43-002",
                "provenance": [
                    {"source_family": "ES-1U", "source_id": "CP2", "route_id": "ETR-D02", "level": 1},
                    {"source_family": "ES-1S", "source_id": "CP2", "route_id": "ETR-D02", "level": 0},
                    {"source_family": "ES-2", "source_id": "CRR43-01", "route_id": "ETR-R01"},
                    {"source_family": "ES-4", "source_id": "E4-01", "route_id": "E4-01", "constructs": ["CP1", "CP2", "NS1"]},
                ],
                "executive_outputs": [{"output_id": "QERO-01-D02"}],
            }],
        }
        original_provenance = copy.deepcopy(result["examination_agenda"][0]["provenance"])
        original_qer = copy.deepcopy(result["examination_agenda"][0]["executive_outputs"])
        bound = bind_direct_es4_outputs(result, self.projection)
        item = bound["examination_agenda"][0]
        self.assertEqual([output["output_id"] for output in item["atomic_language_outputs"]], ["ETR-D02", "E4-01"])
        self.assertEqual(item["provenance"], original_provenance)
        self.assertEqual(item["executive_outputs"], original_qer)

    def test_unknown_or_inconsistent_qualified_identities_fail_closed(self):
        cases = [
            {"source_family": "ES-1U", "source_id": "CP1", "route_id": "ETR-D99", "level": 1},
            {"source_family": "ES-1U", "source_id": "CP1", "route_id": None, "level": 1},
            {"source_family": "ES-4", "source_id": "E4-99", "route_id": "E4-99", "constructs": []},
            {"source_family": "ES-4", "source_id": "E4-01", "route_id": "E4-02", "constructs": []},
        ]
        for provenance in cases:
            with self.subTest(provenance=provenance), self.assertRaises(ValueError):
                bind_direct_es4_outputs({"examination_agenda": [{"provenance": [provenance]}]}, self.projection)

    def test_pattern_and_qer_provenance_do_not_activate_direct_es4_language(self):
        result = {"examination_agenda": [{"provenance": [
            {"source_family": "ES-2", "source_id": "CRR43-02", "route_id": "ETR-R02"},
            {"source_family": "Pattern", "source_id": "QERPAT-02", "route_id": "QERPAT-02"},
        ]}]}
        bound = bind_direct_es4_outputs(result, self.projection)
        self.assertNotIn("atomic_language_outputs", bound["examination_agenda"][0])


if __name__ == "__main__":
    unittest.main()
