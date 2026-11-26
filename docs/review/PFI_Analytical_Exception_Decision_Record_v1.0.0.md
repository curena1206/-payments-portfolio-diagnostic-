# PFI — Analytical Exception Decision Record v1.0.0

**Status:** APPROVED PRODUCT DECISIONS — IMPLEMENTATION DEFERRED  
**Decision date:** 2026-11-26  
**Authority:** Product-owner authorization recorded in “PFI — Analytical Decision Closure and Feedback Design v1.0.0”

## 1. Decision scope

This record governs respondent-facing eligibility for four existing QER Disconnect identities. It does not remove or modify their analytical identities, predicates, internal evaluation, evidence provenance, Topic/MD routes or inference ceilings.

The product decisions are approved. The current application has not implemented them. Until a separately approved implementation changes presentation eligibility, the runtime QER binder and Results presentation can still attach and render all qualified QERO identities.

## 2. Approved eligibility decisions

### QERO-03-D03 — withheld

**Decision:** Withhold QERO-03-D03 from respondent-facing examination.

**Analytical justification:** The qualifying CP6 L0/L1 and GM3 L3–L5 combinations cannot reliably distinguish a genuine institutional disconnect from overlapping construct semantics, different decision scopes or internally inconsistent self-report. GM3 L3 already states that recurring portfolio reviews combine relevant client evidence and produce traceable decisions, while CP6 L0/L1 reports absent or largely informal client evidence in material product and portfolio decisions. The predicate cannot identify which forum or decision scope the respondent intended.

**Business justification:** Presenting a definitive finding would make PFI choose an interpretation the questionnaire does not establish. A single recent decision record could clarify the answers, but a separate response-consistency interaction is not approved at this stage.

**Retained internally:** Stable identity, CRR43-03 predicate evaluation, qualified-output record, exact QES evidence, relationship provenance and existing route authority.

**Reconsideration condition:** Governance establishes a non-overlapping scope distinction between CP6 and GM3, or an approved product mechanism reliably distinguishes the decision/forum described by each response.

### QERO-17-D02 — withheld

**Decision:** Withhold QERO-17-D02 from respondent-facing examination.

**Analytical justification:** NS3 L3–L5 establishes that a strategic posture exists but not whether it is observe, prepare, experiment, partner, invest or decline. PE1 L0/L1 can be materially relevant for active postures requiring technical change and irrelevant for a deliberate observe or decline posture.

**Business justification:** Without posture context, presenting infrastructure-readiness feedback can imply that the bank should invest in technical capability it has deliberately chosen not to pursue.

**Retained internally:** QERO identity, QERP-17-A1 predicate evaluation, exact evidence and provenance.

**Reconsideration condition:** An approved, governed source supplies the actual posture and confirms that the posture has a material infrastructure or integration dependency.

### QERO-17-D05 — withheld

**Decision:** Withhold QERO-17-D05 from respondent-facing examination.

**Analytical justification:** NS3 does not establish whether the selected posture requires a revenue-model hypothesis. RM6 L0/L1 matters for investment, partnership or commercially oriented experimentation, but may be irrelevant for observe, decline or a purely technical experiment.

**Business justification:** Without posture and commercial-purpose context, PFI could imply that monetization work is required where management has intentionally made no commercial commitment.

**Retained internally:** QERO identity, QERP-17-A2 predicate evaluation, exact evidence and provenance.

**Reconsideration condition:** Approved posture context establishes an active commercial dependency and the governed interpretation remains within the RM6 ceiling.

### QERO-17-D08 — withheld

**Decision:** Withhold QERO-17-D08 from respondent-facing examination.

**Analytical justification:** NS3 does not establish whether the posture creates a material change or commitment requiring GM4 governance. Experiment, partner and invest postures commonly do; observe and decline commonly do not.

**Business justification:** Without posture context, the finding can turn a deliberate non-participation choice into an apparent governance gap.

**Retained internally:** QERO identity, QERP-17-A3 predicate evaluation, exact evidence and provenance.

**Reconsideration condition:** Approved posture context establishes a material initiative, experiment, partnership or commitment that legitimately requires change governance.

## 3. Intentional Choice boundary

Existing Intentional Choice treatment is preserved. An NS3 L3–L5 response recorded with the `intentional_choice` path makes CRR43-17 neutral under the current evaluator. Intentional Choice does not identify the selected posture and is not a substitute for posture context. No additional posture question is approved.

## 4. Internal evaluation versus respondent-facing eligibility

Internal qualification answers: “Did the governed predicate produce this analytical identity?” Respondent-facing eligibility answers: “May this qualified identity be shown as a useful and defensible finding?”

For these four findings, internal evaluation remains unchanged and eligibility is **withheld**. Implementations must preserve the qualified identity and provenance for auditability while preventing its title, explanation and examination question from entering What Stands Out, dimension findings, the Examination Agenda or other respondent-facing report surfaces.

## 5. Revised intended eligibility inventory

| Family | Internally governed identities | Intended respondent-facing eligible identities |
|---|---:|---:|
| Direct | 43 | 43 |
| QER Disconnect | 52 | 48 |
| ES-4 | 10 | 10 |
| **Total** | **105** | **101** |

The 21 QER Alignment outputs remain excluded. The inventory describes possible eligible identities, not the number expected for an individual respondent.

## 6. Approved boundaries

- Retain the existing 43 questions and eight dimensions.
- Retain current scoring, weights and classification.
- Retain existing QER predicates and stable identities.
- Retain existing Intentional Choice behavior.
- Do not add respondent questions or a response-consistency interaction.
- Do not add ranking, prioritization, suppression by importance or dynamic AI-generated interpretation.
- Do not change routing or convergence through this decision record.

## 7. Governance dependencies

Implementation requires a versioned, hash-pinned respondent-facing eligibility authority keyed by stable output ID, with these four identities marked withheld and all 101 approved identities represented exactly once. The authority must distinguish eligibility from predicate qualification and must not delete internal evaluation records.

The following authoritative materials will eventually require controlled updates or supplements:

- PFI Executive Output Binding Registry governance metadata, or a separate eligibility registry that references it without rewriting approved language.
- Product decision and integrity documentation recording 101 eligible identities.
- Result payload contract describing internally qualified versus respondent-visible outputs.
- H2A presentation requirements for What Stands Out, dimension views and Examination Agenda.
- Detailed-report/PDF presentation contract when that surface is redesigned.

## 8. Implementation surfaces — not changed by this decision

The current implementation surfaces likely affected by a future authorized change are:

- `server/qer.py` — must remain the internal qualifier; no predicate change is approved.
- `server/executive_outputs.py` — current QER language binding attaches all qualified identities and would need eligibility-aware presentation binding while preserving internal output records.
- `server/app.py` and canonical result schema/types — may need separate internal qualification and respondent-eligible fields.
- `src/pages/ResultsPages.tsx` and `src/resultHelpers.ts` — must consume only eligible respondent-facing bindings without reimplementing analytical logic in the frontend.
- Application, integrity, product-contract and browser tests — must verify 52 internal Disconnect identities remain governed while exactly 48 are presentation-eligible.

No implementation surface was modified during this documentation task.

## 9. Preserved analytical authority

The approved decisions are supported by `docs/review/PFI_Targeted_Analytical_Exception_Resolution_v1.0.0.md`, preserved byte-for-byte from the reviewed Downloads artifact. That report remains analytical review evidence; this record is the product decision authority for eligibility.

