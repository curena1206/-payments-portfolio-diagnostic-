# PFI Pre-Ratification Reconciliation Report

**Work order:** PFI-WO-PRE-RAT-001  
**Status:** Completed within pre-ratification authority  
**Review date:** 28 August 2026  
**Implementation baseline inspected:** `5e39d9becfe4e4faeec290ec55d2c0fd993ac989`

## Authority and scope

This report completes the four workstreams authorized by PFI-WO-PRE-RAT-001.
It does not ratify or implement PFI Classification, midpoint-exceedance
rounding, web/PDF classification scope, Dimension classification, Adjusted
Composite classification, a new Pattern-selection method, or a redesign of the
Detailed PFI Report.

The source hierarchy used for scoring and weighting was:

1. **PFI Strategy Review Working Record v28**, especially Sections 20, 37-61,
   78, 96, and 99-100.
2. **PFI Assessment Experience & Output Working Record v1.11**, which identifies
   v28 as the frozen methodological authority and governs the implemented output
   boundaries.
3. **PFI Target Experience & Output Design Working Record v1.1.14**, for the
   later target web/PDF architecture and governed contradiction map.
4. Gate 3 and Gate 4 controlled artifacts, prototypes, wireframes, the
   implementation workplan, current implementation, automated tests, and the
   legacy implementation only in their documented supporting roles.

The corpus inspected included 29 available PFI/related Word records, the PFI
Gate 4A-4C presentation prototypes, four Gate 3.3D PDF artifacts, the v6.10
HTML prototype, the current PFI source/test/fixture/documentation tree, the
published static PFI artifact, and the preserved legacy diagnostic source.

---

# Workstream 1 - Adjusted Composite 65% Reconciliation

## 1. Authoritative control

v28 Section 61.2 is explicit:

- at least **five of seven dimensions** must have valid numeric scores; and
- those scored dimensions must represent at least **65% of Standard PFI weight**.

The count gate is evaluated first. If it clears, the weight-coverage gate is
evaluated. When both clear, the Adjusted Composite is calculated as:

`Adjusted PFI = sum(weight_i * Dimension_i) / sum(weight_i)`

for scored dimensions only. Missing dimensions are not imputed. If either gate
fails, no aggregate is produced. Sources: v28 Sections 61.2-61.4; Working Record
v1.11 Sections 5.4, 11.3, 12.7.4, and 12.8.2.

## 2. Occurrence and logic inspection

| Location | Observation | Disposition |
|---|---|---|
| `src/domain/results/scoring.ts` | `evaluateCompositeEligibility` requires five dimensions and rejects coverage `< 65` | Correct; unchanged |
| `src/components/ResultsExperience.tsx` | Composite-not-available copy states at least five dimensions and at least 65% | Correct; unchanged |
| `tests/result-engine.test.ts` | Tests 65.000 as Adjusted, 64.999 as weight failure, and four dimensions as count failure | Correct boundary coverage; unchanged |
| `tests/results-experience.test.tsx` | A synthetic no-composite rendering fixture contains `standardWeightCoveragePercent: 60` | Not a 60% eligibility rule. It is an intentionally failing coverage fact rendered under the 65% rule; unchanged |
| v28 Sections 61.2 and 66 | State 65% explicitly | Authoritative; unchanged |
| Working Record v1.11 | Repeats the five-dimension/65% rule and reason ordering | Correct; unchanged |
| Gate 3E-3 Output Drafting Prototypes v0.2.2 and v0.3.2 | Weight-failure copy states 65% | Correct; unchanged |
| Pending Issues | Says downstream material contains 60% in places | Control warning, not an identified artifact occurrence |
| Preserved legacy `payments-portfolio-diagnostic/model.js` | Contains response ranges such as “More than 60%” for revenue concentration | Unrelated question content, not Adjusted Composite coverage; unchanged |

Searches also covered `60 percent`, `0.60`, `65 percent`, `0.65`,
Adjusted-eligibility wording, valid-dimension counts, weight coverage, and
Composite Not Available logic. No confirmed active or governed artifact in the
available corpus applies 60% as the Adjusted eligibility threshold.

## 3. Correction result

**No 60% threshold defect was found to correct.** No code, fixture, governed
artifact, prototype, PDF, or specification was changed under Workstream 1.
Changing the 60% value in the no-composite UI test would weaken the test by
removing a legitimate below-threshold fact; changing the legacy revenue-
concentration response would alter unrelated legacy questionnaire content.

## 4. Regression verification

The inspected implementation preserves:

- Standard Composite only when all seven dimensions are scored;
- Standard calculation using the fixed seven weights with no redistribution;
- equal applicable-question weighting and the four-question dimension floor;
- valid N/A removal from the denominator with no numeric contribution;
- separate count-failure and weight-coverage-failure no-composite reasons;
- Adjusted renormalization over scored dimensions only;
- no imputation; and
- mandatory Adjusted disclosure facts.

No unresolved 65% methodological ambiguity was found. The only unresolved issue
is evidentiary: the Pending Issues statement does not identify where the alleged
downstream 60% references reside, and they were not present in the available
corpus.

---

# Workstream 2 - Standard PFI Weight Derivation and Lineage

## 1. Source-traceability chain

| Derivation stage | Source | What the source establishes |
|---|---|---|
| Meaning of importance | v28 Section 20 | Standard weight is based only on how much a dimension matters to franchise health; applicability and actionability are separate |
| Candidate criteria | v28 Section 20 | Economic Impact, Durability Impact, and initially Failure Severity |
| Ordinal status | v28 Sections 20 and 39 | The 1-5 importance rubric is ordinal, not interval or ratio; a 5 is not five times a 1 |
| Criterion reconciliation | v28 Sections 35-39 | Failure Severity substantially overlaps Durability and is removed from weighting; Economic Impact and Durability remain |
| Equal criterion standing | v28 Sections 40 and 42 | Neither Economic Impact nor Durability automatically controls trade-offs; ordinal gaps cannot be used as cardinal distances |
| Pairwise relationship construction | v28 Sections 43-48 | All 21 dimension pairs are resolved as direction or equivalence; relationship-strength descriptions remain ordinal/audit evidence |
| Conversion-method comparison | v28 Sections 49-51 | Rank-sum, score accumulation, proportional adjustment, ordinary Bradley-Terry, phantom-opponent regularization, and relationship-strength extensions are examined |
| Bradley-Terry selection | v28 Sections 50 and 58 | Pairwise outcomes are treated as evidence of latent relative importance; the method fits the generated evidence without treating ordinal ratings as cardinal distances |
| Complete separation | v28 Sections 50 and 58 | Client Value is undefeated and Growth is winless, so ordinary maximum-likelihood Bradley-Terry has no finite estimate |
| Smoothing choice | v28 Sections 50, 52, and 58 | Jeffreys-style symmetric smoothing on observed pairs resolves separation without an invented opponent or free-standing strength parameter |
| Relationship-strength exclusion | v28 Sections 51 and 58 | Qualitative strength categories cannot be assigned defensible numeric magnitudes; binary direction plus equivalence is retained |
| Earlier fitted weights | v28 Sections 52 and 55 | 31.87, 18.86, 18.86, 11.68, 7.23, 7.23, 4.28 (ordered Client Value, Governance, Revenue, Multi-Rail, Balance Sheet, Margin, Growth) |
| Earlier scenario test | v28 Section 54 | The earlier fitted table is tested through three contrasting franchise scenarios and declared passed |
| Competing “final” state | v28 Sections 55-58 | The earlier fitted table is called final and locked and its conversion rationale is documented |
| Current numerical control | v28 Section 78 | A different table is declared the locked numerical control and all alternatives are said not to supersede it |
| Current control reconfirmation | v28 Sections 96 and 99 | Current weights sum to 100%; questionnaire/scoring architecture closes without reopening weighting |

## 2. Why the ordinal ratings could not be converted directly

The original importance ratings identify ordered categories, not measurable
distances. The source therefore rejects treating a two-category difference as
twice a one-category difference or treating a 5 as five times a 1. Economic
Impact and Durability also have equal standing but no defined cross-axis
exchange rate. Direct arithmetic conversion, gap-based trade-off resolution,
and score accumulation would introduce cardinal information that the source
did not generate. Sources: v28 Sections 20, 39-42, and 49-51.

## 3. Why Bradley-Terry and why smoothing

Bradley-Terry models each pairwise outcome as:

`P(i > j) = lambda_i / (lambda_i + lambda_j)`

where positive `lambda` values represent latent relative importance. It was
selected because the approved process ultimately produced a complete set of
pairwise wins/losses/equivalences rather than cardinal distances.

Ordinary maximum likelihood fails because Client Value wins every comparison
and Growth loses every comparison. Their finite strengths can continually move
apart while improving likelihood, producing complete separation. A phantom
opponent was rejected because the output varied materially with an invented
opponent strength. Jeffreys-style symmetric smoothing was selected because it
regularizes only the observed pair structure and produces a stable interior
solution. Sources: v28 Sections 50, 52, and 58.

## 4. Reproduction result

The earlier table was independently reproduced from the documented 21 pairwise
relationships using the source-described binary/equivalence input and symmetric
half-outcome smoothing on each observed pair. Iterative Bradley-Terry fitting,
normalized to 100%, produced:

| Dimension | Reproduced | v28 Sections 52/55 |
|---|---:|---:|
| Client Value & Commercial Relevance | 31.8664% | 31.87% |
| Governance & Operating Model | 18.8571% | 18.86% |
| Revenue Architecture | 18.8571% | 18.86% |
| Multi-Rail Strategy & Future Readiness | 11.6774% | 11.68% |
| Balance Sheet Contribution | 7.2314% | 7.23% |
| Margin & Cost Structure | 7.2314% | 7.23% |
| Growth Engine Quality | 4.2792% | 4.28% |

This establishes that the documented pairwise structure and smoothing are
sufficient to reproduce the **earlier** table. The exact half-outcome
pseudo-count equation is not printed in v28; it is the mathematically consistent
reproduction of the source's “Jeffreys-style symmetric smoothing applied only
to the pairs actually observed” description and exactly matches all seven
reported values.

## 5. Competing-lock resolution finding

The current authoritative weights are unambiguous as an operational control:

| Dimension | Current authoritative weight |
|---|---:|
| Client Value & Commercial Relevance | 31.87% |
| Governance & Operating Model | 18.86% |
| Revenue Architecture | 18.86% |
| Balance Sheet Contribution | 11.52% |
| Multi-Rail Strategy & Future Readiness | 10.51% |
| Margin & Cost Structure | 6.25% |
| Growth Engine Quality | 2.13% |

Sources: v28 Sections 78, 96, and 99; Working Record v1.11; controlled MP-01
artifacts; current model and tests.

However, the available source does **not** establish how the earlier reproduced
Bradley-Terry table became this current table. No located passage documents a
new pairwise matrix, additional constraints, modified smoothing, scenario-based
reallocation, manual governance adjustment, model correction, or formal
supersession rationale. Section 78 asserts the later control but does not supply
the transition mechanism. The later table cannot be reproduced from the
documented 21-pair input using the documented conversion.

**Finding: GOVERNANCE DECISION REQUIRED.** The current values remain the
operative weights, but their exact derivation/transition lineage is not
reconstructable from the available evidence. It would be inaccurate to state
that the documented Bradley-Terry calculation generated the current last four
weights.

## 6. Draft executive explanation - non-authoritative

Standard PFI gives greater weight to dimensions that the methodology judged to
matter more to overall payments-franchise health through two complementary
lenses: economic impact and durability of performance. The judgments were made
comparatively across all seven dimensions rather than by treating ordinal
ratings as arithmetic quantities. Pairwise comparisons were converted into a
stable percentage model using a regularized Bradley-Terry approach and then
stress-tested against contrasting franchise profiles. The current governed
weights are fixed across Standard PFI assessments; they represent contribution
to the Standard Composite, not the institution-specific strategic importance
of a dimension. Before this explanation can claim to account for the exact
current percentages, governance must document the transition from the earlier
reproduced model output to the later numerical-control table.

## 7. Draft technical explanation - non-authoritative

1. Define dimension importance through Economic Impact and Durability Impact;
   exclude applicability, actionability, universality, and Failure Severity
   from the weighting input.
2. Treat the two 1-5 profiles as ordinal categories only.
3. Resolve all 21 dimension pairs substantively as win/loss/equivalence.
4. Exclude qualitative relationship-strength categories from estimation
   because no governed cardinal mapping exists.
5. Fit latent positive strengths under the Bradley-Terry probability model.
6. Address complete separation caused by undefeated Client Value and winless
   Growth using symmetric Jeffreys-style smoothing on observed pairs.
7. Normalize fitted strengths to 100%.
8. The available pairwise evidence reproduces the earlier
   31.87/18.86/18.86/11.68/7.23/7.23/4.28 table.
9. The later 31.87/18.86/18.86/11.52/10.51/6.25/2.13 control is authoritative
   but lacks a documented transformation from step 8. Independent review cannot
   reproduce that transition without a new source or governance decision.

---

# Workstream 3 - Classification and Whole-Number Impact Audit

**Status: analysis only. No proposed behavior was implemented.**

## 1. Current precision and presentation behavior

| Layer | Current behavior | Source |
|---|---|---|
| Question evidence | Integer 0-5 | catalog/schema |
| Dimension calculation | Full JavaScript number precision: applicable mean x 20 | `scoring.ts` |
| Composite calculation | Full JavaScript number precision through weighted sum and division | `scoring.ts` |
| Domain `displayScore` | One decimal, `Math.round((value + EPSILON) * 10) / 10` | `scoring.ts` |
| Web Composite display | Whole number via `Math.round(displayScore)` | `ResultsExperience.tsx` |
| Web Dimension display | Whole number via `Math.round(displayScore)` | `ResultsExperience.tsx` |
| Adjusted coverage display | Two decimals with `toFixed(2)` | `ResultsExperience.tsx` |
| Persistence | Responses are persisted; generated result numbers are calculated, not written as canonical assessment evidence | assessment persistence contracts |
| PDF | No production Detailed PFI Report generator exists in the current PFI repository | repository inventory |

Current whole-number display uses conventional JavaScript rounding, where an
exact positive `.5` rounds upward. It does not implement midpoint-exceedance.

There is also a **double-rounding dependency**: the UI rounds the already
one-decimal `displayScore`, not the full-precision `score`. For example, a
full-precision value just below `89.5` may first become `89.5` at the domain
display boundary and then become `90` in the UI. Any authorized future
whole-number rule must operate once on the full-precision result and must not
classify a value that has already been rounded to one decimal.

## 2. Current computational independence

- Signal activation consumes integer question scores only.
- Formal Strength consumes full-precision Dimension `score >= 80` plus Signal
  absence.
- Dimension-level Examination consumes full-precision Dimension `score <= 40`.
- Pattern consumes governed Profile/Signal/Agenda facts, not displayed numbers.
- Standard/Adjusted/Composite Not Available eligibility consumes dimension
  states/counts and full weight coverage, not displayed scores.
- N/A and evidence-floor behavior occur before presentation rounding.
- No analytics consumer or persisted raw/generated result field was located.

Accordingly, presentation rounding can remain computationally neutral, but only
if future implementation does not replace raw domain values, qualification
inputs, fixture controls, or stored responses with published integers.

## 3. Affected implementation paths if later authorized

### Domain and result contract

- Add a single, explicitly named published-whole-number formatter operating on
  full precision.
- Decide through ratification whether existing one-decimal `displayScore`
  remains an internal/test control or is retired from the presentation contract.
- Add Standard-only classification as a derived presentation/result fact; do
  not add it to Adjusted or no-composite branches without separate authority.
- Preserve raw `score` as the source for all existing qualification.

### Web Results

- `ResultsExperience.tsx`: Result hero, methodology disclosure, and any future
  five-position scale/classification treatment.
- Keep Dimension Results unclassified; only their numeric presentation rule is
  in the proposed whole-number scope.
- Add accessible text that communicates the classification and current position
  without relying on color or spatial position alone.
- Preserve responsive behavior at 320/375/768/1280 and avoid turning the scale
  into a full-screen verdict.

### Tests and fixtures

- `result-engine.test.ts`: raw precision, classification isolation, and pure
  formatter boundaries.
- `results-experience.test.tsx`: hero/scale semantics, Standard-only behavior,
  responsive/accessibility checks, and no Adjusted/no-composite classification.
- `mp01-golden.test.ts` and `i6-integration-release.test.ts`: preserve 74.2 as
  the governed calculation control even if published display is 74.
- Fixture schemas/manifests: do not replace one-decimal golden controls with
  published integers; add separately named expected presentation values if
  needed.
- Commercial bridge invariance tests: classification must not influence copy,
  hierarchy, consent, or Discussion Request behavior.

### Detailed Report

No production PDF pipeline currently exists to share or diverge from the web
formatter. Future report generation must consume the same governed raw result,
published-number function, and Standard-only classification resolver rather
than reimplementing them in a PDF template. Report/version metadata must make
the rounding/classification rule interpretable for regenerated and downloaded
point-in-time artifacts.

## 4. Required future boundary fixtures

These fixtures are specified only; expected proposed behavior is not implemented.

| Boundary | Below | Exact midpoint | Above |
|---|---:|---:|---:|
| 29/30 | 29.4999 | 29.5000 | 29.5001 |
| 49/50 | 49.4999 | 49.5000 | 49.5001 |
| 69/70 | 69.4999 | 69.5000 | 69.5001 |
| 89/90 | 89.4999 | 89.5000 | 89.5001 |
| Ordinary 84/85 | 84.4999 | 84.5000 | 84.5001 |

Each boundary suite must assert separately:

1. raw value retained unchanged;
2. published integer;
3. classification derived from the published integer only where the Composite
   state is Standard;
4. unchanged Signals/Profile/Pattern/Agenda facts;
5. unchanged eligibility, N/A, and weights; and
6. identical web/PDF output when a PDF pipeline exists.

Current tests cover one-decimal rounding (`74.25 -> 74.3`), MP-01 raw versus
whole-number rendering, and calculation/qualification independence. They do not
cover exact whole-number midpoints, midpoint-exceedance, classification
boundaries, or double-rounding prevention.

---

# Workstream 4 - Governance Contradiction and Amendment Map

**Status: analysis only. No governed language was amended.**

The amendment categories below describe the smallest bounded changes that would
be necessary only if the proposed classification/rounding architecture receives
independent ratification.

| Artifact and section | Current governed language/function | Conflict if ratified | Amendment category | Need | Downstream impact |
|---|---|---|---|---|---|
| Target Working Record v1.1.14, Gate 1A.1 / Section 10.7.1 | Removes automatic portfolio classification bands; requires score-invariant Result language and no verdict | Direct conflict with a named Standard Composite classification | Explicit bounded supersession defining classification as Standard Composite measurement, not verdict/diagnosis/benchmark | Mandatory | Web Result, PDF Result, methodology copy, tests |
| Target Working Record v1.1.14, Gate 2.3 / Section 11.6 first viewport | Says Result-level classification bands remain retired | Direct web conflict | Bounded exception/supersession for the ratified Standard classification only | Mandatory | Result hero and navigation |
| Target Working Record v1.1.14, Gate 2.3 color governance | Prohibits discrete score buckets because they recreate retired bands | A five-position scale could be read as discrete bucket encoding | Clarify permitted classification communication and retained non-color accessibility requirements; visual treatment remains future design | Mandatory if a visual scale is required; otherwise advisable | CSS/component/accessibility tests |
| Target Working Record v1.1.14, Gate 2.3 Result explanation | Requires score-invariant explanation and prohibits classification interpretation in prose | Classification label is score-dependent | Preserve invariant methodological explanation while authorizing only the separately governed label/range | Mandatory | Result copy and tests |
| Target Working Record v1.1.14, Gate 2.4 fixture language | Fixture-purpose descriptions are not empirical portfolio classifications | Could be confused with new respondent-facing bands | Preserve distinction between fixture purpose and classification | Advisable | Sample fixtures and disclosure |
| Target Working Record v1.1.14, Gate 2.5 boundary | Prohibits unsupported maturity classification | Proposed labels must not be treated as maturity attainment | Add explicit non-maturity boundary rather than remove prohibition | Mandatory | Entry/help/methodology copy |
| Target Working Record v1.1.14, Gate 3.1 / Sections 16.1.2 and 16.1.6 | Four substantive outputs; report may not become maturity classification or score-derived verdict | Classification could be mistaken for a fifth register or verdict | State that ratified classification belongs within Composite measurement and does not add a substantive/interpretive register; retain verdict/maturity prohibitions | Mandatory | Detailed Report mandate |
| Target Working Record v1.1.14, Gate 3.2A / Sections 16.2.1-16.2.2 | Composite is measurement, not verdict; no maturity/status bands | Named classification needs allocation and semantic parity | Add Standard-classification parity to Composite allocation; retain no Dimension classification | Mandatory | Web/PDF shared contract |
| Target Working Record v1.1.14, Gate 3.2B.9 / Section 16.3.9 | Four interpretive provenance authorities; Agenda is not a fifth register | Classification could be treated as another interpretation register | Clarify classification is derived Composite measurement, not an interpretive authority or fifth register | Mandatory for clean governance; no change to Findings/Pattern/Perspective/Questions | Content architecture |
| Target Working Record v1.1.14, Gate 3.2D / Sections 16.5.2 and 16.5.7 | Forbids deeper maturity classification and new scoring interpretations | Direct unless bounded to the ratified measurement construct | Add a narrow Standard-classification exception and preserve all certainty/parity limits | Mandatory | Gate 3.3 handoff |
| Target Working Record v1.1.14, Gate 3.3A / Section 17 | PFI Result is first substantive section; measurement-only architecture inherited | Classification is absent from section contract | Add classification within PFI Result only; do not alter eight-section sequence | Mandatory | Report wireframe |
| Target Working Record v1.1.14, Gate 3.3B / Section 18 | PFI Result remains measurement-only; methodology explains governed states | Classification needs a section-content slot and methodology boundary | Add label/range/scale and explanatory contract as measurement; retain no verdict and no fifth register | Mandatory | Detailed Report content template |
| Target Working Record v1.1.14, Gate 3.3D handoff / Sections 18-19 | Wireframe may not reopen construct classes or evidentiary policy | Adding classification without upstream amendments would silently reopen closed policy | Resume only after bounded upstream amendments; then test recurrence, adjacency, cumulative prominence, and non-ranking | Mandatory sequencing control | Wireframe review |
| Gate 3.3D Executive Wireframes v0.1/v0.2, page 2 | Shows number only and says it is not a maturity classification | No ratified label or scale is rendered | Future wireframe revision after governance; retain “not maturity classification” boundary if still accurate | Mandatory presentation update after approval | PDF page 2 |
| Gate 4A v0.2, slides 2, 7, 12 | Removes classification bands; says “No classification band”; replaces classification scale with neutral orientation | Direct visual-direction conflict | Explicit bounded visual-direction amendment after governance, without reviving legacy verdict logic | Mandatory | Web/PDF design direction |
| Gate 4C v0.2, slides 2, 4, 15, 18 | Composite orientation without verdict; explicitly not maturity band/grade/diagnosis | Does not display classification but most boundary language can survive | Add ratified classification while retaining no-maturity/no-verdict language; update responsive proof | Mandatory display update; boundary amendment advisable | Current Results design |
| Gate 4E v0.1.1 | Implements the no-verdict, six-layer Results handoff | Classification absent and inherited prohibitions apply | Bounded production-handoff amendment after upstream governance | Mandatory before implementation | Acceptance criteria |
| Current `ResultsExperience.tsx` | Number-only Result hero; no classifier or scale | Cannot render proposed web classification | Future Standard-only derived display and accessible scale/label | Ready pending approval | Component and CSS |
| Current result tests | Assert no maturity/verdict output and whole-number display; no classification fixtures | Proposed label would require precise positive and negative assertions | Preserve prohibited-output checks while adding Standard-only classification and boundaries | Ready pending approval | Test suite |
| v6.10 web prototype | Says Composite is not a maturity classification or external benchmark | Not a conflict if new classification remains explicitly non-maturity and non-benchmark; classification is absent | Update display only if this prototype remains an active implementation input | Advisable/authority-dependent | Prototype |
| Preserved legacy diagnostic | Uses Structural Failure, Fragile Franchise, Operationally Stable, Strategically Aligned and score-keyed diagnosis/prescription | Legacy logic is incompatible with both current and proposed bounded architecture | Do not reuse. It remains forensic/legacy evidence only | Mandatory exclusion | No current source change |

## Mandatory conceptual safeguards if later ratified

- Classification applies to the **Standard Composite only** unless separately
  authorized.
- It does not classify Dimension Results or Adjusted Composite.
- It remains a derived measurement/presentation construct, not a fifth
  substantive or interpretive register.
- It does not change question, Dimension, Composite, Signal, Strength, Pattern,
  Agenda, N/A, evidence-floor, or weight logic.
- It is not maturity attainment, benchmark standing, diagnosis, severity,
  certification, recommendation, or uniform portfolio condition.
- The Portfolio Profile remains necessary because one Composite/classification
  can contain materially divergent Dimension Results.
- Web and Detailed Report must share numeric, classification, provenance, and
  epistemic meaning even if their density and navigation differ.

---

# Consolidated disposition

## A. Completed and safe to govern

- Verified the authoritative five-dimension plus 65% Adjusted control.
- Verified active implementation, UI copy, and tests already conform.
- Distinguished the legitimate 60% no-composite test fact and unrelated legacy
  60% question content from an eligibility-rule defect.
- Reproduced the earlier Bradley-Terry/Jeffreys weight table exactly.
- Mapped current precision, double-rounding risk, qualification independence,
  web dependencies, absent PDF generator, and future boundary fixtures.
- Produced the bounded governed-artifact amendment map.

## B. Findings requiring methodology/governance resolution

1. The transition from the reproduced earlier weight table to the current
   authoritative table is undocumented in the available source.
2. The Pending Issues claim of downstream 60% defects lacks an identified
   artifact occurrence in the available corpus.
3. Classification thresholds, labels, Standard-only scope, web/PDF scope, and
   midpoint-exceedance rounding remain proposed and unratified.
4. The current target architecture contains explicit anti-classification locks;
   implementation before bounded amendments would create silent contradiction.

## C. Implementation-ready pending changes

If and only if independent ratification is received:

1. execute the mandatory bounded amendments identified above;
2. implement one raw-score-to-published-integer function with exact midpoint
   tests and no double rounding;
3. implement one Standard-only classification resolver consuming the published
   integer;
4. reuse those contracts in web and future PDF generation;
5. retain raw golden controls and add separately named presentation controls;
6. add the full boundary, state-isolation, semantic, accessibility, responsive,
   and commercial-invariance regression suite.

## D. Regression and source-control findings

- Active source is currently consistent at 65%.
- Classification logic is absent from current production PFI source.
- Current web whole-number rounding is presentation-only but double-rounds a
  one-decimal domain value.
- Raw scoring drives all existing qualifications; no current coupling from
  displayed integers to Signals, Strength, Pattern, Agenda, eligibility, N/A,
  or weights was found.
- No current production Detailed PFI Report generator exists, so web/PDF parity
  must be established as shared logic when that pipeline is built.
- The legacy diagnostic contains retired classification/diagnosis logic and
  must remain outside the current implementation source of truth.

| Item | Disposition |
|---|---|
| Adjusted 65% authoritative rule and active implementation | **DONE** |
| Confirmed downstream 60% corrections | **DONE - no defect located; no change warranted** |
| Earlier Bradley-Terry table reproduction | **DONE** |
| Current-weight operational control | **DONE / authoritative values confirmed** |
| Exact transition to current weight table | **GOVERNANCE DECISION REQUIRED** |
| Executive and technical weight explanations | **READY PENDING GOVERNANCE COMPLETION** |
| Classification and midpoint implementation map | **READY PENDING APPROVAL** |
| Governed bounded-amendment map | **READY PENDING APPROVAL** |
| Classification, rounding, web/PDF, or visual implementation | **OUT OF SCOPE / NOT STARTED** |
