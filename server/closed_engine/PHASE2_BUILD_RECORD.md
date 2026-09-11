# PFI Phase 2 Build Record v0.4.0

## Status

IMPLEMENTATION-CONFORMANCE CANDIDATE - 75/75 automated tests pass.

## Changes from v0.3.0

1. Hardened response validation. Response payloads must be canonical mappings, object responses must explicitly declare state, booleans cannot masquerade as integer levels, unknown nested fields fail closed, and path metadata is permitted only on IC-eligible constructs.
2. Enforced full authored ES-4 predicates. E4-01 and E4-06 now enforce their explicit “not Intentional Choice” terms rather than evaluating only the numeric Level-2 subset.
3. Hardened QER/Mixed handling. One-element split arrays, malformed Mixed objects, unknown constituent fields and noncanonical nested structures fail closed. Structural N/A continues to terminate dependent relationships.
4. Strengthened registry validation: relationship constituent references, one direct ETR per construct, exactly eight unique dimension-weight bindings, contiguous/non-overlapping 0-100 classification bands, existing Topic/MD/construct referential integrity and 101-edge cardinality.
5. Versioned and tightened request/output contracts to v0.4.0. Schemas now reject unauthorized response-path metadata, malformed Mixed structures, unauthorized Structural N/A and unknown nested fields.
6. Hardened the public dimension-scoring helper against booleans, nonfinite values and results outside 0-100.
7. Added explicit CRR43-17 regression ensuring the safeguarded relationship remains two narrow determinations rather than an omnibus candidate.
8. Added property/conformance tests: 200 randomized valid assessments are schema-validated and checked for score bounds, exact convergence and absence of priority/severity/rank/confidence semantics; 50 randomized input-order equivalence runs verify canonical determinism.
9. Added schema/engine agreement checks on representative malformed requests.

## Governed behaviors under executable regression

- M-01 through M-04 exact mathematics
- Midpoint-Exceedance publication
- 8 / 43 / 23 / 24 / 62 / 43 / 48 / 10 / 101 registry cardinalities
- 258 response anchors
- ES-1S / ES-1U provenance convergence
- direct and relational ETR fan-out
- exact Topic+MD convergence
- E4-01 and E4-06 Intentional-Choice exclusions
- E4-07 = PE4 + PE7 + GM2
- AL2-RM = E4-04 + E4-05
- no runtime construction of unauthorized multi-construct sets
- Intentional Choice neutrality and numeric-level preservation
- Structural N/A neutrality and dependent-QER termination
- Mixed relationship constituent preservation
- CRR43-17 narrow-proposition/non-omnibus behavior
- no score-derived relationship qualification
- no hidden priority, severity, rank or confidence semantics
- deterministic output independent of caller dictionary ordering
- strict request and output schema validation
- six golden end-to-end semantic fixtures
- randomized valid-state property coverage
- fail-closed malformed-state behavior

## Phase 2 determination

v0.4.0 is the first full Phase 2 implementation-conformance candidate. The next authorized step is independent review against the closed Phase 1 v1.1.1 implementation contract and governing 43/8 methodology sources. No methodology redesign is requested or authorized by this gate.
