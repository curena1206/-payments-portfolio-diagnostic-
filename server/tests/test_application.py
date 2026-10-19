from __future__ import annotations

from http.client import HTTPConnection
import json
from pathlib import Path
import tempfile
import threading
import unittest

from server.app import PFIApplication, PFIServer
from server.qer import evaluate_relationship_states
from server.report import extract_pdf_text, generate_report


class ApiHarness:
    def __init__(self, root: Path):
        static = root / "static"
        static.mkdir(parents=True, exist_ok=True)
        (static / "index.html").write_text("<!doctype html><title>PFI</title>")
        self.app = PFIApplication(database_path=root / "pfi.sqlite3", static_root=static, secret="test-secret-that-is-longer-than-thirty-two-bytes", dev=True)
        self.server = PFIServer(("127.0.0.1", 0), self.app)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.cookie = ""
        self.csrf = ""

    def close(self):
        self.server.shutdown(); self.server.server_close(); self.thread.join(timeout=2)

    def request(self, method: str, path: str, body=None, *, csrf=True):
        connection = HTTPConnection("127.0.0.1", self.server.server_port, timeout=5)
        headers = {}
        encoded = None
        if body is not None:
            encoded = json.dumps(body)
            headers["Content-Type"] = "application/json"
        if self.cookie: headers["Cookie"] = self.cookie
        if csrf and self.csrf: headers["X-PFI-CSRF"] = self.csrf
        connection.request(method, path, body=encoded, headers=headers)
        response = connection.getresponse(); payload = response.read(); response_headers = dict(response.getheaders()); connection.close()
        if response_headers.get("Set-Cookie"): self.cookie = response_headers["Set-Cookie"].split(";", 1)[0]
        content_type = response_headers.get("Content-Type", "")
        value = json.loads(payload) if "json" in content_type else payload
        return response.status, value, response_headers

    def session(self):
        status, value, _ = self.request("GET", "/pfi/api/session")
        assert status == 200
        self.csrf = value["csrfToken"]
        return value

    def create(self):
        status, value, _ = self.request("POST", "/pfi/api/assessments", {})
        assert status == 201
        return value

    def save_all(self, assessment, responses):
        current = assessment
        for construct_id, raw in responses.items():
            response = raw if isinstance(raw, dict) else {"state": "numeric", "level": raw}
            status, current, _ = self.request("PUT", f"/pfi/api/assessments/{assessment['id']}/responses/{construct_id}", {"response": response, "version": current["version"]})
            assert status == 200, current
        return current


class ProductionApplicationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.h = ApiHarness(Path(self.temp.name))
        self.fixture = json.loads(Path("server/data/qa_fixture_responses.json").read_text())
        self.h.session()

    def tearDown(self):
        self.h.close(); self.temp.cleanup()

    def test_questionnaire_contract_is_exact_43_by_8(self):
        status, value, _ = self.h.request("GET", "/pfi/api/questionnaire")
        self.assertEqual(status, 200); self.assertEqual(len(value["questions"]), 43); self.assertEqual(len(value["dimensions"]), 8)
        self.assertEqual(value["version"], "43q-v0.7.4")
        self.assertEqual([q["construct_id"] for q in value["questions"]], list(self.h.app.engine.constructs))
        self.assertEqual([option["value"] for question in value["questions"] for option in question["options"]], list(range(6)) * 43)
        self.assertEqual(value["questions"][0]["question"], "How do you know what payment needs and workflows matter most to the clients you serve or want to serve?")
        mc3 = next(question for question in value["questions"] if question["construct_id"] == "MC3")
        self.assertEqual(mc3["options"][5]["text"], "Emerging shifts in margin dispersion are detected early, before they are obscured by aggregate results or become large enough to stand out in standard segment cuts.")

    def test_respondent_qes_uses_questionnaire_language_without_changing_analytics(self):
        raw = self.h.app.engine.evaluate_request({"responses": self.fixture})
        result = self.h.app.canonical_result("language-test", raw, "2026-10-05T00:00:00+00:00")
        questions = self.h.app.question_by_id
        for evidence in result["qes"]:
            if evidence["response_state"] == "numeric":
                self.assertEqual(evidence["anchor_text"], questions[evidence["construct_id"]]["options"][evidence["level"]]["text"])
        self.assertNotEqual(raw["qes"][0]["anchor_text"], result["qes"][0]["anchor_text"])

        original = questions["CP1"]["options"][1]["text"]
        try:
            questions["CP1"]["options"][1]["text"] = "Temporary respondent-only wording used to prove identity binding."
            changed = self.h.app.canonical_result("language-test-2", raw, "2026-10-05T00:00:00+00:00")
        finally:
            questions["CP1"]["options"][1]["text"] = original
        changed_cp1 = next(item for item in changed["qes"] if item["construct_id"] == "CP1")
        self.assertEqual(changed_cp1["anchor_text"], "Temporary respondent-only wording used to prove identity binding.")
        for field in ("dimension_results", "composite_full_precision", "published_result", "classification", "signals", "qer_evaluations", "active_es4", "examination_agenda"):
            self.assertEqual(changed[field], result[field])

        historical = self.h.app.respondent_result(raw)
        historical_cp1 = next(item for item in historical["qes"] if item["construct_id"] == "CP1")
        self.assertEqual(historical_cp1["anchor_text"], original)

    def test_full_pipeline_persists_and_reuses_one_canonical_result(self):
        draft = self.h.save_all(self.h.create(), self.fixture)
        status, result, _ = self.h.request("POST", f"/pfi/api/assessments/{draft['id']}/submit", {"version": draft["version"]})
        self.assertEqual(status, 200); self.assertEqual(result["published_result"], 65); self.assertEqual(result["classification"], "Established")
        self.assertEqual(len(result["dimension_results"]), 8); self.assertEqual(len(result["published_dimension_results"]), 8); self.assertEqual(len(result["signals"]), 2); self.assertEqual(len(result["examination_agenda"]), 12)
        self.assertEqual(len(result["qer_evaluations"]), 23)
        self.assertEqual(
            [
                output["output_id"]
                for item in result["examination_agenda"]
                for output in item.get("atomic_language_outputs", [])
            ],
            ["ETR-D01", "E4-03", "E4-04", "E4-05", "E4-07", "ETR-D30", "E4-10"],
        )
        self.assertEqual(result["direct_es4_language_authority"]["version"], "1.0.0")
        disconnects = {item["relationship_id"] for item in result["qer_evaluations"] if item["relationship_state"] == "Disconnect"}
        self.assertEqual(disconnects, {"CRR43-01", "CRR43-11"})
        self.assertTrue(any(source["source_family"] == "ES-2" for item in result["examination_agenda"] for source in item["provenance"]))
        status, stored, _ = self.h.request("GET", f"/pfi/api/results/{draft['id']}")
        self.assertEqual(status, 200); self.assertEqual(stored, result)
        status, pdf, headers = self.h.request("GET", f"/pfi/api/results/{draft['id']}/report.pdf")
        self.assertEqual(status, 200); self.assertEqual(headers["Content-Type"], "application/pdf")
        text = extract_pdf_text(pdf)
        self.assertIn(str(result["published_result"]), text); self.assertIn(result["classification"], text)
        for dimension in self.h.app.dimensions:
            self.assertIn(dimension["name"], text); self.assertIn(str(result["published_dimension_results"][dimension["code"]]), text)
        for signal in result["signals"]: self.assertIn(f"{signal['source']}:{signal['construct_id']}", text)
        for item in result["examination_agenda"]:
            self.assertIn(item["md_id"], text)
            for provenance in item["provenance"]: self.assertIn(provenance["source_id"], text)

    def test_changed_response_changes_real_engine_output(self):
        first = self.h.save_all(self.h.create(), self.fixture)
        _, result_a, _ = self.h.request("POST", f"/pfi/api/assessments/{first['id']}/submit", {"version": first["version"]})
        changed = dict(self.fixture); changed["CP1"] = 5
        second = self.h.save_all(self.h.create(), changed)
        _, result_b, _ = self.h.request("POST", f"/pfi/api/assessments/{second['id']}/submit", {"version": second["version"]})
        self.assertNotEqual(result_a["composite_full_precision"], result_b["composite_full_precision"])
        self.assertNotEqual(result_a["dimension_results"]["CPV"], result_b["dimension_results"]["CPV"])

    def test_qer_production_path_preserves_scoring_signals_and_es4(self):
        raw = self.h.app.engine.evaluate_request({"responses": self.fixture})
        relationship_states = evaluate_relationship_states({
            construct_id: value if isinstance(value, dict) else {"state": "numeric", "level": value}
            for construct_id, value in self.fixture.items()
        })
        with_qer = self.h.app.engine.evaluate_request({"responses": self.fixture, "relationship_states": relationship_states})
        for field in ("dimension_results", "composite_full_precision", "published_result", "classification", "signals", "active_es4"):
            self.assertEqual(with_qer[field], raw[field])
        self.assertEqual(len(with_qer["qer_evaluations"]), 23)
        self.assertTrue(any(item["relationship_state"] == "Disconnect" for item in with_qer["qer_evaluations"]))
        self.assertTrue(any(source["source_family"] == "ES-2" for item in with_qer["examination_agenda"] for source in item["provenance"]))

    def test_qer_structural_na_and_intentional_choice_remain_neutral(self):
        responses = {construct_id: {"state": "numeric", "level": 5} for construct_id in self.h.app.engine.constructs}
        responses["BL1"] = {"state": "structural_na"}
        responses["NS1"] = {"state": "numeric", "level": 5, "path": "intentional_choice"}
        responses["NS2"] = {"state": "numeric", "level": 5, "path": "intentional_choice"}
        responses["NS3"] = {"state": "numeric", "level": 5, "path": "intentional_choice"}
        states = evaluate_relationship_states(responses)
        self.assertEqual(states["CRR43-01"], "none")
        self.assertEqual(states["CRR43-16"], "none")
        self.assertEqual(states["CRR43-17"], "none")
        result = self.h.app.engine.evaluate_request({"responses": responses, "relationship_states": states})
        crr12 = next(item for item in result["qer_evaluations"] if item["relationship_id"] == "CRR43-12")
        self.assertEqual(crr12["relationship_state"], "Terminated")
        self.assertFalse(crr12["routeable_disconnect"])

    def test_directional_qer_language_survives_convergence_without_changing_direct_or_es4(self):
        responses = {construct_id: 2 for construct_id in self.h.app.engine.constructs}
        responses.update({"CP4": 3, "CP5": 3, "PE5": 3, "CG6": 0})
        draft = self.h.save_all(self.h.create(), responses)
        status, result, _ = self.h.request("POST", f"/pfi/api/assessments/{draft['id']}/submit", {"version": draft["version"]})
        self.assertEqual(status, 200)

        qer_by_id = {item["relationship_id"]: item for item in result["qer_evaluations"]}
        self.assertEqual(qer_by_id["CRR43-02"]["output_ids"], ["QERO-02-D02", "QERO-02-D03"])
        self.assertEqual(qer_by_id["CRR43-19"]["output_ids"], ["QERO-19-D02", "QERO-19-D03"])

        md7 = next(item for item in result["examination_agenda"] if item["md_id"] == "MD43-007")
        self.assertEqual([item["output_id"] for item in md7["executive_outputs"]], ["QERO-02-D02", "QERO-02-D03"])
        self.assertEqual(md7["executive_outputs"][0]["title"], "Adoption evidence is established without comparable migration enablement.")
        self.assertEqual(md7["executive_outputs"][0]["executive_sees"].strip(), "Management can see material adoption or utilization conditions, but the assessment does not show an equivalent capability for acting on that evidence through migration and enablement.")
        self.assertNotEqual(md7["executive_outputs"][0]["title"], md7["md_label"])

        md8 = next(item for item in result["examination_agenda"] if item["md_id"] == "MD43-008")
        self.assertEqual([item["output_id"] for item in md8["executive_outputs"]], ["QERO-19-D02", "QERO-19-D03"])

        approved = {item["output_id"]: item for item in self.h.app.executive_output_registry["objects"]}
        for output in [*md7["executive_outputs"], *md8["executive_outputs"]]:
            for field in ("type", "title", "pfi_sees", "executive_sees", "examination_question"):
                self.assertEqual(output[field], approved[output["output_id"]][field])

        raw = self.h.app.engine.evaluate_request({"responses": responses})
        for field in ("dimension_results", "composite_full_precision", "published_result", "classification", "signals", "active_es4"):
            self.assertEqual(result[field], raw[field])
        direct_or_es4 = [item for item in result["examination_agenda"] if any(source["source_family"] != "ES-2" for source in item["provenance"]) and not any(source["source_family"] == "ES-2" for source in item["provenance"])]
        self.assertTrue(direct_or_es4)
        self.assertTrue(all("executive_outputs" not in item for item in direct_or_es4))

        governed_responses = {construct_id: {"state": "numeric", "level": level} for construct_id, level in responses.items()}
        analytical = self.h.app.engine.evaluate_request({
            "responses": responses,
            "relationship_states": evaluate_relationship_states(governed_responses),
        })
        stripped_qer = [{key: value for key, value in item.items() if key != "output_ids"} for item in result["qer_evaluations"]]
        self.assertEqual(stripped_qer, analytical["qer_evaluations"])
        stripped_agenda = []
        for item in result["examination_agenda"]:
            clean = {key: value for key, value in item.items() if key != "executive_outputs"}
            clean.pop("atomic_language_outputs", None)
            clean["provenance"] = [{key: value for key, value in source.items() if key != "output_ids"} for source in item["provenance"]]
            stripped_agenda.append(clean)
        self.assertEqual(stripped_agenda, analytical["examination_agenda"])

    def test_incomplete_malformed_and_invalid_ids_fail_safely(self):
        draft = self.h.create()
        status, _, _ = self.h.request("POST", f"/pfi/api/assessments/{draft['id']}/submit", {"version": draft["version"]})
        self.assertEqual(status, 400)
        status, _, _ = self.h.request("PUT", f"/pfi/api/assessments/{draft['id']}/responses/CP1", {"response": {"state": "numeric", "level": 8}, "version": draft["version"]})
        self.assertEqual(status, 400)
        status, _, _ = self.h.request("GET", "/pfi/api/results/not-a-real-assessment")
        self.assertEqual(status, 404)

    def test_structural_na_is_bounded_to_bl1_bl2(self):
        draft = self.h.create()
        for construct_id in ("BL1", "BL2"):
            status, draft, _ = self.h.request("PUT", f"/pfi/api/assessments/{draft['id']}/responses/{construct_id}", {"response": {"state": "structural_na"}, "version": draft["version"]})
            self.assertEqual(status, 200)
        status, _, _ = self.h.request("PUT", f"/pfi/api/assessments/{draft['id']}/responses/BL3", {"response": {"state": "structural_na"}, "version": draft["version"]})
        self.assertEqual(status, 400)

    def test_intentional_choice_is_bounded_to_ns1_ns2_ns3(self):
        draft = self.h.create()
        for construct_id in ("NS1", "NS2", "NS3"):
            status, draft, _ = self.h.request("PUT", f"/pfi/api/assessments/{draft['id']}/responses/{construct_id}", {"response": {"state": "numeric", "level": 3, "path": "intentional_choice"}, "version": draft["version"]})
            self.assertEqual(status, 200)
        status, _, _ = self.h.request("PUT", f"/pfi/api/assessments/{draft['id']}/responses/CP1", {"response": {"state": "numeric", "level": 3, "path": "intentional_choice"}, "version": draft["version"]})
        self.assertEqual(status, 400)
        status, _, _ = self.h.request("PUT", f"/pfi/api/assessments/{draft['id']}/responses/NS1", {"response": {"state": "numeric", "level": 2, "path": "intentional_choice"}, "version": draft["version"]})
        self.assertEqual(status, 400)

    def test_session_ownership_and_csrf_are_enforced(self):
        draft = self.h.create()
        status, _, _ = self.h.request("PUT", f"/pfi/api/assessments/{draft['id']}/responses/CP1", {"response": {"state": "numeric", "level": 2}, "version": draft["version"]}, csrf=False)
        self.assertEqual(status, 403)
        other = ApiHarness(Path(self.temp.name)); other.session()
        try:
            status, _, _ = other.request("GET", f"/pfi/api/assessments/{draft['id']}")
            self.assertEqual(status, 404)
        finally: other.close()

    def test_dense_agenda_pdf_never_drops_qualified_items_or_provenance(self):
        raw = self.h.app.engine.evaluate_request({"responses": {construct_id: 0 for construct_id in self.h.app.engine.constructs}})
        result = self.h.app.canonical_result("dense-test", raw, "2026-09-10T00:00:00+00:00")
        pdf = generate_report(result, self.h.app.dimensions, "dense-test", "2026-09-10T00:00:00+00:00")
        text = extract_pdf_text(pdf)
        self.assertGreater(len(result["examination_agenda"]), 7)
        for item in result["examination_agenda"]:
            self.assertIn(item["md_id"], text)
            for source in item["provenance"]: self.assertIn(source["source_id"], text)
        for signal in result["signals"]: self.assertIn(f"{signal['source']}:{signal['construct_id']}", text)


if __name__ == "__main__":
    unittest.main()
