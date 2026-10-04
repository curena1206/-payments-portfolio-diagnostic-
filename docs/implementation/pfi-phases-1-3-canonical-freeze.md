# PFI Phases 1–3 Canonical Freeze

Status: canonical product baseline
Scope: approved Home, Assessment experience, and Illustrative Results only

The approved Phase 1–3 presentation is implemented by the tracked application source at commit lineage `8a45e16e70f565dc78879fc9bd7e6c7e843f8386` and its Phase 1–3 freeze commit.

Required assessment inputs are tracked at:

- `server/data/questions_43.json` — SHA-256 `7faa29b19df18c21cd9d5d42f63872945a38118977288144a7f94cf75eff4626`
- `server/data/qa_fixture_responses.json` — SHA-256 `ec8bf99a0cbd20ad80f7ed609f8af90239db5427bebb7ef66e4ae8ed04f5cd8b`

The QA fixture is deterministic test source, not generated runtime state. Its bytes match the controlled fixture in `PFI_Phase_4_Corrected_End_to_End_v0.2.0.zip`; server tests replay its fixed 43-response map to verify stable scoring, persistence, and changed-response behavior. It contains no respondent identity, session, timestamp, or mutable database content.

The root `data/` directory and `*.sqlite3` remain ignored because they contain generated runtime/respondent state, not Phase 1–3 source authority.

## DEFERRED — DO NOT IMPLEMENT

- The later frozen v0.7.4 respondent-language corpus differs from the currently approved Assessment corpus. No wording was changed during this freeze. Reconciliation requires separate Carlos review and authorization.
- QER predicates, `relationship_states`, CRR43-17 integration, semantic registries, executive outputs, Patterns, Actual Results, What Stands Out selection, Examination Agenda changes, and Detailed Report/PDF work remain outside this freeze.
