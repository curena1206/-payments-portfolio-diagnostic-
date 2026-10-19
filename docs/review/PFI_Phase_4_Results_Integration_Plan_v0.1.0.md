# PFI Phase 4 — Results Integration Plan

**Status:** REVIEW-ONLY IMPLEMENTATION PLAN — NOT IMPLEMENTED  
**Version:** v0.1.0  
**Date:** October 8, 2026  
**Scope:** Live Results overview, dimension views, What Stands Out, Examination Agenda, respondent-useful traceability, language binding and validation. Detailed Report redesign is excluded.

## 1. Executive conclusion

The current uncommitted Phase 4 candidate is a functioning live-results foundation, not a completed governed respondent experience.

It already carries a completed 43-question assessment through the canonical engine; publishes the Composite, Classification and eight dimension results; evaluates ordinary QER relationship states; preserves directional QERO identities; binds approved atomic QER language; stores and reloads one canonical result; and renders the full result journey. Current browser validation passes.

Four material gaps remain:

1. Direct and ES-4 findings still render internal MD labels and unresolved-determination text because their approved corpora have no runtime binding.
2. H2A is not implemented on the dimension and Agenda surfaces; respondent pages expose construct IDs, Topic/MD IDs, Signal badges, inference boundaries, internal determinations, boundary ceilings, CRR/source IDs, route provenance and QERO IDs.
3. The registry contains 16 approved Pattern language objects, but the application contains no Pattern predicate evaluator, qualification result, routing rule or runtime binding. The language registry alone does not authorize activation.
4. What Stands Out uses the first three converged Agenda objects in canonical Topic/MD order. This is deterministic and non-ranking in code, but it structurally favors earlier Topics and is not an approved projection policy.

There is also a prerequisite product-definition issue: the engine converges Direct, QER and ES-4 routes into one Topic/MD Agenda object, while the approved language authorities describe atomic outputs. Carlos must approve whether the respondent-facing unit remains one converged Agenda card, becomes one card per atomic output, or uses a governed deterministic consolidation. That decision affects finding counts, cards, traceability and What Stands Out.

## 2. Current repository state

- Repository: `payments-franchise-index`
- Branch: `codex/pfi-full-production-43-8`
- HEAD: `6d2ddbe574c57b50e954160c7aea8503ae879ab6` — `chore: freeze approved PFI v0.7.4 respondent language`
- Worktree: not clean. The Phase 4 candidate, QER implementation/binding, tests and review artifacts remain uncommitted.
- This plan adds only this review artifact. It does not alter the Phase 4 candidate.

Current modified tracked files before this plan:

- `e2e/pfi.spec.ts`
- `server/app.py`
- `server/tests/test_application.py`
- `server/tests/test_integrity.py`
- `src/components.tsx`
- `src/pages/IllustrativeResultsPage.tsx`
- `src/pages/ResultsPages.tsx`
- `src/styles.css`
- `src/types.ts`
- `tests/product.contract.test.tsx`

Current untracked implementation/review areas before this plan:

- `docs/review/`
- `server/executive_outputs.py`
- `server/governance/`
- `server/qer.py`
- `server/tests/test_qer.py`

## 3. Approved authority verification

| Authority | Verified SHA-256 | Format | Current runtime status | Exact authority role |
|---|---|---|---|---|
| `docs/review/PFI_Respondent_Language_Humanization_H2A_Presentation_Architecture_v0.2.0.md` | `f848111f511e23baac1344802054717aa34a971ef72eb85bac90dc4c943a0ee6` | Structured Markdown | Not bound; requires implementation of its P/T/I/REMOVE rules and approved static strings | Sole approved presentation architecture. The What Stands Out count/CTA row remains provisional. |
| `docs/review/PFI_Respondent_Language_Humanization_H2B1_Direct_Corpus_v0.2.0.md` | `3a15890276321a6908a1a9ade6394be900098d20df653307fcf079e8552bc2f6` | Structured Markdown; 43 sections and 129 proposed language fields | Not machine-bound; internal MD fallback is rendered instead | Approved Direct respondent-language authority, keyed by `ETR-D01`–`ETR-D43`. |
| `docs/review/PFI_Respondent_Language_Humanization_H2B2_ES4_Corpus_v0.2.0.md` | `fdea86f2b4ea5d8a3dd7aa49d4f3dc5b4dae9a52e3984bb08ab77dbaf53e9e0e` | Structured Markdown; 10 sections and 30 proposed language fields | Not machine-bound; internal MD fallback is rendered instead | Approved ES-4 respondent-language authority, keyed by `E4-01`–`E4-10`. Carlos's later approval supersedes the file's older internal pending-approval status. |
| `server/governance/PFI_Executive_Output_Binding_Registry_v1.0.0.json` | `29b9872b8f8e297ef4680a48f04e301982c0e33ef1c7862e8fe44d769627c830` | Machine-readable JSON; 89 unique objects | Hash-pinned loader exists. The 73 QERO objects can bind; 16 QERPAT objects have no runtime qualification path. | Sole approved QER/Pattern language authority: 21 Alignment, 52 Disconnect and 16 Higher-order Pattern objects. |

Supporting analytical authorities were also verified:

- Canonical analytical registry `server/closed_engine/pfi_registry_v1.1.1.json`: `3df9f1bb3e59b5863a295939cb4356eafa829c9b32bd95bc8900274a2b4caa56`.
- Approved assessment `server/data/questions_43.json`: `27d2ef39df2ee0feed96f3ba3fbbc5d5e03517b37ecb621521c9b86413e4039b`.

### Machine-readable authority rule

Do not hand-copy approved prose into React or Python dictionaries. Direct and ES-4 need a controlled machine-readable projection of the approved Markdown corpora. The projection should be generated mechanically, contain stable IDs and the three approved fields, record the exact source path/hash, and fail closed if the source hash, object count, ID set or extracted text changes. It is a build/runtime projection, not a second editable language authority. Changes must originate in a newly approved corpus version and regenerate the projection.

The existing QER/Pattern JSON remains authoritative directly; it must not be copied into another language registry.

## 4. Current implementation inventory by Results surface

| Surface/capability | Status | Current behavior | Gap to approved state |
|---|---|---|---|
| Assessment submission and persistence | Implemented and verified | Saves each response, resumes the latest in-progress assessment, requires all 43 responses, computes and stores one canonical result. | Preserve unchanged; add regression coverage around integration. |
| Composite and Classification | Implemented and verified | Live `published_result` and `classification` render in the approved Results shell. | No analytical gap. The generic orientation sentence is not classification-specific, which avoids inventing ungoverned interpretation. |
| Eight-dimension profile | Implemented and verified | Live published dimension scores drive labels, bars and values. | No live-data gap. Preserve approved overview presentation. |
| QER evaluation | Implemented and verified for 23 CRR relationships | `server/qer.py` deterministically creates relationship states and directional QERO identities; ordinary submission supplies states to the engine. | Predicate catalog provenance remains encoded in code constants rather than a separately loaded predicate registry. Preserve exact behavior and tests. |
| Atomic QER language | Implemented and verified | Hash-pinned registry lookup binds exact QERO language; output IDs survive convergence; QER Agenda content uses approved titles/explanations/prompts. | Alignment objects bind into `qer_executive_outputs` when qualified but do not route to Agenda because the engine routes Disconnects only. Do not change this without analytical/presentation authority. |
| Pattern language | Not implemented | Sixteen QERPAT objects exist only as approved language records. | No governed runtime predicates, qualified Pattern identities, routing/convergence contract or presentation destination were found. Co-occurrence is explicitly insufficient. Language cannot be activated yet. |
| Direct language | Not aligned | Direct qualification and stable `ETR-Dxx` route identities exist in Agenda provenance. UI falls back to `md_label` and `unresolved_determination`. | Bind exact H2B-1 fields by `route_id`; retain all internal provenance. |
| ES-4 language | Not aligned | Exact ES-4 configurations qualify in the engine; `active_es4` and Agenda provenance retain `E4-xx`. UI falls back to internal MD language. | Bind exact H2B-2 fields by `source_id`/`route_id`; retain configurations and provenance internally. |
| Converged finding assembly | Partial | Engine merges candidates by `(topic_id, md_id)` and aggregates provenance in canonical Topic/MD order. QER binding may attach multiple QER outputs to one item. | No governed presentation rule states how Direct, QER and ES-4 atomic language should coexist when routes converge on one Agenda object. |
| What Stands Out | Implemented but decision-blocked | `examination_agenda.slice(0, 3)`; cards omit prompts; count/link appears only when more than three exist. | First-three is not an approved selection policy and inherits early Topic/MD bias. Approved H2A framing is absent; count/CTA language is provisional. |
| Examination Agenda | Partial and not H2A-aligned | Shows every converged Agenda item in structural order. QER gets executive language; others get MD fallback. | Wrong title/introduction/empty state; technical IDs and methodology are visible; Direct/ES-4 prompts absent; `Examine:` handling does not match H2A. |
| Dimension detail | Partial and not H2A-aligned | Shows score, questions, selected v0.7.4 anchors and dimension-related Agenda objects. | Exposes construct IDs, `Signal`, `Structural N/A`, `Intentional Choice`, full inference boundaries and method-facing labels. Related findings inherit language gaps. |
| Respondent traceability | Implemented as internal audit disclosure, not approved traceability | Agenda accordion shows internal determination, boundary ceiling, source IDs and output IDs; dimension cards show raw construct/method metadata. | Replace respondent display with optional questions, selected statements, business construct names and only governed material limitations. Keep raw metadata in the canonical result/tests, not UI. |
| Results empty states and boundaries | Not aligned | Method-facing qualification text is displayed; no approved general H2A boundary is present. | Apply exact approved H2A static wording and retain item-specific Direct/ES-4/QER protections where required. |
| Detailed Report | Existing but out of scope | Current PDF carries internal IDs, signals and provenance. | Do not redesign in Phase 4 Results integration. Ensure Results changes do not silently mutate report input semantics. |

## 5. Existing QER/Pattern binding differences

`server/executive_outputs.py` correctly pins and validates the 89-object registry and binds qualified QERO objects by stable identity. It does not bind QERPAT identities because none are produced by runtime analysis. This is correct fail-closed behavior.

The current QER path has three presentation limitations:

1. `executive_outputs` are attached only to converged Agenda objects carrying ES-2 Disconnect provenance. Qualified Alignment objects remain in `qer_executive_outputs` but have no respondent surface.
2. Multiple directional QERO outputs may render inside one Agenda article. The current component repeats title/explanation/prompt blocks without a governed consolidation rule.
3. When a converged Agenda object has QER plus Direct or ES-4 provenance, the presence of `executive_outputs` causes the UI to render only QER language; Direct/ES-4 meanings are not represented.

The 16 Pattern records include approved language and a boundary stating that separately governed predicates are required. No executable Pattern predicate catalog was found in `server/qer.py`, the closed engine, application assembly, types or tests. Pattern language is therefore approved but not executable.

## 6. File-by-file integration map

| File/area | Planned responsibility | Controlled change | Must remain unchanged |
|---|---|---|---|
| `docs/review/PFI_Respondent_Language_Humanization_H2B1_Direct_Corpus_v0.2.0.md` | Direct language authority | Read-only source for mechanical projection and verification. | All approved text and hash. |
| `docs/review/PFI_Respondent_Language_Humanization_H2B2_ES4_Corpus_v0.2.0.md` | ES-4 language authority | Read-only source for mechanical projection and verification. | All approved text and hash. |
| `server/governance/PFI_Executive_Output_Binding_Registry_v1.0.0.json` | QER/Pattern language authority | Continue direct hash-pinned use; no duplicate text. | All 89 objects, metadata, hash and binding boundaries. |
| New generated Direct/ES-4 projection under `server/governance/` | Runtime-readable projection | Store 53 IDs and exact approved fields plus source hashes/version; generation and equality tests must be deterministic. | No analytical predicates, ranking fields or rewritten text. |
| `server/executive_outputs.py` or a narrowly separated language-binding module | One fail-closed binder for respondent language | Add Direct/ES-4 lookup by stable provenance identity; preserve QERO lookup; validate complete/nonduplicate ID sets and source hashes. | Qualification, convergence, scoring and registry semantics. |
| `server/app.py` | Submission adapter and canonical-result enrichment | Call presentation binding after governed engine/QER evaluation; store stable language bindings without removing raw provenance. | Response validation, QER predicates, engine request, scoring and storage semantics. |
| `server/qer.py` | Existing QER predicate and QERO identity authority | No language or selection changes. Pattern work remains blocked unless separately governed predicates are supplied. | All predicates and output identity logic. |
| `src/types.ts` | Typed presentation payload | Add family-neutral bound-output and respondent-trace fields only as required; keep internal fields available but not displayed. | Canonical analytical fields and stable IDs. |
| `src/resultHelpers.ts` | Pure derivation for dimension evidence/traceability | Add deterministic mapping from provenance constructs/source identities to relevant questions and selected anchors; no semantic inference. | Agenda order and qualification. |
| `src/pages/ResultsPages.tsx` | Overview, dimension, Agenda and report transition | Render family-neutral approved language; apply H2A hierarchy/static text; hide internal metadata; add optional respondent-useful traceability. | Approved overview shell, scores, bars, report transition structure and selection behavior until separately approved. |
| `src/components.tsx` | Shared finding/traceability primitives | Introduce reusable executive finding and optional traceability components if needed. | Frozen Home/Assessment/Illustrative surfaces and their shared footer behavior. |
| `src/styles.css` | H2A presentation styling | Style only the approved hierarchy and responsive traceability controls. | Frozen Home, Assessment and Illustrative Results presentation. |
| `server/tests/test_integrity.py` | Authority integrity | Pin Direct/ES-4 source hashes and projection identity/text equality; retain QER registry pin. | Existing frozen hashes. |
| `server/tests/test_application.py` | End-to-end payload semantics | Test each family binding, convergence cases, raw provenance preservation, no scoring/qualification change and save/resume. | Existing analytical expected results. |
| `server/tests/test_qer.py` | QER identity behavior | Extend only if needed to prove no regression; do not add Pattern predicates. | Existing predicate results. |
| `tests/product.contract.test.tsx` | H2A respondent contract | Assert approved UI text and absence of IDs/method vocabulary; test all three bound families and traceability. | Frozen surface contracts. |
| `e2e/pfi.spec.ts` | Browser journey and responsive verification | Replace assertions that currently expect CRR/internal metadata; add representative Direct/QER/ES-4 pages, traceability and no-leak checks. | Existing completion, persistence, scoring and responsive checks. |
| `server/report.py` | Existing PDF | Regression-only during this phase. | No Detailed Report redesign or language migration. |

## 7. Gaps and dependencies

### Ready dependencies

- Exact stable Direct IDs exist as `ETR-D01`–`ETR-D43` in Agenda provenance.
- Exact stable ES-4 IDs exist as `E4-01`–`E4-10` in `active_es4` and Agenda provenance.
- Exact stable QER identities exist as QERO IDs and already survive convergence.
- Respondent-selected v0.7.4 question/answer text is available through `qes` and the questionnaire.
- Raw provenance, boundaries, Topic/MD routing and authority hashes remain available internally.

### Blocked or decision-dependent dependencies

- Pattern execution: missing governed predicates, qualification output and routing/presentation contract.
- Convergence presentation: no approved rule for one MD card with multiple atomic outputs.
- What Stands Out projection: no approved selection policy.
- Preview count/CTA: explicitly provisional in H2A.
- Finding-specific QER limitation presentation: H2A permits it where materially needed, but the QER registry has no separate respondent-facing limitation field. Do not display raw ceilings or author new limitations without authority.

## 8. Proposed independently testable implementation stages

### Stage 1 — Direct and ES-4 authority projection and payload binding

1. Mechanically project the 43 Direct and 10 ES-4 approved language records into one generated, hash-traceable machine-readable artifact.
2. Validate exact IDs, counts, titles, explanations, prompts, protection classifications and source hashes.
3. Bind by `ETR-Dxx` and `E4-xx` provenance identity after engine convergence without changing qualification or order.
4. Preserve QER binding byte-for-byte and retain raw MD/Topic/route/boundary provenance internally.
5. Do not change rendering, selection or H2A layout in this stage; expose a testable family-neutral payload contract.

This is the recommended first implementation stage because it closes the largest language gap, is deterministic, is independently testable and does not require deciding What Stands Out.

Before implementation, Carlos should confirm the convergence presentation contract. The safest Stage 1 payload can retain all qualified atomic bindings per Agenda object without yet choosing how many respondent cards they become.

### Stage 2 — H2A Examination Agenda and finding-card presentation

1. Render approved family-neutral title, explanation and examination direction.
2. Apply the approved Agenda title, introduction, empty state, prompt label and general boundary.
3. Remove Topic/MD IDs, internal labels, unresolved determinations, raw ceilings, routes, CRR/QERO IDs and hashes from respondent display.
4. Keep business-readable Topic context subordinate.
5. Implement the approved convergence presentation contract.

### Stage 3 — H2A dimension view and respondent-useful traceability

1. Apply `Dimension view`, `Your responses`, `What your responses show` and `Related questions`.
2. Show questions and selected response statements; remove construct IDs, raw levels, Signal badges and full inference boundaries.
3. Express structural non-applicability and deliberate choice in respondent language only where applicable.
4. Add `How PFI reached this finding` with exact contributing questions/answers and business construct names, not internal routes.
5. Retain all internal data in the canonical result.

### Stage 4 — Results overview/H2A completion excluding selection

1. Apply approved no-findings copy, preview framing and section-level boundary.
2. Preserve the approved Results layout, scores and profile.
3. Continue using the current selection behavior temporarily only if Carlos explicitly authorizes it as an interim behavior; otherwise hold What Stands Out cards behind the selection decision.
4. Do not adopt the provisional count/CTA wording without approval.

### Stage 5 — What Stands Out policy after separate approval

Implement only the selected deterministic policy, freeze it with representative/exhaustive tests, and document that it is a presentation projection rather than analytical priority.

### Stage 6 — Pattern integration only after predicate authority exists

Recover or approve the separately governed Pattern predicates, exact qualified identity output, convergence/routing contract and presentation destination. Then bind existing QERPAT language by stable ID. Do not infer Patterns from co-occurrence, counts, adjacent findings or scores.

### Stage 7 — Full regression and product acceptance

Run integrity, analytical, application, product-contract and browser suites; compare canonical results before/after; visually inspect representative dense, sparse, Direct, QER, ES-4, structural-N/A and intentional-choice cases. Stop before Detailed Report redesign.

## 9. What Stands Out: current behavior and decision options

### Current behavior

The UI takes `examination_agenda.slice(0, 3)`. Engine order is deterministic `(topic_id, md_id)`, explicitly non-evaluative. The implementation does not rank, but early Topics systematically win the three available positions whenever they qualify. Later-dimension findings can be omitted regardless of how materially different they are. Selection currently operates on converged Agenda objects, not atomic outputs.

### Deterministic, non-ranking options for Carlos's separate decision

| Option | Rule | Benefit | Limitation/governance consequence |
|---|---|---|---|
| A. Canonical first three | Keep first three converged Agenda objects in Topic/MD order. | Simplest, stable and already implemented. | Known early-Topic structural bias; must be described as a preview, never priority. |
| B. Dimension-spread projection | In canonical order, select the first item, then the earliest items that add previously unrepresented dimensions; fill remaining slots canonically. | Uses existing non-ranking construct/dimension provenance and broadens portfolio coverage. | Introduces a new representation objective; cross-dimensional findings and convergence require exact rules. |
| C. Topic-band spread | Partition canonical Topics into three fixed governance-approved bands and take the first qualifying object in each; fill empty bands canonically. | Reduces early-list domination without scoring importance. | Band definitions are new presentation governance and can still privilege the first item within each band. |
| D. Source-family spread | Prefer representation of Direct, QER and ES-4 when each is present, preserving canonical order within family. | Shows distinct analytical routes without assigning severity. | Source family is internal methodology, converged items can carry multiple families, and equal family display has no current respondent rationale. |
| E. No card projection until governed | Show the result/profile plus complete-Agenda transition and count, with no three-card subset. | Avoids arbitrary omission and implied priority. | Departs from the approved illustrative architecture's three-card presentation and requires product approval. |

Hash rotation, assessment-ID seeding, text analysis, LLM judgment, score inference and arbitrary array position beyond the disclosed canonical rule are not recommended. They add no governed reason why A/B/C should appear instead of D/E/F.

No option is selected by this plan. The selection decision must follow the finding-unit/convergence decision.

## 10. Validation and browser strategy

### Current validation results on this worktree

| Suite | Result | Interpretation |
|---|---|---|
| ESLint and TypeScript | Passed within `pnpm verify` | Current source is lint/type clean. |
| Vitest product contract | **8/8 passed** | Covers frozen entry/illustrative surfaces, live scores/profile, current first-three behavior, empty/sparse results and QER rendering. It currently expects Direct MD fallback and does not validate H2A. |
| Server application/integrity/QER | **23/23 passed** after local-loopback permission was granted | Confirms persistence, scoring, QER production path, directional QERO binding, registry integrity and bounded special states. Initial socket permission errors were sandbox-environment failures, not product failures. |
| Closed-engine suite | **70 passed; 5 environment errors out of 75** | The five errors are all `ModuleNotFoundError: jsonschema` in schema/conformance tests. No assertion failed. The workspace Python supplied for this task also lacks `jsonschema`, so a fully green engine run requires the project validation environment to provide that declared test dependency. |
| Production build | Passed as the Playwright web-server prerequisite | Confirms the current candidate builds. |
| Playwright browser suite | **11/11 passed in 54.1s** on local port 8766 | Covers ordinary QER completion, exact CRR43-02/19 language, full 43-question journey, reload persistence, full Agenda, PDF availability, save/resume, keyboard selection, approved frozen surfaces and horizontal overflow at 320/375/768/1280. Port 8765 was occupied; using 8766 was an environment adjustment, not a product change. |

The aggregate `pnpm verify` command is not fully green only because its system Python lacks `jsonschema`; it also stops before its final build step. The build independently passed through Playwright. This dependency should be made reproducible before Phase 4 acceptance, without changing engine behavior.

### Required integration tests

1. **Authority integrity:** exact source hashes; 43/10/89 counts; unique stable IDs; exact three-field text equality; no hand-copied UI strings.
2. **Qualification preservation:** before/after equality for scores, dimensions, classification, QES, Signals, relationship states, QERO IDs, active ES-4 and raw Agenda provenance across golden and representative states.
3. **Binding completeness:** every qualified Direct/ES-4/QER identity resolves exactly once; unknown or missing IDs fail closed; unused Pattern text never activates.
4. **Convergence:** representative Direct+QER, Direct+ES-4, QER+ES-4 and all-three collisions preserve every qualified identity and apply only the approved presentation rule.
5. **Ceilings:** explicit Direct/ES-4 item limitations remain verbatim; QER language remains registry-verbatim; no raw ceiling is substituted as respondent prose.
6. **H2A no-leak contract:** respondent DOM contains no construct IDs, Topic/MD IDs, ES-1/ES-2/ES-4 labels, CRR/QERO IDs, raw route IDs, `unresolved determination`, raw inference/boundary labels or hashes.
7. **Traceability accuracy:** each displayed question/answer exactly matches the contributing construct and selected v0.7.4 response; structural N/A and deliberate choice are described correctly.
8. **Selection:** after approval, exhaustive or broad generated-state tests prove determinism, no ranking fields, exact maximum-three behavior and declared coverage rule.
9. **Save/resume:** partial assessment resumes correctly; completed stored results reload identically; integration adds no recomputation drift.
10. **Browser:** desktop/mobile screenshots and overflow checks for overview, each dimension state, dense Agenda, traceability open/closed, zero/one/two/three/many findings and long approved language.
11. **Frozen surfaces:** pixel/contract checks for Home, Assessment and Illustrative Results; shared-component/style changes must not alter them.
12. **Report isolation:** PDF generation remains functional and canonical analytical content is unchanged; no Detailed Report redesign assertions are added in this phase.

## 11. Decisions requiring Carlos approval

1. **Finding unit after convergence:** one card per converged Topic/MD Agenda object, one card per atomic output, or a specifically governed deterministic consolidation.
2. **What Stands Out policy:** choose one option or authorize another non-ranking rule; separately approve final count/CTA wording.
3. **Pattern status:** confirm Patterns remain deferred until their governed predicates and routing contract are recovered/approved. Language approval alone is insufficient.
4. **Alignment presentation:** confirm that qualified QER Alignment objects remain internal/not Agenda-routed under current engine semantics, or authorize a separate governed surface. Do not infer this from the existence of approved Alignment prose.
5. **Machine-readable Direct/ES-4 projection:** approve the generated, source-hash-pinned projection model as a noneditable derivative of the approved corpora.
6. **QER-specific trace limitation:** decide whether registry language alone is sufficient or whether a separately governed respondent-readable limitation field is needed for any QERO; raw engine ceilings must remain hidden.

## 12. Risks to frozen surfaces and controls

| Risk | Control |
|---|---|
| Shared component/CSS changes alter approved Home, Assessment or Illustrative Results | Use Results-specific components/classes; retain existing frozen product-contract and browser tests; compare screenshots before acceptance. |
| Presentation binding changes analytical output | Bind only after engine evaluation; compare analytical fields byte-for-byte before/after; reject presentation fields at engine boundary. |
| Duplicate language authorities drift | Generate Direct/ES-4 projection from exact approved hashes; prohibit manual edits; keep QER/Pattern in the existing JSON only. |
| Convergence silently hides qualified meanings | Preserve a complete list of bound atomic identities per Agenda object and test collision fixtures before rendering decisions. |
| H2A removal destroys auditability | Remove internals only from respondent DOM; retain canonical payload/provenance and internal tests. |
| Preview implies priority | Use approved boundary/framing; avoid priority vocabulary and visual severity signals; freeze the approved projection rule. |
| Pattern prose activates without predicates | Fail closed: no QERPAT identity, no Pattern rendering. |
| Existing tests institutionalize internal language | Replace current assertions for `CRR43-01`, MD labels and fallback prose with H2A no-leak and approved-language assertions. |
| Missing `jsonschema` masks conformance regressions | Add/recover a reproducible test dependency environment and require all 75 engine tests to execute before acceptance. |

## 13. Recommended first implementation stage

Begin with **Stage 1 — Direct and ES-4 authority projection and payload binding**, after Carlos confirms the finding-unit/convergence payload contract and approves the generated projection model.

Stage 1 should not change the visible UI, What Stands Out selection, Agenda order, QER predicates, scoring or report. Its acceptance gate is a complete stable-ID binding layer with exact language equality, preserved provenance and zero analytical drift. That creates one trustworthy presentation payload for the subsequent H2A rendering stages and avoids embedding approved prose in application components.

Pattern execution, What Stands Out selection and Detailed Report work must remain outside Stage 1.

## 14. Plan boundary

This artifact records inspection and an implementation sequence only. It does not approve a selection rule, create Pattern predicates, change analytical meaning, bind language, alter respondent UI or authorize Detailed Report work.

The plan's SHA-256 is reported externally after finalization because embedding it would change the hash.
