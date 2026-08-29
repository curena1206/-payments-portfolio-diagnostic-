# PFI Standard Weight Restoration Reconciliation Report

**Control:** PFI-WO-PRE-RAT-001 follow-on computational traceability and downstream reconciliation

**Status:** Evidence-only reconciliation; no governed or production change authorized

**Repository baseline inspected:** `ab58b08bc74d3ce7c2e234b00b6bd9af048e3510`

**Authoritative methodological source inspected:** *PFI Strategy Review Working Record, Updated v28*

**Related implementation authority inspected:** *PFI Assessment Experience & Output Working Record v1.11*, *PFI Implementation Workplan v0.1.1*, and controlled Gate 3/Gate 4 artifacts

## Executive determination

The locked Jeffreys-smoothed Bradley-Terry computation is independently reproducible from the 21 documented pairwise judgments. It produces Table 9's earlier “Final and Locked” vector:

| Dimension | Calculation weight | Table 9 display weight |
|---|---:|---:|
| Client Value & Commercial Relevance | 31.86644094676737% | 31.87% |
| Governance & Operating Model | 18.85709850243443% | 18.86% |
| Revenue Architecture | 18.85709850243443% | 18.86% |
| Multi-Rail Strategy & Future Readiness | 11.67743903813556% | 11.68% |
| Balance Sheet Contribution | 7.231366080617768% | 7.23% |
| Margin & Cost Structure | 7.231366080617768% | 7.23% |
| Growth Engine Quality | 4.279190848992676% | 4.28% |
| **Total** | **100.0000000000000%** | **100.01%** |

No source-supported derivation was recovered for the later operational vector `31.87 / 18.86 / 18.86 / 11.52 / 10.51 / 6.25 / 2.13`. The earlier forensic determination therefore remains controlling: the reproducible vector is the only weight set with a documented computational lineage. This report does not itself restore it; governed propagation remains a separate authorization.

Restoration would not be a numerically silent correction. It would change MP-01 from `74.223714...` to `74.776043...` (one-decimal control `74.2 -> 74.8`; current public whole-number treatment `74 -> 75`), change several sensitivity examples, and cause one five-dimension subset to cross from Adjusted-eligible to weight-coverage failure. Those downstream facts must be amended together if restoration is authorized.

## 1. Reproducible computation

### 1.1 Governed input

The computation uses exactly the 21 comparisons documented in v28 Sections 45-48 and used by the fitted model in Sections 50-55. Seven dimensions imply 21 unordered pairs, so the input is complete rather than sampled.

Thirteen dominance judgments:

1. Client Value > Governance
2. Client Value > Multi-Rail
3. Client Value > Revenue
4. Client Value > Growth
5. Client Value > Balance Sheet
6. Client Value > Margin
7. Revenue > Multi-Rail
8. Revenue > Growth
9. Revenue > Balance Sheet
10. Revenue > Margin
11. Multi-Rail > Growth
12. Balance Sheet > Growth
13. Margin > Growth

Seven direct trade-off judgments:

1. Governance > Multi-Rail
2. Governance = Revenue
3. Governance > Growth
4. Governance > Balance Sheet
5. Governance > Margin
6. Multi-Rail > Balance Sheet
7. Multi-Rail > Margin

One explicit equivalence judgment: Balance Sheet = Margin.

The machine-readable input is [`weight-restoration/bradley-terry-input.json`](weight-restoration/bradley-terry-input.json). It preserves input order, relation, and v28 evidence category; it contains no inferred comparisons.

### 1.2 Locked smoothing rule

V28 Section 50 records complete separation under ordinary Bradley-Terry because Client Value is undefeated and Growth is winless. It rejects an unvalidated phantom opponent and locks symmetric Jeffreys smoothing over observed pairs.

The executable interpretation is:

- decisive observation `1 / 0` plus `0.5 / 0.5` -> smoothed counts `1.5 / 0.5`;
- equivalence observation `0.5 / 0.5` plus `0.5 / 0.5` -> smoothed counts `1 / 1`.

This is applied once to every one of the 21 observed pairs.

### 1.3 Estimation method

The reproducible artifact [`weight-restoration/reproduce-standard-weights.mjs`](weight-restoration/reproduce-standard-weights.mjs) fits the Bradley-Terry maximum-likelihood strengths by the standard minorization-maximization update:

`lambda_i(next) = W_i / sum[j != i](N_ij / (lambda_i + lambda_j))`

where `W_i` is dimension `i`'s smoothed win total and `N_ij` is the total smoothed comparison count for pair `i,j`. Each iteration normalizes strengths to sum to one. The stop rule is maximum component change at or below `1e-16`; the checked run reaches machine-precision stability in 94 iterations with maximum component change `5.551115123125783e-17`.

Run from the repository root:

```text
node docs/reconciliation/weight-restoration/reproduce-standard-weights.mjs
```

The script fails if there are not exactly 21 pairs or if any reproduced two-decimal weight differs from Table 9.

### 1.4 Precision determination

Two independent numerical executions were compared:

- the committed JavaScript/IEEE-754 artifact above; and
- an 80-decimal-digit Decimal implementation of the same MM equations, converged to component change below `1e-70`.

The high-precision reference vector is:

| Dimension | High-precision reference percent |
|---|---:|
| Client Value | 31.866440946767370400686184830071079507324175069053020888967220 |
| Governance | 18.857098502434427539250777816610837241589127210167834485640700 |
| Revenue | 18.857098502434427539250777816610837241589127210167834485640700 |
| Multi-Rail | 11.677439038135563148279519172526328297450737886381369492015337 |
| Balance Sheet | 7.231366080617767866600760577532916840553083674725834044146425 |
| Margin | 7.231366080617767866600760577532916840553083674725834044146425 |
| Growth | 4.279190848992675639331219209115084030940665274778272559443195 |

The high-precision solution is a reproducibility reference, not a claim that the judgment input supports 60 decimal places of substantive measurement certainty. For the current TypeScript runtime, the maximum trustworthy computational representation is ordinary IEEE-754 double precision—approximately 15 significant decimal digits. The calculation vector in the executive table is therefore the appropriate implementation-level vector.

The calculation vector is normalized to 100% (the executable binary floating-point sum may print as `100.00000000000001`, a representational residue). Table 9's independently rounded two-decimal publication values sum to **100.01%**, not 100.00%. That one-basis-point display artifact is direct arithmetic and must not be hidden. It is another reason the Table 9 display values cannot be used as computational weights. Choosing whether and how a future publication reconciles the displayed total is a governance/presentation decision outside this evidence-only work order.

## 2. Downstream artifact inventory

### 2.1 Governed and controlled documents requiring amendment

| Artifact | Location / control | Unsupported-weight dependency | Required governed action if restoration is authorized |
|---|---|---|---|
| PFI Strategy Review Working Record Updated v28 | Sections 78, 83, 85, 87-90, 91, 93, 96 and related checkpoints | Later vector is repeatedly called authoritative; cumulative coverage controls include 69.59, 81.11, 91.62, 97.87 and remaining-weight values | Bounded supersession restoring Table 9 calculation lineage; recalculate every cumulative control and remove competing locked state |
| PFI Assessment Experience & Output Working Record v1.8.2, v1.9, v1.10.1, v1.11 | Gate 2A/2B fixture descriptions, weight-visibility findings, Gate 3 calculation disclosure and validation disposition | Explicit 31.87/18.86/6.25/2.13 values and 74.2 MP-01 validation claim | Amend current authoritative v1.11 and identify superseded archival versions; preserve qualitative UX findings that do not depend on magnitude |
| Gate 3E-3 Mixed-Profile MP-01 v0.2.1 and v0.3.3 | Weight table, Standard Result, simulation copy | Uses all seven unsupported weights and 74.2 | New controlled fixture revision with unchanged 49 responses/dimension scores and recomputed 74.8 control |
| Gate 3E-3 Executive Review v0.3 | Result review | Evaluates 74.2 | Amend or append controlled numerical correction; executive qualitative disposition requires confirmation against 74.8 |
| Gate 4D Validation Plan/Test Matrix v0.2 | Result orientation and participant prompts | Names 74.2 | Update numerical stimulus only; preserve empirical test design |
| Gate 4D Validation Results Register v0.1 | 4D-10 and E-04 | Names 74.2 | Update the recorded control/stimulus; do not rewrite observed evidence without a governed validation disposition |
| PFI Implementation Workplan v0.1.1 | Approved synthetic fixtures | Requires MP-01 to reproduce 74.2 | Amend golden exit control to restored value before implementation propagation |
| Pending Issues / classification review material | Direct verification, 91.6/Margin45, sensitivity logic | Treats later vector as v28-authoritative | Correct numerical examples and state that the classification proposal remains pending, not governed methodology |

Historical versions remain evidence and should not be silently rewritten. A governed amendment should name which version becomes authoritative and preserve the earlier versions as superseded records.

### 2.2 Current repository implementation requiring later propagation

| Path | Dependency | Required implementation change later |
|---|---|---|
| `src/domain/pfi/pfi-model.v28.json` | Seven operational constants | Replace with calculation weights, not two-decimal display weights; preserve dimension scores/question content |
| `src/domain/results/scoring.ts` | Standard composite, Adjusted renormalization, coverage gate, missing-weight disclosure consume model weights | Logic remains; outputs change through restored constants. Re-verify threshold comparisons with floating-point tolerance policy |
| `src/components/ResultsExperience.tsx` | Methodology weight disclosure, Standard/Adjusted display, missing-dimension disclosure | No structural change required; displayed weights and recomputed results change |
| `src/fixtures/mp-01.golden.json`, `src/fixtures/manifest.json`, `src/fixtures/schema.ts` | 74.2 literal controls | Update expected Standard control to 74.8; keep all 49 response option IDs and seven dimension controls unchanged |
| `tests/pfi-model.contract.test.ts` | Exact unsupported vector and 100 sum | Replace with restored calculation vector plus separate publication/display assertion if authorized |
| `tests/mp01-golden.test.ts`, `tests/i6-integration-release.test.ts`, `tests/fixture-loader.test.ts` | 74.2 | Update to independently computed 74.8; preserve signal/strength/agenda/intentional-choice controls |
| `tests/results-experience.test.tsx` | MP-01 raw `74.223714...`, 74.2, public 74; synthetic Adjusted `95.74`/missing Growth `4.26` | Update MP-01 to `74.776043...`, 74.8, public 75. Replace the internally inconsistent synthetic Growth control with restored 4.279190... and coverage 95.720809... or generate it from model data |
| `tests/result-engine.test.ts` | first-five coverage 91.62; low-weight five coverage 49.27 | Update to restored 88.489... and 49.276...; add the newly exposed missing-Client-Value-plus-Growth 65% crossing case |
| `docs/implementation/decision-defect-log.md`, `docs/implementation/i6-release-readiness.md` | Records unsupported vector/74.2 as passed validation | Add governed correction references; do not erase prior review history |
| Generated `dist/` and CarlosUrena.com `/pfi/assets/` bundle | Compiled model, scoring, disclosures, MP-01 behavior | Rebuild only after source/test/fixture governance; do not patch generated JavaScript |

`src/domain/results/types.ts`, `src/domain/pfi/schema.ts`, question/option catalog, Signal/SRI/Profile/Pattern/Agenda generators, persistence, recovery, and commercial bridge contain no independent numeric weight constants. They still require regression coverage because generated result objects flow through them, but no methodology rewrite is indicated.

### 2.3 Published and sample output impact

The current static PFI bundle in the CarlosUrena.com publication repository contains the compiled unsupported vector and calculation/disclosure logic. It must eventually be regenerated from a governed source revision. Current route shells and unrelated website files are not weight-dependent.

There is no separate production PDF generator in the inspected implementation. Gate 3/4 DOCX, PPTX/PDF renderings, screenshots, test evidence images, and any sample report showing 74.2 or the unsupported weight list must be regenerated or explicitly superseded. Visual geometry is not automatically invalidated, but every numeric snapshot is suspect until checked.

No persisted assessment response contains weights or composite output in the inspected I1 contracts. Recalculation from the same 49 option IDs therefore preserves respondent evidence and changes only derived results. If any external downloaded/cached result was stored outside this repository, its versioning and regeneration policy is not recoverable from available evidence and must be separately inventoried before release.

## 3. Recomputed controlled results

All calculations below preserve the input Dimension Results and change only the weight vector. “Old” means the unsupported operational vector; “restored” means the calculation vector reproduced in Section 1.

### 3.1 Primary cases

| Case | Preserved dimension profile | Old composite | Restored composite | One-decimal control | Current whole-number presentation | Classification impact |
|---|---|---:|---:|---:|---:|---|
| MP-01 | 94.285714, 91.428571, 88.571429, 31.428571, 34.285714, 28.571429, 57.142857 (model order) | 74.22371428571428 | 74.77604371506130 | 74.2 -> 74.8 | 74 -> 75 | **NUMERIC EXAMPLE REQUIRES UPDATE; FIXTURE REQUIRES UPDATE.** Proposed 70-89 classification would remain unchanged, but it is not governed. |
| 91.6 / Margin 45 comparison | CV 97; Gov 94; Revenue 96; Balance 91; Multi-Rail 93; Margin 45; Growth 84 | 91.60710000000000 | 91.02813136124985 | 91.6 -> 91.0 | 92 -> 91 | **NUMERIC EXAMPLE REQUIRES UPDATE.** Proposed >=90 classification remains unchanged; interpretation test remains applicable. |
| Extreme isolated Margin=0 | All other dimensions 100; Margin 0 | 93.75000000000000 | 92.76863391938224 | 93.8 -> 92.8 | 94 -> 93 | **NUMERIC EXAMPLE REQUIRES UPDATE.** Proposed >=90 classification remains unchanged. |

The first two input profiles are explicitly recoverable from controlled artifacts. The extreme `all-other-dimensions=100 / Margin=0` profile is the canonical mathematical boundary evaluated here. If an earlier review used a different Margin=0 profile, that input was not recovered and its result cannot be claimed reproduced.

### 3.2 Six dimensions at 95, one at 50

| Dimension at 50 | Old | Restored | Old whole | Restored whole | Sensitivity disposition |
|---|---:|---:|---:|---:|---|
| Client Value | 80.6585 | 80.66010157395469 | 81 | 81 | UNCHANGED LOGIC |
| Governance | 86.5130 | 86.51430567390452 | 87 | 87 | UNCHANGED LOGIC |
| Revenue | 86.5130 | 86.51430567390452 | 87 | 87 | UNCHANGED LOGIC |
| Balance Sheet | 89.8160 | 91.74588526372200 | 90 | 92 | **MATERIAL CONCLUSION CHANGED under raw 90-threshold application; numeric example changes in all cases.** |
| Multi-Rail | 90.2705 | 89.74515243283899 | 90 | 90 | **MATERIAL CONCLUSION CHANGED under raw 90-threshold application; numeric example changes in all cases.** |
| Margin | 92.1875 | 91.74588526372200 | 92 | 92 | NUMERIC EXAMPLE REQUIRES UPDATE |
| Growth | 94.0415 | 93.07436411795330 | 94 | 93 | NUMERIC EXAMPLE REQUIRES UPDATE |

This table demonstrates why the pending midpoint/rounding decision matters. Applying a proposed `90` threshold to full-precision composites changes the Balance Sheet and Multi-Rail labels in opposite directions. Applying a label after whole-number publication would not produce those same transitions because both relevant values publish as 90. The current methodology does not authorize either classification chain. This is sensitivity evidence only, not a classification decision.

### 3.3 Adjusted Composite eligibility and renormalization

The >=5 scored dimensions and >=65% Standard-weight coverage rules are unchanged. Their numeric inputs change.

- First five dimensions in current model order (Client Value, Governance, Revenue, Balance Sheet, Multi-Rail): coverage `91.62% -> 88.48944207038916%`; still Adjusted-eligible.
- Five lower-weight dimensions excluding Client Value and Governance: coverage `49.27% -> 49.27646055079821%`; still weight-coverage failure.
- Five scored dimensions missing Client Value and Growth: coverage `66.00% -> 63.85436820423995%`; **eligibility changes from Adjusted to Insufficient Basis / weight coverage**.

All other five-dimension eligibility outcomes retain their pass/fail side under the 65% rule. Every six-dimension subset remains eligible. Adjusted numeric scores will also change whenever dimensions differ because the restored weights are renormalized over the scored subset; each controlled Adjusted fixture therefore requires recalculation even when eligibility is unchanged.

### 3.4 Unaffected result facts

Restoration does not change the seven Dimension Results, N/A denominator treatment, four-question evidence floor, response path, Signal/SRI activation, Formal Strength rule, dimension-level Agenda rule, Intentional-Choice register, Pattern construction, question text, or respondent presentation order. MP-01 therefore retains:

- seven existing Dimension Results;
- eight Signals;
- three Formal Strength dimensions;
- three dimension-level Examination Agenda dimensions;
- one ordinary scored dimension;
- M4 Level-3 Intentional-Choice handling; and
- its governed Pattern kind and evidence facts.

Only composite/coverage-derived facts, their display, and records that cite them require amendment.

## 4. Classification-impact assessment

Classification remains a pre-ratification proposal. Nothing in this report converts it into final methodology.

| Proposed conclusion/control | Disposition after restoration | Basis |
|---|---|---|
| Threshold derivation 30/50/70/90 from 0-5 midpoints | **UNCHANGED LOGIC** | Weight restoration does not alter the question scale, linear dimension transform, or mathematical midpoint locations. Midpoint-exceedance and boundary/rounding treatment remain pending. |
| Standard-only classification scope | **UNCHANGED LOGIC** | Restored weights do not authorize classification for Adjusted or no-composite states. |
| Neutral construct-stage alternative rejection | **UNCHANGED LOGIC** | The separation between question-level response states and aggregate labels is not weight-specific. Numerical examples supporting it require correction. |
| Extreme-profile interpretation | **NUMERIC EXAMPLE REQUIRES UPDATE** | All-other-100/Margin0 moves 93.75 -> 92.7686; the proposed broad interpretation remains the same. |
| Margin=0 sensitivity | **NUMERIC EXAMPLE REQUIRES UPDATE** | Margin's weight increases from 6.25 display to 7.23 display/calculation 7.231366..., so isolated Margin weakness has greater composite effect. |
| 91.6 / Margin45 comparison | **NUMERIC EXAMPLE REQUIRES UPDATE** | Composite becomes 91.0281 (91.0 control; whole 91), while the visible Margin45 divergence is unchanged. |
| Six-at-95 / one-at-50 test | **MATERIAL CONCLUSION CHANGED** for Balance Sheet and Multi-Rail under raw-threshold classification; otherwise numeric updates | Weight ordering between these dimensions reverses relative to the unsupported vector. Exact label conclusion depends on unresolved rounding/classification chain. |
| MP-01 classification example, if used | **FIXTURE REQUIRES UPDATE** | 74.2 -> 74.8; proposed 70-89 position remains the same. |

No classification label, band, or threshold is recommended here. The outstanding classification governance question remains: is a proposed classification derived from the full-precision Composite or from the published whole number, and what exact midpoint-exceedance rule applies? That decision must be made before the Balance Sheet/Multi-Rail sensitivity can receive a final qualitative disposition.

## 5. Required governed propagation package

If restoration is authorized, the smallest coherent propagation must include all of the following in one controlled sequence:

1. Amend v28 (or issue its named successor) to explicitly restore the computational Table 9 vector and supersede Sections 78 onward where they repeat the unsupported vector.
2. State separately the calculation vector and two-decimal publication vector; forbid calculation from rounded publication weights.
3. Recalculate every cumulative-weight checkpoint and Adjusted coverage example.
4. Revise MP-01's composite control from 74.2 to 74.8 without changing its 49 responses or dimension facts.
5. Revise Workplan, Working Record, validation plan/register, Executive Review control, decision log, and release-readiness references that name 74.2 or the unsupported vector.
6. Update the single model constant source, then allow Standard/Adjusted results and disclosures to derive from it.
7. Update/add boundary tests, especially the five-dimension missing-Client-Value-plus-Growth eligibility transition.
8. Rebuild generated web/publication artifacts and numerical evidence images from governed source; never patch compiled output.
9. Version regenerated results so older 74.2 artifacts are visibly superseded rather than silently altered.
10. Keep midpoint-exceedance/classification work separately pending until ratified.

## 6. Repository integrity

This reconciliation adds documentation and a standalone evidence computation only. It does **not** change:

- `src/` production code or constants;
- any test or fixture;
- any authoritative DOCX/PDF/PPTX;
- any publication artifact;
- any result, eligibility, classification, or rendering behavior; or
- any persisted assessment data.

The reproducibility script reads only its local evidence input and uses Node built-ins. It does not import the production model, so it independently tests the documented lineage rather than echoing the current unsupported constants.

## Final status

RESTORATION RECONCILIATION COMPLETE — READY FOR GOVERNED PROPAGATION
