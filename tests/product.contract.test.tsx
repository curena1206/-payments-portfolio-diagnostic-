import { render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import { App } from "../src/App";
import questions from "../server/data/questions_43.json";
import type { CanonicalResult, Questionnaire } from "../src/types";

const dimensions = [
  { code: "CPV", name: "Client & Proposition Value", construct_count: 6 },
  { code: "GMC", name: "Governance & Management Control", construct_count: 5 },
  { code: "RM", name: "Revenue & Monetization", construct_count: 6 },
  { code: "PFSR", name: "Payment Portfolio & Strategic Readiness", construct_count: 3 },
  { code: "PEAR", name: "Payment Execution, Access & Resilience", construct_count: 7 },
  { code: "BSLE", name: "Balance Sheet & Liquidity Economics", construct_count: 5 },
  { code: "MCE", name: "Margin & Cost Economics", construct_count: 5 },
  { code: "CG", name: "Commercialization & Growth", construct_count: 6 },
];

const questionnaire = { version: "43q-v0.3.0", dimensions, questions } as Questionnaire;
const result = {
  assessment_id: "fixture", completed_at: "2026-09-10T00:00:00Z", questionnaire_version: "43q-v0.3.0",
  engine_version: "0.4.0", registry_version: "1.1.1", engine_sha256: "a", registry_sha256: "b",
  dimension_results: { CPV: 63.333, GMC: 64, RM: 53.333, PFSR: 80, PEAR: 68.571, BSLE: 68, MCE: 72, CG: 60 },
  published_dimension_results: { CPV: 63, GMC: 64, RM: 53, PFSR: 80, PEAR: 69, BSLE: 68, MCE: 72, CG: 60 },
  composite_full_precision: 65.29, published_result: 65, classification: "Established",
  qes: [], qer_evaluations: [], active_es4: ["E4-03"],
  signals: [{ source: "ES-1U", construct_id: "CP1", level: 1 }],
  examination_agenda: [{ topic_id: "ET43-01", topic_name: "Client Needs", md_id: "MD43-001", md_label: "Material client payment needs", unresolved_determination: "Whether evidence is sufficient.", boundary_ceiling: "No diagnosis.", provenance: [{ source_family: "ES-1U", source_id: "CP1", route_id: "ETR-D01", level: 1 }] }],
} satisfies CanonicalResult;

function mockApi() {
  vi.spyOn(globalThis, "fetch").mockImplementation((input) => {
    const url = typeof input === "string" ? input : input instanceof URL ? input.href : input.url;
    const body = url.endsWith("/questionnaire") ? questionnaire : result;
    return Promise.resolve(new Response(JSON.stringify(body), { status: 200, headers: { "Content-Type": "application/json" } }));
  });
}

describe("governed product contract", () => {
  it("contains exactly the closed 43 constructs, eight dimensions and bounded exceptional states", () => {
    expect(questions).toHaveLength(43);
    expect(new Set(questions.map((item) => item.dimension_code))).toEqual(new Set(dimensions.map((item) => item.code)));
    expect(questions.filter((item) => item.structural_na_allowed).map((item) => item.construct_id)).toEqual(["BL1", "BL2"]);
    expect(questions.filter((item) => item.intentional_choice_eligible).map((item) => item.construct_id)).toEqual(["NS1", "NS2", "NS3"]);
    expect(questions.every((item) => item.options.length === 6)).toBe(true);
  });

  it("renders the approved entry hierarchy without legacy methodology", () => {
    history.replaceState({}, "", "/pfi/");
    render(<App />);
    expect(screen.getByRole("heading", { level: 1, name: /payments growth can hide/i })).toBeInTheDocument();
    expect(screen.getByText("43")).toBeInTheDocument();
    expect(screen.getByText("8")).toBeInTheDocument();
    expect(document.body.textContent).not.toMatch(/Adjusted Composite|49 questions|seven dimensions/i);
  });

  it("renders composite, classification and all eight profile dimensions from the canonical result", async () => {
    mockApi(); history.replaceState({}, "", "/pfi/results/fixture"); render(<App />);
    expect(await screen.findByText("65")).toBeInTheDocument();
    expect(screen.getByText("Established")).toBeInTheDocument();
    expect(screen.getByRole("link", { name: /^Client & Proposition Value:/ })).toHaveAccessibleName(/: 63 out of 100/);
    expect(document.body.textContent).not.toContain("63.333");
    for (const dimension of dimensions) expect(screen.getByRole("link", { name: new RegExp(`^${dimension.name}:`) })).toBeInTheDocument();
    expect(screen.getByText("Material client payment needs")).toBeInTheDocument();
    expect(document.querySelector("[data-severity], [data-priority], .maturity-band")).toBeNull();
  });
});
