# PFI — Level 2–5 Qualification Validation v1.0.1

**Status:** MECHANICAL AND SEMANTIC VALIDATION OF FOUNDER-APPROVED DECISIONS  
**Date:** 2026-12-02  
**Production acceptance:** Not applicable; no runtime implementation exists.

## 1. Method

Validation used the canonical 43-question anchor file and closed analytical registry. Every approved selector was encoded independently and exhaustively enumerated across numeric L0–L5 values for its relevant constructs. Non-numeric/inapplicable states were separately tested to fail closed. Alternative and optional support routes were enumerated rather than inferred from a representative example.

This validates analytical qualification expectations only. It does not test or change production runtime behavior.

## 2. Authority verification

| Source | SHA-256 |
|---|---|
| `server/data/questions_43.json` | `27d2ef39df2ee0feed96f3ba3fbbc5d5e03517b37ecb621521c9b86413e4039b` |
| `server/qer.py` | `5eff8ac2a4aa4741353d1c8a19711aa5c037ccf76632c23780a354244c4287ad` |
| `server/closed_engine/pfi_registry_v1.1.1.json` | `3df9f1bb3e59b5863a295939cb4356eafa829c9b32bd95bc8900274a2b4caa56` |
| Final Business Discovery Inventory v2.0.0 | `36b4cd25e5284ef93658e936936e81633ab57723e962876b537a2b22850b9d27` |

Mechanical source inventory: 43 questions, 172 L2–L5 anchors, 23 relationships, 23 Alignment dispositions and 10 ES-4 configurations.

## 3. Exhaustive selector results

Counts below are the qualifying numeric configurations within each selector's enumerated construct space. Optional/enrichment dimensions are reported separately where their inclusion would merely multiply the same core activation.

| ID | Numeric qualifying configurations | Result |
|---|---:|---|
| IMP-01 | 46 across CP4/CP5/CG6 | PASS |
| ADV-01 | 4 core CP4/CG4 configurations; 8 CP6-enriched combinations | PASS |
| ADV-02 | 8 across CP4/CP5/CG6 | PASS |
| ADV-03 | 8 across GM2/GM3/GM4 | PASS |
| IMP-02 | 11 across RM2/RM5 | PASS |
| ADV-04 | 80 across RM1/RM3/RM2/RM5 | PASS |
| ADV-05 | 12 across RM4/RM6/CP2 | PASS |
| ADV-06 | 196 across NS3/PE1/RM6/GM4 | PASS |
| IMP-03 | 36 across PE6/BL3/MC2 after ADV-07 exclusion | PASS |
| ADV-07 | 18 across PE6/BL3/MC2 | PASS |
| ADV-08 | 18 across BL1/BL2/BL4 | PASS |
| ADV-09 | 12 across MC1/MC3/MC5 | PASS |
| IMP-04 | 64 core CG1/CG3/CG5 configurations after the ADV-10 condition is evaluated with CG2 | PASS |
| ADV-10 | 36 across CG1/CG2/CG3/CG5 | PASS |

## 4. Required logical assertions

| Assertion | Mechanical result |
|---|---|
| IMP-01 and ADV-02 cannot qualify simultaneously | PASS — zero overlaps across all 216 CP4/CP5/CG6 numeric combinations |
| IMP-03 and ADV-07 cannot qualify simultaneously | PASS — zero overlaps; explicit ADV-07 exclusion applied |
| IMP-04 and ADV-10 cannot qualify simultaneously | PASS — zero overlaps across all 1,296 CG1/CG2/CG3/CG5 numeric combinations |
| IMP-02 excludes exact L2/L2 | PASS |
| IMP-02 excludes every configuration where RM2 and RM5 are both L4/L5 | PASS |
| Optional CP6 never activates ADV-01 | PASS — CP4 and CG4 must independently meet L4/L5 |
| Existing exact all-L2 ES-4 conditions remain unchanged | PASS — all ten registry predicates and destinations unchanged |
| All required non-numeric/inapplicable states fail closed | PASS |

ADV-01's optional CP6 was tested separately: CP6 L4/L5 adds enrichment to the four core CP4/CG4 activations but a high CP6 with either required construct below L4 never activates ADV-01.

## 5. Alternative-support attribution

### ADV-04

Of 80 qualifying configurations:

- 32 qualify through RM2 only;
- 32 qualify through RM5 only;
- 16 qualify through both.

The eventual analytical object must record which route qualified. RM2-only output may refer to pricing architecture but not realization monitoring. RM5-only output may refer to realization evidence but not mature pricing architecture. Both may refer to both practices.

### ADV-06

All approved companion patterns qualify:

- PE1 + RM6;
- PE1 + GM4;
- RM6 + GM4;
- PE1 + RM6 + GM4.

At least one included companion must be L4/L5. Any eventual analytical object must retain the actual companions and must not attribute infrastructure, revenue-model or governance maturity when that construct did not qualify. NS3 Intentional Choice remains neutral and cannot activate.

## 6. Applicability and Structural N/A

Most constructs in the approved selectors do not authorize Structural N/A. The exceptions relevant here are BL1 and BL2; NS3 authorizes Intentional Choice.

- ADV-08 requires numeric BL1 and BL2. Structural N/A in either fails closed.
- ADV-06 requires numeric NS3 L4/L5. Intentional Choice fails closed, preserving the existing neutrality rule.
- Optional CP6 non-numeric/inapplicable means “no enrichment”; it does not affect valid core ADV-01 activation.
- A non-numeric required construct prevents every other IMP or ADV selector using it.

No score substitution, dimension average or neighboring construct can replace a required answer.

## 7. Semantic validation by decision

| ID | What answers establish | Approved exploration or improvement | Validation boundary | Status |
|---|---|---|---|---|
| IMP-01 | Partial-to-established activity, friction and migration practices | Improve end-to-end visibility | No outcome or causation | VALIDATED |
| ADV-01 | Segmented activity trends and evidence-based expansion choices | Explore additional flows in existing relationships | No untapped volume or revenue claim | VALIDATED |
| ADV-02 | Mature adoption, recurring-friction and barrier-resolution evidence | Examine replicable enablement practices | Association only | VALIDATED |
| ADV-03 | Multi-source risk evidence, evidence-led review and calibrated change decisions | Explore applying lessons across initiatives | Cross-initiative application remains a question, not an established practice | VALIDATED |
| IMP-02 | Partial-to-coherent pricing and realization practices | Improve pricing/billing implementation | No leakage or error claim | VALIDATED |
| ADV-04 | Driver decomposition, concentration/sensitivity and pricing and/or realization evidence | Explore commercial responses | Support route must be retained | VALIDATED |
| ADV-05 | Value-aware monetization, alternative-model evaluation and defined proposition role | Explore alternative monetization | At minimum, no change in delivered value is established | VALIDATED WITH PRESENTATION CONSTRAINT |
| ADV-06 | Strategic posture plus actual qualifying feasibility lenses | Test remaining uncertainty | Attribute only present companions | VALIDATED |
| IMP-03 | Partial-to-defined routing, resource and cost views | Improve total-economics evidence | No inefficiency conclusion | VALIDATED |
| ADV-07 | Active routing comparison with resource and cost views | Explore attractiveness under changed conditions | Preserve service/risk/resilience/settlement | VALIDATED |
| ADV-08 | Analyzed balance behavior plus funding and commercial treatment | Explore pricing/arrangement implications | No incorrect valuation | VALIDATED |
| ADV-09 | Driver, dispersion and decision-use evidence | Explore commercial response before portfolio aggregation | No profitability direction inferred | VALIDATED |
| IMP-04 | Partial-to-established growth, investment and capacity evidence | Improve collective sequencing | No resource or feasibility conclusion | VALIDATED |
| ADV-10 | Opportunity, pipeline/conversion, investment and capacity evidence | Explore whether client conversion and implementation capacity support adapting existing growth investments | No conversion outcome, capacity deficiency or investment conclusion | VALIDATED |

## 8. ADV-03 targeted validation

The narrower founder focus is supportable as an exploration opportunity:

- GM2 L4/L5 supplies developing-risk pattern evidence and, at L5, testing/updating of sensing and escalation.
- GM3 L4 explicitly revisits prior decisions and assumptions against new evidence; L5 compares subsequent results with earlier decisions.
- GM4 L4 makes unresolved assumptions and conditions explicit; L5 uses lessons from prior changes to update future evaluation.

At all-L4 qualification, the answers do not establish that lessons are already transferred across initiatives. They do provide a credible basis to examine whether evidence from one initiative should inform another product, rail or investment. The future finding must preserve that distinction.

## 9. ADV-10 final resolution

At the minimum selector:

- CG1 L4 establishes evidence-based growth choices incorporating fit, economics, competition and feasibility.
- CG2 L4 establishes segmented pipeline evidence used to adjust commercial and resource decisions; the cumulative construct supports conversion/non-conversion evidence.
- CG3 L3 establishes explicit investment comparison.
- CG5 L3 establishes visible capacity constraints.

The founder-approved revised focus is:

> Explore whether client conversion and implementation capacity support accelerating, deferring or reshaping existing growth investments.

This focus is supported at the minimum qualification. CG2 provides segmented pipeline and conversion evidence. CG5 L3 explicitly makes relevant capacity constraints across Sales, Product, Implementation, Operations, Technology and management visible to the accountable decision-maker. CG3 L3 provides explicit comparison of material growth investments, including execution feasibility. CG1 L4 establishes credible growth choices incorporating delivery feasibility.

The focus asks whether those established inputs support a change to an existing investment. It does not state that conversion is successful, capacity is inadequate, or an investment should be accelerated, deferred or reshaped. The qualification conditions and all 36 qualifying numeric configurations remain unchanged.

## 10. Representative profile results

Assuming every construct is applicable and numeric:

| Profile | Existing ES-4 | IMP | ADV | Identities |
|---|---:|---:|---:|---|
| All L2 | 10 | 0 | 0 | E4-01 through E4-10 |
| All L3 | 0 | 4 | 0 | IMP-01 through IMP-04 |
| All L4 | 0 | 0 | 10 | ADV-01 through ADV-10 |
| All L5 | 0 | 0 | 10 | ADV-01 through ADV-10 |
| Mixed L2/L3 with two L3 constituents in each IMP set | Only unaffected exact ES-4 sets | 4 | 0 | IMP-01 through IMP-04 |
| Broadly mature with CP4=L1 | Governed Direct/QER outputs as applicable | IMP-01 fails | ADV-01 and ADV-02 fail; unrelated ADV identities may qualify | No contradiction |
| Structurally inapplicable BL1 or BL2 | Other governed outputs unaffected | Unaffected | ADV-08 fails | Correct fail-closed treatment |
| NS3 Intentional Choice | Other governed outputs unaffected | Unaffected | ADV-06 fails | Existing neutrality preserved |

## 11. Independence from production logic

The approved selectors were validated in an external analytical harness. They are not present in production. No Direct, QER, Alignment or ES-4 evaluator was changed. Existing qualification outputs therefore remain exactly as before until a separate implementation is authorized.

**Overall result:** All 14 founder-approved analytical decisions are fully validated, subject to their documented evidence and presentation boundaries. Qualification counts, overlap exclusions and applicability treatment are unchanged.

