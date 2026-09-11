# PFI Phase 2 Assessment & Semantic Engine v0.4.0

Executable deterministic implementation of the closed PFI Phase 1 v1.1.1 implementation contract.

## Implemented engine surface

- Canonical 8-dimension / 43-construct registry loading and strict referential-integrity validation
- 258 governed numeric response anchors
- Structural N/A for BL1 / BL2 only
- Intentional-Choice metadata only on governed IC-eligible constructs, without recoding low numeric states
- Dimension-first scoring, locked weights, Standard PFI Composite, Midpoint-Exceedance publication and classification
- QES construction and ES-1S / ES-1U activation
- Explicit QER states: Alignment, Disconnect, Mixed constituents, none and Structural-N/A termination
- All ten authored ES-4 configurations, including explicit IC exclusions where written
- All 101 ETR edges
- Exact Topic ID + MD ID convergence with provenance preservation
- CRR43-17 narrow-proposition safeguard preserved at runtime
- Stable, non-evaluative canonical output ordering
- Strict request/output JSON Schema contracts for integration adapters
- Six frozen end-to-end golden assessments
- Adversarial and randomized property tests

## AL2-RM

Per bounded independent adjudication, when RM1-RM6 are all Level 2, E4-04 and E4-05 independently activate. No hidden precedence or suppression rule is implemented.

## Contracts

- `pfi_assessment_request_schema_v0.4.0.json`
- `pfi_output_schema_v0.4.0.json`
- `golden_assessments_v0.4.0.json`

## Test suite

Run:

```bash
PYTHONPATH=. python -m unittest discover -s tests -v
```

Expected result: **75 tests, all PASS**.

The engine does not diagnose root cause, rank severity or priority, infer relational states from scores, prescribe action, or create semantic authority outside the canonical registry.
