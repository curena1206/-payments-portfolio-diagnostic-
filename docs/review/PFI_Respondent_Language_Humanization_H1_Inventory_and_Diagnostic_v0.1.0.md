# PFI Respondent-Language Humanization — H1 Inventory and Diagnostic

**Status:** DIAGNOSTIC ONLY — NO LANGUAGE AUTHORITY, REWRITE OR IMPLEMENTATION  
**Version:** v0.1.0  
**Governing principle:** PFI should think like a rigorous diagnostic, but speak like an experienced Transaction Banking executive.

The companion [machine-readable inventory](PFI_Respondent_Language_Humanization_H1_Inventory_v0.1.0.json) preserves the exact text, source, stable diagnostic ID, word count, classification, complexity type and mechanically detected patterns for every object reviewed. It is traceability metadata, not a competing language source.

## 1. Executive diagnosis

The respondent journey is not uniformly over-engineered. The approved v0.7.4 assessment is substantially more human than the downstream analytical presentation: 73.6% of answer choices are H0, and only two of 258 are H2. The Results overview and Illustrative Results shell also work well. The experience becomes materially less human after the respondent moves from those surfaces into findings, dimension evidence, the Examination Agenda and the current PDF inputs.

The central problem is a voice discontinuity. The assessment asks recognizable management questions in practitioner language; the Results overview remains concise; then the product exposes phrases such as “atomic unresolved determinations,” internal IDs, route provenance, boundary ceilings and recurring epistemic disclaimers. The Agenda can therefore feel like an analytical workpaper rather than management insight.

Across 1,131 language objects, 824 (72.9%) are H0 or H1. The burden is concentrated rather than universal: 162 H2 objects need material humanization, and 145 H3 objects expose internal methodology or are unsuitable as primary respondent-facing language. Of the H3 objects, 124 are the 62 unresolved-determination texts and 62 boundary ceilings currently available inside Agenda details.

The corpus also has a cumulative problem. Individual sentences are usually defensible, but repeated “evidence,” “material,” “whether,” negative constructions and boundary disclaimers make the overall experience more formal and diagnostic-facing than any one sentence suggests.

## 2. Complete surface inventory

| Surface | Objects | Included language | Governing/current source |
|---|---:|---|---|
| Assessment | 331 | 43 questions, 258 answers, 30 instruction/progress/navigation/save/completion/disclosure objects | Approved `server/data/questions_43.json` v0.7.4; current Assessment UI |
| Entry experience | 32 | Home framing, value proposition, process, CTA and disclosure language | Current Home UI |
| Results shell | 62 | Live Results, Illustrative Results, dimension-detail framing and eight dimension names | Current Results UI and canonical registry |
| Analytical findings | 426 | 43 Direct and 10 ES-4 titles/explanations/prompts; 89 QER titles/explanations/questions | Direct+ES-4 v0.3.0; approved QER registry v1.0.0 |
| Examination Agenda framing | 14 | Page framing, labels, empty state, method/provenance disclosure | Current Agenda UI |
| Agenda dynamic/internal language | 210 | 24 Topic names; 62 MD labels; 62 unresolved determinations; 62 boundary ceilings | Canonical registry v1.1.1 |
| Current future-report inputs | 44 | Current web report framing and current generated-PDF static language | Current canonical application only |
| Shared UI | 12 | Navigation, loading/error states, footer and accessible labels | Current shared components |
| **Total** | **1,131** | | |

No historical PDF or report was searched, recovered or redesigned. Dynamic assessment-dependent numbers and respondent-specific answer selections were not counted as authored language objects.

## 3. H0/H1/H2/H3 quantitative results

### Overall and principal surfaces

| Surface | Total | H0 | H1 | H2 | H3 |
|---|---:|---:|---:|---:|---:|
| Assessment | 331 | 224 (67.7%) | 80 (24.2%) | 22 (6.6%) | 5 (1.5%) |
| Entry experience | 32 | 27 (84.4%) | 2 (6.2%) | 3 (9.4%) | 0 |
| Results shell | 62 | 47 (75.8%) | 10 (16.1%) | 0 | 5 (8.1%) |
| Analytical findings | 426 | 47 (11.0%) | 271 (63.6%) | 108 (25.4%) | 0 |
| Examination Agenda framing | 14 | 7 (50.0%) | 1 (7.1%) | 0 | 6 (42.9%) |
| Agenda dynamic/internal language | 210 | 0 | 60 (28.6%) | 26 (12.4%) | 124 (59.0%) |
| Future-report inputs | 44 | 25 (56.8%) | 11 (25.0%) | 3 (6.8%) | 5 (11.4%) |
| Shared UI | 12 | 11 (91.7%) | 1 (8.3%) | 0 | 0 |
| **Overall** | **1,131** | **388 (34.3%)** | **436 (38.5%)** | **162 (14.3%)** | **145 (12.8%)** |

### Assessment distribution

| Assessment object | Total | H0 | H1 | H2 | H3 |
|---|---:|---:|---:|---:|---:|
| Questions | 43 | 13 (30.2%) | 12 (27.9%) | 18 (41.9%) | 0 |
| Answer choices | 258 | 190 (73.6%) | 66 (25.6%) | 2 (0.8%) | 0 |
| Instructions/UI | 30 | 21 (70.0%) | 2 (6.7%) | 2 (6.7%) | 5 (16.7%) |

### Analytical-finding distribution

| Finding family | Objects | H0 | H1 | H2 | H3 |
|---|---:|---:|---:|---:|---:|
| Direct: 43 titles + 43 explanations + 43 prompts | 129 | 22 (17.1%) | 69 (53.5%) | 38 (29.5%) | 0 |
| ES-4: 10 titles + 10 explanations + 10 prompts | 30 | 0 | 14 (46.7%) | 16 (53.3%) | 0 |
| QER: 89 titles + 89 explanations + 89 questions | 267 | 25 (9.4%) | 188 (70.4%) | 54 (20.2%) | 0 |

The classification is a language diagnostic, not a finding rank and not a governance change.

## 4. Assessment-language diagnosis

### Questions

The 43 questions average 19.1 words. Eighteen are H2, usually because the question stacks several governed objects or enumerates multiple decision paths. For example:

> “When a new payment model or major market shift appears, how do you decide whether to watch it, test it, prepare for it, invest in it or stay out?”

The concept is clear, but the six-way verb sequence increases processing load. By contrast, questions such as “How do you know what payment needs and workflows matter most to the clients you serve or want to serve?” feel direct, domain-authentic and human.

### Answer choices

The answer corpus is the strongest large surface. Choices average 21.6 words; 256 of 258 are H0/H1. The L0-to-L5 progression is generally intuitive: absence or reactive practice progresses toward structured, connected and adaptive management capability. The practitioner transformation in v0.7.4 is successful because most choices describe how the business operates rather than naming a maturity state.

The cumulative burden comes from reading six moderately long statements for 43 questions, not from pervasive bad writing. The two H2 choices are 37 words each and combine multiple qualifications. A later pass should preserve ladder distinctiveness before shortening anything; answer choices carry scoring-state meaning and are higher semantic risk than ordinary UI copy.

### Instructions and controls

Navigation and save language is mostly H0. The H3 items are method terms exposed during exceptional paths: “Structural N/A,” “Intentional Choice,” “evidence path,” and “governed assessment.” Those concepts may be analytically necessary, but the current labels require the respondent to understand PFI’s internal ontology. This is a presentation problem, not permission to remove the underlying states.

## 5. Results-language diagnosis

The approved Overview shell is the most coherent downstream surface. Fourteen of 18 live-Results objects are H0 and four H1. “A focused view of the payments franchise,” “What stands out,” and “The Composite establishes the overall position. The Profile reveals the shape of that position.” establish a concise executive hierarchy.

The Illustrative Results voice is similarly accessible. Its short titles and plain explanatory sentences provide a useful model for cadence, though its generic illustrative content is not an analytical-language source.

The break occurs in dimension drill-down. “Governed response evidence,” “inference boundary,” “Signal,” “Structural N/A” and “Intentional Choice” expose machinery. “These statements preserve the selected evidence and its inference boundary. They do not establish a diagnosis.” is precise, but sounds like a methodology note rather than respondent guidance. The Overview feels like a product; the drill-down begins to feel like validation documentation.

Classification/orientation copy is concise but generic. No additional governed classification narrative was found beyond the classification label, composite/profile orientation sentence, and illustrative-only orientation language. Humanization must not invent classification meaning.

## 6. Direct + ES-4 diagnosis

### Direct

Direct titles are relatively strong: 40 of 43 are H0/H1. The burden sits in explanations (27 H2) and, to a lesser extent, prompts (8 H2). Explanations average 29.7 words and frequently carry both the observation and a defensive boundary sentence. The following is analytically careful but reads as framework prose when placed beside several similar findings:

> “Management cannot consistently establish the dependencies that sustain material payment delivery together with workable continuity, fallback or recovery arrangements. Available evidence may be absent or limited to selected, reactive, person-dependent or untested procedures; this is not a resilience rating.”

The substantive terms—dependencies, continuity, fallback, recovery—are appropriate domain language. The cumulative qualification and rating disclaimer create the humanization need.

### ES-4

ES-4 is the most demanding governed finding family: 16 of 30 objects are H2; explanations average 38.5 words, and the longest is 56. This is partly necessary analytical precision. Each item must state what multiple L2 constructs establish individually while avoiding an unsupported relationship conclusion. The repeated structure—constituent A exists, constituent B exists, coverage is inconsistent, the assessment does not establish the connection—is consequently noticeable.

ES-4 should therefore be humanized separately from Direct. Its semantic review must check every constituent anchor and exact predicate after any edit.

## 7. QER diagnosis

The approved QER registry is substantially successful: 79.8% of its 267 objects are H0/H1. Titles are concise and directional; explanations usually translate the relationship into recognizable management terms. For example:

> “Client evidence is connected to proposition and portfolio positioning.”

The principal repetition is in the 89 examination questions: 47 are H2, often because they begin with “Examine whether” and carry several objects or qualifications. This is understandable in a governed question registry but can sound procedural when repeated in an Agenda. QER language must not be edited casually: directionality and output identity are governing, and H1 did not modify it.

Patterns and pattern-level QER prompts are longer than atomic outputs; the longest reviewed prompt is 33 words. Their complexity is often necessary analytical precision, but page-level presentation could potentially reduce repeated instruction words without altering the stored question. That decision belongs to a later controlled phase.

## 8. Examination Agenda diagnosis

The Agenda is the largest respondent-facing problem.

- Six of 14 static framing objects are H3: “Atomic unresolved determinations generated from the governed evidence routes,” “Boundary and provenance,” “Internal determination,” “Boundary ceiling,” “Routed from,” and “Approved output IDs.”
- The UI exposes Topic IDs and MD IDs alongside the finding.
- All 62 unresolved-determination texts and all 62 boundary ceilings are method-facing language. They are useful for auditability, but unsuitable as primary respondent interpretation.
- MD labels vary: 36 are H1 and 26 H2. Topic names are generally understandable (24 H1), though they read as taxonomy labels rather than findings.

The Agenda currently tries to serve two audiences at once: the respondent seeking insight and the reviewer verifying governed provenance. Traceability should remain available, but its present prominence makes the page read like an internal workpaper. This is a presentation-layer issue; removing analytical traceability from the result object is neither necessary nor authorized.

## 9. Future-report-input diagnosis

Only current canonical application/report language was inventoried. Of 44 objects, 36 are H0/H1, three H2 and five H3. The report’s executive overview is readable; its governance/debug language is not:

- “Canonical Topic then Management Determination order - not priority or severity”
- “No Examination candidate qualified under the governed evidence, relationship and exact-configuration routes…”
- “Governed source, construct and response level”
- “Engine {version} | Registry {version}”

The current PDF also renders internal MD labels, unresolved determinations and provenance dynamically. Those objects are counted under Agenda internal language rather than duplicated in the totals. They remain explicit future-report inputs and inherit the same H3 diagnosis when rendered.

The future Detailed Report should not be redesigned until its language architecture is separated into executive narrative, evidence, and optional audit traceability.

## 10. Systemic language-pattern analysis

Mechanically measured across all 1,131 objects:

| Pattern | Count |
|---|---:|
| Objects containing the exact word `evidence` | 305; 330 total occurrences |
| Objects containing the exact word `material` | 216; 218 total occurrences |
| Objects containing `whether` | 141 |
| Objects containing `not reliably` | 10 |
| Objects containing `does not establish` | 17 |
| Objects containing `the assessment does not` | 20 |
| Objects containing `governed` | 18 |
| Exact `Management cannot consistently establish` | 4 |

The mechanically detected counts understate structural repetition. Semantically equivalent formulations—“cannot reliably establish,” “lacks a consistent view,” “is not consistently visible,” “does not show,” “remains unresolved”—produce the same negative cadence without sharing an exact phrase.

The most important systemic patterns are:

1. **The post-assessment voice changes from practitioner dialogue to analytical workpaper.** This is driven most visibly by Agenda details and report traceability language.
2. **Boundary protection is repeated item by item.** It preserves legitimate uncertainty but becomes the dominant voice when several findings appear together.
3. **Findings rely on negative epistemic construction.** Repeated “cannot,” “not reliably,” “does not establish,” and “unresolved” phrasing is accurate but tiring and can feel machine-generated.
4. **Prompts often sound like audit procedures.** “Trace,” “compare,” “establish,” and “examine” are useful verbs, but long multi-part prompts read like work programs rather than executive questions.
5. **Methodology nouns replace direct communication.** “Determination,” “provenance,” “inference boundary,” “evidence route,” “configuration” and source IDs describe PFI’s machinery rather than the business issue.

Passive voice is not the primary problem. Clause stacking, nominalization, repeated qualification and dual-audience presentation matter more.

## 11. Three types of complexity

### A. Necessary domain language

Terms such as payment flows, pricing, spread, revenue realization, routing, clearing, settlement, liquidity, margin, adoption, utilization, client friction, balance sheet, cost to serve and migration carry real Transaction Banking meaning. They should remain unless a more precise industry term is available. Specialized language is not automatically H2.

### B. Necessary analytical precision

Direct L0/L1 language must remain valid across both states. ES-4 must describe constituent L2 evidence without inventing a tested relationship. QER must preserve directionality. Phrases that limit causation, recommendation, priority, benchmark or outcome claims often protect important ceilings. Humanization may relocate or simplify those protections, but cannot remove their substance.

### C. Unnecessary language complexity

Internal IDs as primary labels, “atomic unresolved determinations,” repeated “governed” framing, redundant per-card disclaimers, abstract construct labels and multi-clause prompts are the first targets. They can generally be changed at the presentation or wording layer without changing the underlying analytical object.

## 12. Language already working well

These exact examples demonstrate the desired voice:

- “Payments growth can hide as much as it reveals.”
- “How do you know what payment needs and workflows matter most to the clients you serve or want to serve?”
- “A focused view of the payments franchise.”
- “What stands out.”
- “Client evidence is connected to proposition and portfolio positioning.”
- “Complete the assessment to generate your PFI result.”
- “PFI identifies where to look; deeper examination determines what, if anything, should change.”

They are direct, domain-aware and confident without pretending to know more than the assessment establishes.

## 13. Language creating unnecessary respondent burden

Representative exact examples:

- “Atomic unresolved determinations generated from the governed evidence routes. Their order is structural, not a priority ranking.” — H3; methodology is the subject.
- “Boundary and provenance” / “Internal determination” / “Approved output IDs” — H3; reviewer vocabulary exposed as respondent navigation.
- “These statements preserve the selected evidence and its inference boundary. They do not establish a diagnosis.” — H3/H2 in experience; precise but workpaper-like.
- “No Examination candidate qualified under the governed evidence, relationship and exact-configuration routes for this assessment.” — H3; implementation taxonomy replaces a plain empty state.
- “Pricing logic is defined and realization monitored for important areas, but whether the two reconcile is unresolved.” — H2; valid domain content in a formal construction.

No replacement wording is proposed in H1.

## 14. Recommended controlled humanization sequence

1. **Presentation architecture and method-language containment.** Decide what is primary respondent language versus expandable audit traceability on dimension, Agenda and report surfaces. This addresses the H3 problem without changing analytical objects.
2. **Results and Agenda framing.** Humanize static headings, introductions, labels, empty states, count language and CTAs. These are comparatively low semantic risk and establish the target voice.
3. **Direct findings, by component.** Review titles first, explanations second and prompts third. Verify every change against L0/L1 anchors and MD ceilings. Do not combine this with ES-4.
4. **ES-4 findings.** Handle as a separate high-precision pass with predicate-by-predicate semantic verification.
5. **QER presentation and prompts.** Preserve approved registry text initially; first test whether UI treatment can reduce repeated “Examine” framing. Any text edit requires QERO-level governance and directionality checks.
6. **Assessment questions.** Review the 18 H2 questions without touching answers. Revalidate construct identity and respondent comprehension.
7. **Assessment answer choices.** Review last and ladder by ladder. Any change requires six-state semantic comparison, scoring/state-identity integrity checks and a new explicit language approval.
8. **Detailed Report language architecture.** Only after Results/Agenda voice is approved; distinguish executive interpretation, evidence and optional provenance. Do not recover the historical report as part of this sequence.
9. **End-to-end voice review.** Read representative full journeys—not isolated strings—from question and answer through Result, finding, Agenda and future report. Check cumulative burden, consistent terminology and preserved ceilings before implementation.

The safe unit of approval is a bounded language family with its own semantic verification, not one large cross-product rewrite.

## 15. Source provenance and hashes

| Source | Role | SHA-256 |
|---|---|---|
| `server/data/questions_43.json` | Approved v0.7.4 questions and answers | `27d2ef39df2ee0feed96f3ba3fbbc5d5e03517b37ecb621521c9b86413e4039b` |
| `docs/review/PFI_Phase_4_Direct_ES4_Executive_Language_Corpus_v0.3.0.md` | Closed Direct + ES-4 semantic-language baseline | `00deb803ea355738195ef9dfe010779780a4d593849f0f207b104ef51732f100` |
| `server/governance/PFI_Executive_Output_Binding_Registry_v1.0.0.json` | Approved QER executive language | `29b9872b8f8e297ef4680a48f04e301982c0e33ef1c7862e8fe44d769627c830` |
| `server/closed_engine/pfi_registry_v1.1.1.json` | Topics, MDs, boundaries and dimension names | `3df9f1bb3e59b5863a295939cb4356eafa829c9b32bd95bc8900274a2b4caa56` |
| `src/pages/HomePage.tsx` | Current entry experience | `ed674b42d41a8e10a21efc6edd3936e3ef3faf81e9a750612b2fbb2aff25fdd6` |
| `src/pages/AssessmentPage.tsx` | Current assessment framing | `e8d89fd3a7ff8b4c6be98abac4a725336b2f7890b61f0078ae9a603f0fcea186` |
| `src/pages/IllustrativeResultsPage.tsx` | Current illustrative Results | `8ac33c5d725d3797bee014b776fde0b091c809d2e2751b4ed16789aa687bc142` |
| `src/pages/ResultsPages.tsx` | Current live Results, dimensions, Agenda and report page | `4fc4ff9ab6ff698f9e861339723d934359e6014b4740d1180974ee41f7adbad2` |
| `src/components.tsx` | Shared respondent UI | `0b7683deead4c02c6b76a90b106c52b5932823f8ce5c4bdad56fd90b84812b88` |
| `server/report.py` | Current generated-PDF language inputs | `64fec37eba8b4e0c44264ff75d9944f4af9a4664e0f9e40fdbab2eb50882ffba` |
| `docs/review/PFI_Respondent_Language_Humanization_H1_Inventory_v0.1.0.json` | Exact diagnostic inventory; not language authority | `87d73aeae1f46edee92931921361f090261666aeb08d0d932b7b379664b388dc` |

The diagnostic report’s own SHA-256 is reported externally after finalization because embedding it would change the file hash.
