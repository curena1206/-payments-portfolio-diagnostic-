# PFI — Business Relationship Decisions and Dimension Roadmap v1.0.0

**Status:** REVIEW AND PLANNING ONLY — NOT IMPLEMENTED  
**Date:** 2026-11-26  
**Coverage:** 23 relationships and 52 Disconnect findings

## Executive conclusions

The 52 Disconnect findings are not one homogeneous class. Their value comes from distinct payments mechanisms: conversion of signed clients into transaction activity, translation of pricing into billing, movement of operating signals into decision authority, connection of routing to liquidity and cost, and use of growth evidence in capacity decisions. The previous technical inventory was correct, but its family-level reasoning obscured these differences.

After substantive review, 47 findings remain valid relationships with communication deficiencies, one has diagnostic value established, three remain conditional, and one remains under analytical review. The three findings previously classified limited incremental value—QERO-07-D01, QERO-07-D02 and QERO-23-D03—are upgraded because the established companion practice supplies a specific evidence base or decision forum that changes the management question.

QERO-03-D03 remains the principal analytical exception. The three high-NS3 directions remain conditional because the existing answer does not identify the selected strategic posture. Answer-specific feedback is recommended only where L0 versus L1 materially changes the business check or potential decision, not merely because wording differs.

## Revised disposition counts

| Disposition | Count |
|---|---:|
| Diagnostic value established | 1 |
| Valid relationship or observation — communication deficient | 47 |
| Conditional diagnostic value | 3 |
| Limited incremental value | 0 |
| Analytical basis requires review | 1 |
| **Total** | **52** |

## Changes from v2.0.0

| Identity | Previous | Revised | Reason |
|---|---|---|---|
| QERO-07-D01 | LIMITED INCREMENTAL VALUE | VALID RELATIONSHIP OR OBSERVATION — COMMUNICATION DEFICIENT | Established companion evidence creates a specific decision use beyond the low-side Direct finding. |
| QERO-07-D02 | LIMITED INCREMENTAL VALUE | VALID RELATIONSHIP OR OBSERVATION — COMMUNICATION DEFICIENT | Established companion evidence creates a specific decision use beyond the low-side Direct finding. |
| QERO-23-D03 | LIMITED INCREMENTAL VALUE | VALID RELATIONSHIP OR OBSERVATION — COMMUNICATION DEFICIENT | Established companion evidence creates a specific decision use beyond the low-side Direct finding. |

All other primary dispositions remain unchanged after substantive challenge. This is not passive carry-forward: the detailed report records the payments mechanism, incremental value and management action for each.

## Answer-specific feedback decisions

| Requirement | Count | Meaning |
|---|---:|---|
| Answer-specific feedback warrants consideration | 17 | L0 versus L1 changes what management must verify or the potential decision. |
| Fixed output with limitations | 31 | Branches differ, but bounded wording can support the same business conversation. |
| Additional context required | 3 | Strategic posture is required for useful interpretation. |
| Analytical review required | 1 | Construct overlap must be resolved first. |

## Material exceptions and overlaps

1. **QERO-03-D03:** distinguish scope difference, conflicting self-report and genuine practice disconnect before respondent presentation.
2. **QERO-17-D02/D05/D08:** determine the actual observe/prepare/experiment/partner/invest/decline posture before readiness feedback can be consistently useful.
3. **CRR43-02 and CRR43-19:** share adoption/migration evidence but preserve friction versus access-fit meanings.
4. **CRR43-03, CRR43-05 and CRR43-23:** share portfolio-review evidence but require distinct client, risk/authority and payment-data interpretations.
5. **CRR43-08/10/14/15:** may lead to the same economic records; future language must state the distinct bridge rather than repeat “examine economics.”

## Authoritative dimensions and membership

- **Client & Proposition Value (`CPV`):** CP1, CP2, CP3, CP4, CP5, CP6.
- **Governance & Management Control (`GMC`):** GM1, GM2, GM3, GM4, GM5.
- **Revenue & Monetization (`RM`):** RM1, RM2, RM3, RM4, RM5, RM6.
- **Payment Portfolio & Strategic Readiness (`PFSR`):** NS1, NS2, NS3.
- **Payment Execution, Access & Resilience (`PEAR`):** PE1, PE2, PE3, PE4, PE5, PE6, PE7.
- **Balance Sheet & Liquidity Economics (`BSLE`):** BL1, BL2, BL3, BL4, BL5.
- **Margin & Cost Economics (`MCE`):** MC1, MC2, MC3, MC4, MC5.
- **Commercialization & Growth (`CG`):** CG1, CG2, CG3, CG4, CG5, CG6.

## Relationship-to-dimension map

| Relationship | Constructs | Dimension scope | Type | Current destination |
|---|---|---|---|---|
| CRR43-01 — Client Needs, Proposition Fit & Portfolio Positioning | CP1, CP2, NS1 | Client & Proposition Value, Payment Portfolio & Strategic Readiness | Cross-dimensional | ET43-01/MD43-002, ET43-01/MD43-003 |
| CRR43-02 — Client Adoption, Friction & Migration Enablement | CP4, CP5, CG6 | Client & Proposition Value, Commercialization & Growth | Cross-dimensional | ET43-03/MD43-007 |
| CRR43-03 — Client Evidence & Portfolio Decision Use | CP6, GM3 | Client & Proposition Value, Governance & Management Control | Cross-dimensional | ET43-04/MD43-009 |
| CRR43-04 — Client Value & Franchise Economics Trade-Off | CP3, RM2, MC5 | Client & Proposition Value, Revenue & Monetization, Margin & Cost Economics | Cross-dimensional | ET43-02/MD43-004, ET43-02/MD43-005 |
| CRR43-05 — Decision Authority, Risk Escalation & Portfolio Review | GM1, GM2, GM3 | Governance & Management Control | Within GMC | ET43-05/MD43-012, ET43-05/MD43-013 |
| CRR43-06 — Change Governance, Obligation Translation & Run-State Controls | GM4, GM5, PE4 | Governance & Management Control, Payment Execution, Access & Resilience | Cross-dimensional | ET43-06/MD43-014, ET43-06/MD43-015, ET43-06/MD43-016 |
| CRR43-07 — Revenue Drivers, Dependency & Sensitivity | RM1, RM3 | Revenue & Monetization | Within RM | ET43-07/MD43-017, ET43-07/MD43-018 |
| CRR43-08 — Pricing Intent & Revenue Realization | RM2, RM5 | Revenue & Monetization | Within RM | ET43-08/MD43-019, ET43-08/MD43-020 |
| CRR43-09 — Monetization Depth & Revenue-Model Adaptability | RM4, RM6 | Revenue & Monetization | Within RM | ET43-09/MD43-021, ET43-09/MD43-022 |
| CRR43-10 — Revenue Visibility & Integrated Margin Drivers | RM1, RM5, MC1 | Revenue & Monetization, Margin & Cost Economics | Cross-dimensional | ET43-10/MD43-023 |
| CRR43-11 — Clearing/Routing Architecture, Resource Consumption & Cost-to-Serve | PE6, BL3, MC2 | Payment Execution, Access & Resilience, Balance Sheet & Liquidity Economics, Margin & Cost Economics | Cross-dimensional | ET43-13/MD43-031, ET43-18/MD43-042, ET43-18/MD43-043 |
| CRR43-12 — Payment-Associated Balances, Funding Value & Decision Use | BL1, BL2, BL4 | Balance Sheet & Liquidity Economics | Within BSLE | ET43-16/MD43-037, ET43-16/MD43-038, ET43-16/MD43-039 |
| CRR43-13 — Balance-Sheet Resource Economics & Business-Model Dependence | BL3, BL5 | Balance Sheet & Liquidity Economics | Within BSLE | ET43-17/MD43-040, ET43-17/MD43-041 |
| CRR43-14 — Margin Drivers, Dispersion & Economic Decision Use | MC1, MC3, MC5 | Margin & Cost Economics | Within MCE | ET43-19/MD43-044, ET43-19/MD43-045 |
| CRR43-15 — Cost-to-Serve, Cost Sensitivity & Economic Decision Use | MC2, MC4, MC5 | Margin & Cost Economics | Within MCE | ET43-20/MD43-046, ET43-20/MD43-047, ET43-20/MD43-048 |
| CRR43-16 — Capability Lifecycle Decisions & Change Governance | NS2, GM4 | Payment Portfolio & Strategic Readiness, Governance & Management Control | Cross-dimensional | ET43-11/MD43-025, ET43-11/MD43-026 |
| CRR43-17 — Emerging-Model Optionality & Readiness | NS3, PE1, RM6, GM4 | Payment Portfolio & Strategic Readiness, Payment Execution, Access & Resilience, Revenue & Monetization, Governance & Management Control | Cross-dimensional | ET43-12/MD43-027, ET43-12/MD43-028 |
| CRR43-18 — Operating/Resilience Evidence & Risk Escalation | PE2, PE7, GM2 | Payment Execution, Access & Resilience, Governance & Management Control | Cross-dimensional | ET43-15/MD43-034, ET43-15/MD43-035, ET43-15/MD43-036 |
| CRR43-19 — Access Fit, Adoption Visibility & Migration Enablement | PE5, CP4, CG6 | Payment Execution, Access & Resilience, Client & Proposition Value, Commercialization & Growth | Cross-dimensional | ET43-03/MD43-008, ET43-13/MD43-030 |
| CRR43-20 — Growth Opportunity Targeting & Acquisition Conversion | CG1, CG2 | Commercialization & Growth | Within CG | ET43-21/MD43-049, ET43-21/MD43-050 |
| CRR43-21 — Growth Priorities, Investment & Execution Capacity | CG1, CG3, CG5 | Commercialization & Growth | Within CG | ET43-22/MD43-051, ET43-22/MD43-052 |
| CRR43-22 — Existing-Client Expansion & Payment-Inherent Monetization | CG4, RM4 | Commercialization & Growth, Revenue & Monetization | Cross-dimensional | ET43-23/MD43-053, ET43-23/MD43-054 |
| CRR43-23 — Payment Data & Message Value -> Management Review & Decision Use | PE3, GM3 | Payment Execution, Access & Resilience, Governance & Management Control | Cross-dimensional | ET43-24/MD43-055, ET43-24/MD43-056 |

## Recommended dimension-by-dimension refinement sequence

Use one relationship authority record per stable QERO identity. Assign a primary dimension only for workflow ownership; cross-dimensional views must reference that same record rather than create another interpretation.

### 1. Client & Proposition Value (`CPV`)

- Primary relationship set: CRR43-01, CRR43-02, CRR43-03, CRR43-04.
- Review the exact respondent branches and business decision in the detailed report before changing language.
- For cross-dimensional relationships, invite the adjacent-dimension owner to approve the same identity; do not create a second title, implication or examination question.
- Preserve Topic/MD routing and convergence; dimension work changes no analytical identity or destination.

### 2. Governance & Management Control (`GMC`)

- Primary relationship set: CRR43-05, CRR43-06.
- Review the exact respondent branches and business decision in the detailed report before changing language.
- For cross-dimensional relationships, invite the adjacent-dimension owner to approve the same identity; do not create a second title, implication or examination question.
- Preserve Topic/MD routing and convergence; dimension work changes no analytical identity or destination.

### 3. Revenue & Monetization (`RM`)

- Primary relationship set: CRR43-07, CRR43-08, CRR43-09, CRR43-10.
- Review the exact respondent branches and business decision in the detailed report before changing language.
- For cross-dimensional relationships, invite the adjacent-dimension owner to approve the same identity; do not create a second title, implication or examination question.
- Preserve Topic/MD routing and convergence; dimension work changes no analytical identity or destination.

### 4. Payment Portfolio & Strategic Readiness (`PFSR`)

- Primary relationship set: CRR43-16, CRR43-17.
- Review the exact respondent branches and business decision in the detailed report before changing language.
- For cross-dimensional relationships, invite the adjacent-dimension owner to approve the same identity; do not create a second title, implication or examination question.
- Preserve Topic/MD routing and convergence; dimension work changes no analytical identity or destination.

### 5. Payment Execution, Access & Resilience (`PEAR`)

- Primary relationship set: CRR43-11, CRR43-18, CRR43-19, CRR43-23.
- Review the exact respondent branches and business decision in the detailed report before changing language.
- For cross-dimensional relationships, invite the adjacent-dimension owner to approve the same identity; do not create a second title, implication or examination question.
- Preserve Topic/MD routing and convergence; dimension work changes no analytical identity or destination.

### 6. Balance Sheet & Liquidity Economics (`BSLE`)

- Primary relationship set: CRR43-12, CRR43-13.
- Review the exact respondent branches and business decision in the detailed report before changing language.
- For cross-dimensional relationships, invite the adjacent-dimension owner to approve the same identity; do not create a second title, implication or examination question.
- Preserve Topic/MD routing and convergence; dimension work changes no analytical identity or destination.

### 7. Margin & Cost Economics (`MCE`)

- Primary relationship set: CRR43-14, CRR43-15.
- Review the exact respondent branches and business decision in the detailed report before changing language.
- For cross-dimensional relationships, invite the adjacent-dimension owner to approve the same identity; do not create a second title, implication or examination question.
- Preserve Topic/MD routing and convergence; dimension work changes no analytical identity or destination.

### 8. Commercialization & Growth (`CG`)

- Primary relationship set: CRR43-20, CRR43-21, CRR43-22.
- Review the exact respondent branches and business decision in the detailed report before changing language.
- For cross-dimensional relationships, invite the adjacent-dimension owner to approve the same identity; do not create a second title, implication or examination question.
- Preserve Topic/MD routing and convergence; dimension work changes no analytical identity or destination.

## Decisions requiring product-owner approval

1. Approve governance review of QERO-03-D03 before refinement.
2. Decide whether to collect or expose NS3 posture context for the three high-NS3 directions.
3. Approve the reduced answer-specific set based on changed management action, with bounded fixed wording for the remaining branches.
4. Confirm upgrades of QERO-07-D01, QERO-07-D02 and QERO-23-D03 from limited incremental value.
5. Approve the primary-dimension workflow ownership map while retaining cross-dimensional identity and routing.
6. Decide how product acceptance will test whether revised language explains why each finding appeared without creating ranking or suppression policy.

## Source verification

| Source | SHA-256 |
|---|---|
| `/Users/carlosurena/Downloads/PFI_Comprehensive_Diagnostic_Value_Executive_Report_v2.0.0.md` | `2586a6db14919a764570291704242f18a63a01eaffd9a776386b972329e4f376` |
| `/Users/carlosurena/Downloads/PFI_Comprehensive_Diagnostic_Value_Validation_v2.0.0.md` | `9557fe58c7f7a08c12648da1a2a5866b85d68a880e2696507f14a13cad211585` |
| `/Users/carlosurena/Downloads/PFI_Diagnostic_Value_Decision_Register_v2.0.0.csv` | `8dc4454b000a354d7bd1221369eb6a1ac2f4dfb2c22cdb5d8e5292368d8f2c1e` |
| `/Users/carlosurena/Downloads/PFI_Diagnostic_Value_and_Management_Utility_Validation_v1.0.0.md` | `2767556c30d188c90147263299fe8a3381e48ef911572d23a93c056f2bc76103` |
| `/Users/carlosurena/Downloads/PFI_Actual_Results_Executive_Language_Refinement_v0.2.0.md` | `dbb06ea3fe13b1ef286c71a2086aba702e0c3033c01712189dc6bbb7d055796c` |
| `/Users/carlosurena/Documents/Codex/Career-OS/initiatives/payments-franchise-index/server/data/questions_43.json` | `27d2ef39df2ee0feed96f3ba3fbbc5d5e03517b37ecb621521c9b86413e4039b` |
| `/Users/carlosurena/Documents/Codex/Career-OS/initiatives/payments-franchise-index/server/closed_engine/pfi_registry_v1.1.1.json` | `3df9f1bb3e59b5863a295939cb4356eafa829c9b32bd95bc8900274a2b4caa56` |
| `/Users/carlosurena/Documents/Codex/Career-OS/initiatives/payments-franchise-index/server/qer.py` | `5eff8ac2a4aa4741353d1c8a19711aa5c037ccf76632c23780a354244c4287ad` |
| `/Users/carlosurena/Documents/Codex/Career-OS/initiatives/payments-franchise-index/server/governance/PFI_Executive_Output_Binding_Registry_v1.0.0.json` | `29b9872b8f8e297ef4680a48f04e301982c0e33ef1c7862e8fe44d769627c830` |
