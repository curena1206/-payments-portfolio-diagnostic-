# PFI Respondent-Language Humanization — H2A Presentation Architecture

**Status:** APPROVED PRESENTATION ARCHITECTURE — LANGUAGE BINDING/IMPLEMENTATION DEFERRED  
**Version:** v0.2.0  
**Scope:** Results, dimension detail, finding cards, Examination Agenda, What Stands Out and current future-report inputs  
**Governing principle:** PFI should think like a rigorous diagnostic, but speak like an experienced Transaction Banking executive.

## 1. Executive conclusion

PFI should use two presentation layers, but not treat them as two dumping grounds.

**Layer 1 — Executive Experience** should communicate the result, finding, meaning and examination direction in business language. A respondent should be able to understand this layer without knowing what a QES, Signal, ES-4 configuration, QER, Topic ID, MD or inference ceiling is.

**Layer 2 — Traceability** should explain the respondent-understandable evidence behind a result: the relevant assessment questions, selected response statements, constructs in business terms, and any limitation genuinely needed to interpret the finding. It should be optional and visually subordinate.

A third category remains outside both layers: **internal analytical metadata**. Stable IDs, route mechanics, source families, predicates, output IDs, hashes and registry versions are essential to PFI governance and reproducibility, but do not help respondents understand their result. They should remain in result objects, logs, tests and governance artifacts—not be moved wholesale into a respondent accordion.

This architecture preserves analytical traceability without forcing the respondent to read an analytical workpaper.

## Approval record

Carlos approved this presentation architecture on October 7, 2026, subject to the exact static-language decisions recorded in Section 11. Layer 1 remains the Executive Experience; Layer 2 remains optional respondent-useful traceability; internal analytical and governance metadata remains outside the respondent experience. Language binding and implementation are deferred.

The What Stands Out count/CTA candidate remains explicitly **PROVISIONAL** and is excluded from this approval because its final wording depends on the later governed selection/presentation decision.

## 2. Governing presentation principles

1. **Business meaning first.** The default surface answers: What did PFI find? What does it mean? What is worth examining?
2. **Trace evidence, not machinery.** Traceability presents evidence a respondent can recognize, not implementation tokens.
3. **Stable internals remain stable and internal.** Presentation classification never authorizes deletion from the canonical result or governance chain.
4. **One source of interpretive language.** QER cards use the approved QERO binding; Direct and ES-4 cards will use a future approved binding from the v0.3.0 baseline. MD language is not substituted when an approved executive output exists.
5. **A limitation appears where it changes interpretation.** Generic ceilings should not be repeated on every card. Specific, material limitations remain close to the relevant finding.
6. **No visual hierarchy implies analytical rank.** Card prominence, order and preview treatment must not suggest severity, importance or priority.
7. **Respondent states remain visible in respondent terms.** A person should be able to verify what they answered, including not-applicable or deliberate-choice paths, without learning internal state names.
8. **Progressive disclosure has a purpose.** Expandable content must answer a real respondent question; it is not a place to relocate every H3 field.

## 3. P/T/I/REMOVE classification

`P` means default executive-facing information. `T` means optional respondent-useful traceability. `I` means retained internally only. `REMOVE` means remove the current presentation object because its purpose is redundant or better communicated elsewhere; underlying data remains intact.

| # | Current information type | Current location | Class | Architectural disposition |
|---:|---|---|:---:|---|
| 1 | Result page title | Results overview | P | Retain as executive orientation. |
| 2 | “Completed assessment result” eyebrow | Results overview | REMOVE | Completion is already evident from the result; adds no interpretive value. |
| 3 | Composite score | Results overview/report | P | Primary orientation. |
| 4 | `/100` scale | Results overview/report | P | Retain beside the Composite. |
| 5 | Classification | Results overview/report | P | Primary governed output. |
| 6 | Composite/Profile orientation sentence | Results overview/report | P | Retain pending static-language review. |
| 7 | Eight dimension names | Results overview/dimension/report | P | Primary portfolio shape. |
| 8 | Eight dimension scores and bars | Results overview/dimension/report | P | Primary governed output. |
| 9 | “What stands out” heading | Results overview | P | Retain. |
| 10 | Preview limitation/orientation statement | Results overview | P | Add as static framing; must not imply ranking. |
| 11 | Finding Topic name | Finding card | T | Useful context when natural; subordinate to the finding, not an internal taxonomy badge. |
| 12 | Executive finding title | Finding card/Agenda | P | First and strongest card element. |
| 13 | Executive explanation | Finding card/Agenda | P | Primary business meaning. |
| 14 | Examination direction/question | Agenda card | P | Primary on full Agenda; normally omitted from compact preview. |
| 15 | Findings count | Results overview | P | Communicates preview versus complete set. |
| 16 | View-full-Agenda CTA | Results overview | P | Primary transition. |
| 17 | Detailed Report transition and CTA | Results overview | P | Retain; report work remains deferred. |
| 18 | No-findings empty state | Results/Agenda | P | Keep in plain language; current method-facing version requires replacement. |
| 19 | Result navigation | Detail pages | P | Overview, Agenda and future report navigation. |
| 20 | Dimension name | Dimension detail | P | Page identity. |
| 21 | Dimension score | Dimension detail | P | Primary orientation. |
| 22 | Plain-language dimension orientation | Dimension detail | P | Static explanation of what follows; no new dimension interpretation. |
| 23 | Assessment question text relevant to dimension | Dimension detail trace | T | Respondent-recognizable evidence. |
| 24 | Selected response/anchor text | Dimension detail trace | P | Core evidence explaining the dimension; can be grouped for readability. |
| 25 | Construct name | Dimension detail trace | T | Useful as an evidence heading if humanized; not the construct ID. |
| 26 | Construct ID | Dimension detail | I | Retain in canonical data, not respondent UI. |
| 27 | Response level number | Dimension detail/report | I | The selected statement is useful; raw L0–L5 is analytical machinery. |
| 28 | “Governed response evidence” label | Dimension detail | REMOVE | Replace with a respondent-facing section label; do not display “governed.” |
| 29 | “What the assessment recorded” heading | Dimension detail | P | Concept is useful; candidate simplification below. |
| 30 | “Inference boundary” label | Dimension detail | REMOVE | Raw per-response methodology label should not lead the experience. |
| 31 | Full construct inference-boundary text | Dimension detail | I | Preserve in canonical result; too technical for respondent traceability as written. |
| 32 | Finding-specific plain-language limitation | Finding/dimension trace | T | Only when necessary to prevent a material misreading. Requires governed wording. |
| 33 | `Signal` badge | Dimension detail | REMOVE | The word alone conveys no business meaning; retain Signal state internally. |
| 34 | Signal source (`ES-1S`, `ES-1U`) | Result/report | I | Governance/debug metadata. |
| 35 | Signal level | Result/report | I | Governance/debug metadata. |
| 36 | Structural-not-applicable response status | Dimension detail trace | P | Respondent must see that the construct did not apply, but not necessarily the term “Structural N/A.” |
| 37 | Intentional-choice response status | Dimension detail trace | T | Useful when it changes interpretation; present in plain language, not as an internal state badge. |
| 38 | Capability-path status | Dimension detail trace | I | Usually redundant with the selected answer; retain internally. |
| 39 | Related findings for a dimension | Dimension detail | P | Show approved executive finding language. |
| 40 | Agenda page title | Examination Agenda | P | Executive examination framing. |
| 41 | Current “atomic unresolved determinations…” introduction | Examination Agenda | REMOVE | Replace with plain static framing. |
| 42 | Non-priority/non-severity ordering disclosure | Examination Agenda | P | Communicate once at section/page level in plain language. |
| 43 | Topic grouping/name | Examination Agenda | P | Useful organizational context; no Topic ID. |
| 44 | Topic ID (`ET43-*`) | Agenda card/report | I | Governance key only. |
| 45 | MD ID (`MD43-*`) | Agenda card/report | I | Governance key only. |
| 46 | MD label | Agenda card | I | Internal routing label once approved executive finding language is present. |
| 47 | Unresolved-determination text | Agenda detail/report | I | Authoring/routing authority, not respondent prose. |
| 48 | “Boundary and provenance” control label | Agenda card | REMOVE | Replace with a respondent-purpose traceability label. |
| 49 | Boundary ceiling verbatim | Agenda detail/report | I | Retain for validation; expose only a separately governed plain-language limitation when needed. |
| 50 | Routed-from source family/route IDs | Agenda detail/report | I | Internal reproducibility metadata. |
| 51 | Approved QERO output IDs | Agenda detail | I | Registry binding key; no respondent value. |
| 52 | Direct/ES-4 route IDs | Agenda detail | I | Internal analytical routing. |
| 53 | Constituent construct names and selected evidence | Finding traceability | T | Useful explanation of what supported a finding. |
| 54 | Exact ES-4 predicate | Agenda/report | I | Internal qualification rule. |
| 55 | QER relationship state and proposition IDs | Agenda/report | I | Internal qualification/binding metadata. |
| 56 | QER relationship in business-readable terms | Finding traceability | T | Useful if it adds understanding beyond the executive explanation. |
| 57 | Evidence date/completion date | Result/report traceability | T | Useful record context. |
| 58 | Assessment reference | Report traceability | T | Useful for matching a downloaded output to an assessment. |
| 59 | Questionnaire version | Result/report | I | Internal reproducibility metadata. |
| 60 | Engine version/hash | Result/report | I | Internal integrity metadata. |
| 61 | Registry version/hash | Result/report | I | Internal integrity metadata. |
| 62 | Executive-output authority/hash | Result/report | I | Internal binding validation. |
| 63 | Raw provenance array | Result/report | I | Preserve in canonical object, logs and tests. |
| 64 | Report interpretation boundary | Future report | P | One concise report-level statement; report implementation deferred. |
| 65 | Assessment-to-examination decision ladder | Future report | P | Potentially useful executive orientation; content review deferred. |
| 66 | Complete raw Signal register | Current report | I | Governance appendix/debug output, not respondent report content as presently expressed. |
| 67 | “Applicable governed responses produce this Dimension Result” | Current report | REMOVE | Method explanation does not add respondent insight in this form. |
| 68 | Engine/registry footer | Current report | I | Internal integrity record, not respondent footer. |

**Classification totals:** P **29**, T **9**, I **23**, REMOVE **7**. These are information types, not language-object counts.

## 4. Results overview architecture

The approved overview hierarchy remains sound:

1. **Result orientation:** page title and one short purpose sentence.
2. **Overall Result:** Composite, `/100`, Classification and the existing Composite/Profile relationship.
3. **Eight-Dimension Profile:** dimension names, scores and bars.
4. **What Stands Out:** limited preview cards using approved executive language.
5. **Complete examination transition:** count and link to the full Agenda.
6. **Detailed Report transition:** preserved but not redesigned in H2A.

No methodology or traceability panel belongs on the overview by default. The overview’s purpose is orientation. A single general boundary can sit after findings or at the transition to deeper examination; raw ceilings and routes do not belong here.

## 5. Dimension-detail architecture

### Default executive layer

1. Dimension name and score.
2. A plain statement that the page shows the responses and findings shaping this dimension.
3. **What your responses show:** the relevant assessment question and selected statement, grouped for readability.
4. **Related questions:** approved executive findings connected to the dimension.
5. Any finding-specific limitation that is necessary to prevent a material misreading.

### Optional traceability

- Construct name in business language.
- The exact assessment question and selected response statement.
- A plain statement that the response is not applicable by structure, where selected.
- A plain statement that the respondent recorded an evidence-backed deliberate choice, where that path matters.
- Other contributing questions/constructs for cross-construct findings.

### Not respondent-facing

Construct IDs, raw levels, ES-1 Signal type, QES terminology, full inference-boundary strings, capability-path tokens, predicates, route IDs and hashes remain internal. The current `Signal` badge should not merely be moved into traceability; without explanation it tells the respondent nothing.

## 6. Finding-card architecture

### Recommended default card

1. **Executive title** — the concise statement of what PFI sees.
2. **Executive explanation** — what the evidence means in the business, within the governed ceiling.
3. **Examination direction** — shown on the full Agenda; normally omitted from the three-card What Stands Out preview to keep that preview orienting rather than procedural.
4. **Optional Topic context** — a small business-readable grouping label, not an ID.

Literal labels such as “Finding” and “Explanation” are unnecessary if typography makes the hierarchy clear. On the full Agenda, a small label such as “Question to examine” may help distinguish the prompt from the explanation. Do not prepend `Examine:` to a sentence already written as an examination question.

### Optional traceability beneath the card

Use one subordinate control whose purpose is clear. It may contain:

- the assessment questions and selected statements that contributed;
- contributing construct names in business language;
- a business-readable relationship description when it materially helps explain a QER;
- a specific limitation needed to prevent misinterpretation;
- completion date/reference where relevant.

It should not contain Topic IDs, MD IDs, source-family codes, route IDs, QERO IDs, raw predicates, internal determinations, verbatim boundary ceilings or registry hashes.

## 7. Examination Agenda architecture

### Immediate page message

The Agenda is the complete set of questions the assessment makes appropriate to examine more deeply. It is not a list of diagnoses, recommended actions, priorities or severity-ranked issues. Its order groups related questions and does not rank them.

### Page structure

1. Page title and two-sentence introduction.
2. Optional findings count.
3. Cards grouped or labeled by business-readable Topic name while retaining the current canonical order.
4. Each card: title, explanation and examination direction.
5. Optional respondent-useful traceability.
6. One page-level analytical boundary.

### Hidden by default versus never respondent-facing

Selected response evidence may be hidden by default in traceability. Raw IDs, internal determinations, route provenance, predicates, output IDs and version hashes should never appear in the respondent experience. They remain available to PFI governance and validation outside the respondent UI.

## 8. What Stands Out presentation architecture

H2A does not determine which three findings appear.

Each preview card should show only:

- optional Topic context;
- approved executive title;
- approved executive explanation.

Do not show examination prompts, traceability, IDs or boundary text in the compact preview. The section should explicitly say it is a limited orientation into a broader governed result. Count language should describe “showing three of N” or equivalent—not “top,” “priority,” “most important,” “strongest” or “highest-severity.” The full Agenda remains the complete finding surface.

## 9. Boundary-language architecture

| Boundary type | Presentation location | Rule |
|---|---|---|
| General PFI boundary: no diagnosis, recommendation, priority or required action | Results/Agenda section or page level | State once, clearly. Do not repeat on every card. |
| Ordering boundary: structural order is not priority/severity | Agenda page level and preview framing if needed | State once in plain language. |
| Finding-specific categorical limitation, such as balance-sheet resource use is not operating cost | Item level | Keep close to the finding because moving it could permit a material misreading. |
| Causation limitation specific to a relationship | Item level or its traceability disclosure | Retain when the executive wording alone may imply causation. |
| Generic construct inference ceiling | Internal only by default | Keep in result/governance data; do not display verbatim. |
| Detailed evidence qualification useful to validate the finding | Traceability | Express only in approved respondent-readable language. |
| Technical boundary about source family, exact set, count/density substitution or Intentional Choice neutrality | Internal only | Governance rule, not respondent guidance. |

H2B must record which protection mechanism applies to every edited finding: bounded wording alone, item-level limitation, section-level boundary or traceability disclosure. A generic disclaimer cannot cure an overclaim in the finding itself.

## 10. Traceability architecture

Traceability should answer four respondent questions:

1. **What did I say that contributed to this?** Show exact assessment questions and selected response statements.
2. **Which parts of the business are connected to this finding?** Show construct names or relationship description in business terms.
3. **What does PFI not claim here?** Show a specific limitation only when it materially affects interpretation.
4. **Which assessment does this belong to?** Show completion date/reference where useful.

PFI governance needs a separate non-respondent audit record containing stable IDs, raw provenance, predicates, relationship states, hashes and authority versions. That record may exist in canonical JSON, validation logs or an administrative export. It is not Layer 2 merely because it is traceability in an engineering sense.

## 11. Static UI-language candidates

The proposed wording below is approved except for the What Stands Out count/CTA row, which remains explicitly PROVISIONAL. Approval does not modify or bind application language.

| Surface | Current | Proposed candidate | Rationale |
|---|---|---|---|
| Agenda page title | “Questions for deeper examination” | “Questions worth examining” | Shorter executive framing without implying priority. |
| Agenda introduction | “Atomic unresolved determinations generated from the governed evidence routes. Their order is structural, not a priority ranking.” | “This agenda brings together every finding generated by the assessment. The order groups related questions; it does not indicate priority or severity.” | Communicates completeness and ordering boundary without methodology. |
| Traceability control | “Boundary and provenance” | “How PFI reached this finding” | States a respondent purpose rather than internal contents. |
| Agenda empty state | “No examination-agenda items were generated from this response set.” | “This assessment did not generate any questions for deeper examination.” | Plain, respondent-centered wording. |
| Results no-findings title | “No examination findings were generated.” | “No questions for deeper examination were generated.” | Avoids technical “finding” when nothing qualified. |
| Results no-findings explanation | “This completed assessment did not qualify any governed Examination Agenda finding.” | “Your completed assessment did not generate an Examination Agenda.” | Removes qualification machinery. |
| Dimension eyebrow | “Dimension drill-down” | “Dimension view” | Removes analytical/product jargon. |
| Dimension introduction | “Response evidence and examination routes for this dimension.” | “See the responses and findings that shape this dimension.” | Replaces routes with respondent-recognizable content. |
| Dimension section label | “Governed response evidence” | “Your responses” | Uses the respondent’s own language for the answers provided and removes unnecessary methodology terminology. |
| Dimension heading | “What the assessment recorded.” | “What your responses show” | Direct and respondent-centered. |
| Related-findings label | “Connected examination” | “Related questions” | Names the content without implying a tested connection. |
| Related-findings empty state | “No examination-agenda item is routed from this dimension’s current evidence.” | “This dimension did not generate a related examination question.” | Removes route mechanics. |
| What Stands Out framing | No current framing sentence | “A preview of findings from across your assessment. See the full Examination Agenda for the complete set.” | Makes preview incompleteness explicit without rank. |
| Preview count/CTA | “PFI identified {n} findings · View all findings →” | **PROVISIONAL:** “Showing 3 of {n} assessment findings · View the full Examination Agenda →” | Not approved or frozen; final wording depends on the later governed What Stands Out selection/presentation decision. |
| Agenda prompt label | “Examine:” | “Question to examine” | Use only if the prompt needs a label; do not mechanically prepend it to question-form prose. |
| Section-level boundary | Repeated across objects | “PFI identifies areas worth examining more closely. It does not determine cause, priority or what action should be taken.” | Approved consolidation of generic protection; finding-specific ceilings still govern. |

## 12. Direct, QER and ES-4 structural examples

The texts below are copied unchanged from their existing authorities. They demonstrate hierarchy only.

### Direct example — ETR-D23

**Current respondent structure when no executive binding exists**

- Topic name above the card.
- Internal MD label as title.
- Unresolved-determination text as explanation.
- Agenda-only IDs, internal determination, boundary ceiling and route provenance in an expandable block.

**Proposed executive card**

- Topic context, subordinate: `Processing Performance & Payment-Data Value`
- Title: `Payment-data usability is not reliably established across material flows.`
- Explanation: `Management lacks a consistent view of what payment and message data is retained, transformed, usable and deliberately applied. Available use may be incidental or confined to isolated systems and use cases; availability alone does not establish value realization.`
- Question to examine: `Follow material payment data through retention, transformation, accessibility and practical use, distinguishing available data from evidence of deliberate management or client application.`

**Optional traceability**

- PE3 assessment question and selected response statement.
- Construct name in business language.
- Any specifically governed limitation needed beyond the already bounded explanation.
- No `ETR-D23`, `ET43-14`, `MD43-033`, source-family code or raw inference ceiling.

### QER example — QERO-02-D02

**Current respondent structure**

- Topic name.
- Approved QERO title and executive explanation.
- On Agenda, approved examination question preceded by `Examine:`.
- IDs, internal MD determination, boundary ceiling, CRR route and approved output IDs in details.

**Proposed executive card**

- Topic context, subordinate: `Adoption, Friction, Access & Migration Enablement`
- Title: `Adoption evidence is established without comparable migration enablement.`
- Explanation: `Management can see material adoption or utilization conditions, but the assessment does not show an equivalent capability for acting on that evidence through migration and enablement.`
- Question to examine: `Examine where observed adoption conditions fail to translate into specific enablement actions or ownership.`

**Optional traceability**

- The relevant CP4 and CG6 questions and selected response statements.
- A business-readable statement that the finding compares adoption evidence with migration/enablement evidence.
- Any QER-specific causation limitation needed for interpretation.
- No `CRR43-02`, `QERO-02-D02`, proposition ID, relationship-state token or registry hash.

### ES-4 example — E4-05

**Current respondent structure when no executive binding exists**

- Topic name.
- Internal MD label and unresolved determination.
- Agenda details expose IDs, exact route provenance and boundary ceiling.

**Proposed executive card**

- Topic context, subordinate: `Pricing Architecture & Revenue Realization`
- Title: `Pricing logic is defined and realization monitored for important areas, but whether the two reconcile is unresolved.`
- Explanation: `Defined pricing logic exists for important products or segments, and realization is monitored for important fees, products or selected spread components. Application is inconsistent, and discounts, waivers, overrides, billing or FX realization are not consistently connected across the portfolio. The assessment does not establish whether intended pricing reconciles to realized revenue or why any differences arise.`
- Question to examine: `Compare intended fee and spread logic with realization evidence for the same representative products or segments, and establish what differences arise and whether they can be explained.`

**Optional traceability**

- RM2 and RM5 assessment questions and their selected L2 response statements.
- The two construct names in business language.
- The specific limitation that the finding does not establish leakage, poor realization or a need to reprice, if that protection is not already sufficiently carried by the card and section boundary.
- No `E4-05`, exact predicate, `ET43-08`, `MD43-020` or source-family metadata.

## 13. Implications for H2B

H2B should operate on approved executive-language fields, not on internal MD or Topic text. Before rewriting a family, it should freeze this presentation architecture and define the protection location for every ceiling.

Recommended order within H2B:

1. Approve static framing and card hierarchy.
2. Humanize Direct titles/explanations/prompts against L0/L1 anchors.
3. Humanize ES-4 independently against every constituent L2 anchor and predicate.
4. Review QER only through a separately authorized QERO-preserving process; first test whether presentation changes remove enough repetition without modifying approved text.
5. Validate representative full pages for cumulative voice, not merely sentences in a registry.

H2B must not use a page-level disclaimer to authorize stronger item language. Each finding must remain intrinsically within its governed meaning.

## 14. Implications for the future Detailed Report

The future report should inherit the same hierarchy:

1. Executive result and profile.
2. Executive findings and examination directions.
3. Supporting respondent-understandable evidence.
4. Optional traceability where useful.
5. Internal governance record outside the respondent narrative.

The current raw Signal register, MD IDs, unresolved determinations, route provenance, exact predicates and engine/registry footers should not automatically carry into the respondent report merely because they exist in the canonical result. Auditability can be preserved through a separate internal record or controlled appendix. H2A does not choose the report format, recover historical reports, rewrite report language or modify PDF code.

## 15. Source provenance and hashes

| Source | Role | SHA-256 |
|---|---|---|
| `docs/review/PFI_Respondent_Language_Humanization_H1_Inventory_and_Diagnostic_v0.1.0.md` | H1 governing diagnostic input | `809fb55fc1d67cf502be18506413419ca3a899c91dd6da11ec0cb91e49a1a85f` |
| `docs/review/PFI_Respondent_Language_Humanization_H1_Inventory_v0.1.0.json` | Exact-text diagnostic companion | `87d73aeae1f46edee92931921361f090261666aeb08d0d932b7b379664b388dc` |
| `server/data/questions_43.json` | Approved assessment v0.7.4 | `27d2ef39df2ee0feed96f3ba3fbbc5d5e03517b37ecb621521c9b86413e4039b` |
| `docs/review/PFI_Phase_4_Direct_ES4_Executive_Language_Corpus_v0.3.0.md` | Direct + ES-4 semantic-language baseline | `00deb803ea355738195ef9dfe010779780a4d593849f0f207b104ef51732f100` |
| `server/governance/PFI_Executive_Output_Binding_Registry_v1.0.0.json` | Approved QER executive language | `29b9872b8f8e297ef4680a48f04e301982c0e33ef1c7862e8fe44d769627c830` |
| `server/closed_engine/pfi_registry_v1.1.1.json` | Canonical analytical registry | `3df9f1bb3e59b5863a295939cb4356eafa829c9b32bd95bc8900274a2b4caa56` |
| `src/pages/ResultsPages.tsx` | Current Results, dimension, Agenda and report-page presentation | `4fc4ff9ab6ff698f9e861339723d934359e6014b4740d1180974ee41f7adbad2` |
| `src/components.tsx` | Current navigation/shared result presentation | `0b7683deead4c02c6b76a90b106c52b5932823f8ce5c4bdad56fd90b84812b88` |
| `src/types.ts` | Current result and provenance fields | `1f338fb9bab4efa6d456ec386f19c101c2da8df84a87615ca966e7e15ac8da63` |
| `server/executive_outputs.py` | Current QERO identity binding and authority metadata | `ca680f07a03a120386687207f1865def88ff5e2732a53f07a054e825e35cdeb6` |
| `server/report.py` | Current future-report inputs; implementation not modified | `64fec37eba8b4e0c44264ff75d9944f4af9a4664e0f9e40fdbab2eb50882ffba` |

The H2A artifact’s SHA-256 is reported externally after finalization because embedding it would alter the file hash.
