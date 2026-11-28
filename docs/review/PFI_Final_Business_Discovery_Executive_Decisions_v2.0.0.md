# PFI — Final Business Discovery Executive Decisions v2.0.0

**Status:** FOUNDER DECISIONS RECONCILED — NOT IMPLEMENTED  
**Date:** 2026-11-28

## Final result

The approved inventory contains exactly **50 business discoveries**:

- 43 construct-owned discoveries;
- four independent QER cross-functional discoveries; and
- three independent ES-4 discoveries.

All 126 analytical identities remain governed and traceable. Analytical qualification and respondent discovery activation remain separate. This document records content and mapping decisions only; it does not authorize runtime, language or presentation changes.

## Reconciliation counts

| Analytical family | Identities | Final treatment |
|---|---:|---|
| Direct | 43 | Each independently activates its construct-owned discovery |
| QER Disconnect | 52 | Four independent discovery decisions; directional enrichment for eligible remainder; one duplicate-provenance treatment; four withheld |
| ES-4 | 10 | Three independent discoveries; seven independent activations of approved existing discoveries |
| QER Alignment | 21 | Internal analytical state only |
| **Total** | **126** | — |

## Nine approved QER cross-functional decisions

| Decision | Final disposition | Approved destination/role |
|---|---|---|
| BD-XD-01 — Client evidence and recurring portfolio decisions | B — Enrich | QERO-03-D02 enriches `BD-GMC-03` because GM3 is the low-state constituent. The reverse output remains withheld. |
| BD-XD-02 — Decision authority, escalation and review | B — Enrich | D02→`BD-GMC-01`; D03→`BD-GMC-03`; D04→`BD-GMC-02`, following the exact low-state direction. |
| BD-XD-03 — Regulatory obligations, payment changes and operating controls | A — Independent | `BD-XD-03`, activated by QERO-06-D02/D03/D04. |
| BD-XD-04 — Payment routing economics | A — Independent | `BD-XD-04`, activated by QERO-11-D02/D03 and independently by E4-08. Operating cost is included only where qualified. |
| BD-XD-05 — Capability lifecycle decisions and change governance | B — Enrich | D02→`BD-GMC-04`; D03→`BD-PFSR-02`. |
| BD-XD-06 — Operating/resilience evidence and escalation | B — Enrich | D02/D03→`BD-GMC-02`; D04→both `BD-PEAR-02` and `BD-PEAR-07`, reflecting its two low-state constituents. |
| BD-XD-07 — Growth targeting and acquisition outcomes | A — Independent | `BD-XD-07`, activated by QERO-20-D02. |
| BD-XD-08 — Growth priorities, investment and delivery capacity | A — Independent | `BD-XD-08`, activated by QERO-21-D02/D03 and independently by E4-10. |
| BD-XD-09 — Payment-data value and management decisions | B — Enrich | D02→`BD-GMC-03`; D03→`BD-PEAR-03`. |

### Approved independent QER discovery boundaries

**BD-XD-03** examines whether implemented payment changes and associated controls address the underlying regulatory obligation. It preserves interpretation, change evaluation and control verification as distinct practices. It does not imply that every obligation requires technology change or that a compliance failure exists.

**BD-XD-04** examines whether routing decisions reflect the qualified clearing/settlement and balance-sheet trade-offs. Operating cost enters only when supported. It does not conclude that a route is uneconomic.

**BD-XD-07** examines whether acquisition qualification, conversion and outcomes inform growth priorities and resource allocation. Pipeline management remains distinct from judging the targeting strategy.

**BD-XD-08** examines whether priorities, investment commitments and delivery capacity are consistent with the overall growth plan. An individual investment decision remains distinct from feasibility and sequencing of the portfolio.

## Ten approved ES-4 decisions

| ES-4 | Final option | Respondent destination | Activation role |
|---|---|---|---|
| E4-01 | B | `BD-PFSR-01` | Independently activates strategic capability-role discovery from exact CP1/CP2/NS1 L2 evidence |
| E4-02 | A | `BD-ES4-02` | Independent discovery: Client adoption and commercial utilization |
| E4-03 | B | `BD-GMC-03` | Independently activates portfolio decision-review discovery |
| E4-04 | B | `BD-RM-03` | Independently activates revenue dependency/sensitivity discovery |
| E4-05 | B | `BD-RM-05` | Independently activates pricing/revenue-realization discovery |
| E4-06 | A | `BD-ES4-06` | Independent discovery: Strategic capability decisions and implementation economics |
| E4-07 | A | `BD-ES4-07` | Independent discovery: Combined operational risk exposure |
| E4-08 | B | `BD-XD-04` | Independently activates payment routing economics |
| E4-09 | B | `BD-MCE-05` | Independently activates margin information in decisions |
| E4-10 | B | `BD-XD-08` | Independently activates growth priorities/investment/capacity |

Option B is an independent activation path, not mere enrichment. No Direct or QER trigger is required. The interpretation must reflect the exact Level-2 evidence and may not reuse L0/L1 Direct prose.

### Independent ES-4 discovery boundaries

**BD-ES4-02 — Client adoption and commercial utilization** uses exact CP4/CP5/CG6 L2 evidence to examine commercial utilization after commitment and enablement. It remains distinct from measuring activity, identifying friction and managing onboarding. It does not infer low adoption or friction-caused utilization.

**BD-ES4-06 — Strategic capability decisions and implementation economics** uses exact NS2/GM4 L2 evidence to examine whether detailed implementation evidence should change the original strategic choice. It does not infer higher costs, a poor original decision or failure to reconsider.

**BD-ES4-07 — Combined operational risk exposure** uses exact PE4/PE7/GM2 L2 evidence. PE4 cannot be substituted with PE2. It examines control, dependency, recovery and escalation evidence together without asserting accumulating exposure, ineffective controls or likely disruption.

## Targeted mapping corrections completed

1. **QERO-01-D04:** now enriches `BD-CPV-01` only. The unintended NS1 destination was removed.
2. **QERO-02-D04:** high CG6 evidence enriches the two low-state discoveries `BD-CPV-04` and `BD-CPV-05`; it is not assigned to CG6 as though migration were low.
3. **QERO-18-D04:** high GM2 evidence enriches both low PE2 and low PE7 discoveries.
4. **QERO-19-D04:** high CG6 evidence enriches low PE5 and low CP4 discoveries.
5. **Exact duplicate:** QERO-02-D02 and QERO-19-D03 both retain provenance and support `BD-CG-06` once.
6. **Withheld/Alignment consistency:** the four withheld outputs and all 21 Alignments have empty respondent discovery destinations.
7. **ES-4 destinations:** all ten match the founder-approved A/B decisions and can activate without Direct/QER qualification.

## E4-06 and E4-07 versus related QER decisions

No disposition conflict remains and no additional founder decision is required.

- **E4-06** requires `NS2=L2 AND GM4=L2` and supports the new implementation-economics consideration. QERO-16-D02/D03 require a high/low asymmetry. They enrich the actual low-state discovery and do not establish the E4-06 question of whether detailed implementation evidence should cause reconsideration of the original strategic choice.
- **E4-07** requires `PE4=L2 AND PE7=L2 AND GM2=L2`, specifically operating-control evidence. QERO-18 uses PE2/PE7/GM2 and tests directional operating/resilience evidence relative to escalation. It does not independently support the combined-control-exposure discovery and remains directional enrichment.

Shared constituent questions therefore do not override the approved QER B dispositions.

## All-Level-2 expected behavior

Subject to existing applicability and Intentional Choice rules, an all-numeric-Level-2 assessment qualifies all ten ES-4 configurations and independently activates these ten destinations:

1. `BD-PFSR-01`
2. `BD-ES4-02`
3. `BD-GMC-03`
4. `BD-RM-03`
5. `BD-RM-05`
6. `BD-ES4-06`
7. `BD-ES4-07`
8. `BD-XD-04`
9. `BD-MCE-05`
10. `BD-XD-08`

No Direct L0/L1 interpretation is authorized for those activations.

## Preserved governance

- All 43 questions, answer anchors, dimension weights, scoring and classifications remain unchanged.
- All Direct, QER and ES-4 predicates and stable identities remain unchanged.
- All 21 QER Alignments remain analytical-only.
- `QERO-03-D03`, `QERO-17-D02`, `QERO-17-D05` and `QERO-17-D08` remain withheld.
- Previously approved executive wording is not changed.
- No presentation grouping, ranking, selection, UI or PDF decision is made.

## Remaining decisions

There is no unresolved mapping conflict within the 19 founder-approved QER and ES-4 decisions. Future work remains implementation and final executive-language binding under separate authorization.
