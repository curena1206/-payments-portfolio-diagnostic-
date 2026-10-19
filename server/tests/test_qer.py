from __future__ import annotations

import unittest

from server.qer import evaluate_qualified_outputs, evaluate_relationship_states


def levels(default: int = 2):
    ids = (
        "CP1 CP2 CP3 CP4 CP5 CP6 GM1 GM2 GM3 GM4 GM5 RM1 RM2 RM3 RM4 RM5 RM6 "
        "NS1 NS2 NS3 PE1 PE2 PE3 PE4 PE5 PE6 PE7 BL1 BL2 BL3 BL4 BL5 "
        "MC1 MC2 MC3 MC4 MC5 CG1 CG2 CG3 CG4 CG5 CG6"
    ).split()
    return {construct_id: {"state": "numeric", "level": default} for construct_id in ids}


class GovernedQerPredicateTests(unittest.TestCase):
    def test_all_23_relationships_fail_closed_at_unlisted_level_2_state(self):
        states = evaluate_relationship_states(levels())
        self.assertEqual(len(states), 23)
        self.assertTrue(all(state == "none" for state in states.values()))

    def test_representative_alignment_disconnect_and_d0_only_predicates(self):
        responses = levels()
        responses["RM2"]["level"] = 5
        responses["RM5"]["level"] = 0
        responses["RM4"]["level"] = 5
        responses["RM6"]["level"] = 0
        states = evaluate_relationship_states(responses)
        self.assertEqual(states["CRR43-08"], "Disconnect")
        self.assertEqual(states["CRR43-09"], "none")

        responses["RM5"]["level"] = 5
        states = evaluate_relationship_states(responses)
        self.assertEqual(states["CRR43-08"], "Alignment")

    def test_each_admitted_relationship_has_an_executable_disconnect_fixture(self):
        cases = {
            "CRR43-01": {"CP1": 4, "CP2": 0},
            "CRR43-02": {"CP4": 3, "CG6": 0},
            "CRR43-03": {"CP6": 3, "GM3": 0},
            "CRR43-04": {"CP3": 4, "RM2": 0},
            "CRR43-05": {"GM2": 3, "GM1": 0},
            "CRR43-06": {"GM4": 3, "GM5": 0},
            "CRR43-07": {"RM1": 3, "RM3": 0},
            "CRR43-08": {"RM2": 3, "RM5": 0},
            "CRR43-10": {"MC1": 3, "RM1": 0},
            "CRR43-11": {"PE6": 3, "BL3": 0},
            "CRR43-12": {"BL1": 3, "BL2": 3, "BL4": 0},
            "CRR43-14": {"MC1": 3, "MC3": 3, "MC5": 0},
            "CRR43-15": {"MC2": 3, "MC4": 3, "MC5": 0},
            "CRR43-16": {"NS2": 3, "GM4": 0},
            "CRR43-17": {"NS3": 3, "PE1": 0},
            "CRR43-18": {"PE2": 3, "GM2": 0},
            "CRR43-19": {"PE5": 3, "CG6": 0},
            "CRR43-20": {"CG1": 3, "CG2": 0},
            "CRR43-21": {"CG1": 3, "CG3": 3, "CG5": 0},
            "CRR43-23": {"PE3": 4, "GM3": 0},
        }
        for relationship_id, patch in cases.items():
            with self.subTest(relationship_id=relationship_id):
                responses = levels()
                for construct_id, level in patch.items():
                    responses[construct_id]["level"] = level
                self.assertEqual(evaluate_relationship_states(responses)[relationship_id], "Disconnect")

    def test_crr43_17_preserves_split_mixed_state_without_omnibus_inference(self):
        responses = levels()
        responses["NS3"]["level"] = 4
        responses["PE1"]["level"] = 4
        responses["RM6"]["level"] = 0
        responses["GM4"]["level"] = 2
        self.assertEqual(evaluate_relationship_states(responses)["CRR43-17"], ["Disconnect", "Alignment"])

    def test_directional_qero_identity_is_deterministic_within_one_relationship(self):
        adoption_and_friction = levels()
        adoption_and_friction["CP4"]["level"] = 3
        adoption_and_friction["CP5"]["level"] = 3
        adoption_and_friction["CG6"]["level"] = 0
        ids = {item["output_id"] for item in evaluate_qualified_outputs(adoption_and_friction) if item["relationship_id"] == "CRR43-02"}
        self.assertEqual(ids, {"QERO-02-D02", "QERO-02-D03"})

        reverse = levels()
        reverse["CP4"]["level"] = 0
        reverse["CP5"]["level"] = 0
        reverse["CG6"]["level"] = 4
        ids = {item["output_id"] for item in evaluate_qualified_outputs(reverse) if item["relationship_id"] == "CRR43-02"}
        self.assertEqual(ids, {"QERO-02-D04"})


if __name__ == "__main__":
    unittest.main()
