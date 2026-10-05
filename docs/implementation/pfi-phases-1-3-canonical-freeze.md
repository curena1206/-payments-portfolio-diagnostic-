# PFI Phases 1–3 Canonical Freeze

Status: canonical product baseline
Scope: approved Home, Assessment experience, and Illustrative Results only

The approved Phase 1–3 presentation is implemented by the tracked application source at commit lineage `8a45e16e70f565dc78879fc9bd7e6c7e843f8386` and its Phase 1–3 freeze commit.

Required assessment inputs are tracked at:

- `server/data/questions_43.json` — SHA-256 `27d2ef39df2ee0feed96f3ba3fbbc5d5e03517b37ecb621521c9b86413e4039b`
- `server/data/qa_fixture_responses.json` — SHA-256 `ec8bf99a0cbd20ad80f7ed609f8af90239db5427bebb7ef66e4ae8ed04f5cd8b`

The respondent language is the complete authoritative `PFI Respondent Language v0.7.4` corpus from `PFI_Respondent_Language_Freeze_v0.7.4.zip`. Carlos approval was explicitly recorded on October 5, 2026. The previously approved respondent-language corpus was v0.7.3; Carlos reviewed and explicitly approved the sole v0.7.3 to v0.7.4 respondent-facing change, MC3 L5. Historical v0.7.4 package metadata asserted approval, but direct approval of that final MC3 change was not recorded until October 5, 2026.

The respondent-facing practitioner language remains bound to the closed engine by construct ID and numeric state L0–L5. The closed engine's governed display baselines, propositions and inference ceilings remain unchanged; they are methodology authority rather than the respondent-facing presentation text.

The QA fixture is deterministic test source, not generated runtime state. Its bytes match the controlled fixture in `PFI_Phase_4_Corrected_End_to_End_v0.2.0.zip`; server tests replay its fixed 43-response map to verify stable scoring, persistence, and changed-response behavior. The respondent-language correction does not alter its response selections or analytical meaning. It contains no respondent identity, session, timestamp, or mutable database content.

The root `data/` directory and `*.sqlite3` remain ignored because they contain generated runtime/respondent state, not Phase 1–3 source authority.

## DEFERRED — DO NOT IMPLEMENT

- QER predicates, `relationship_states`, CRR43-17 integration, semantic registries, executive outputs, Patterns, Actual Results, What Stands Out selection, Examination Agenda changes, and Detailed Report/PDF work remain outside this freeze.
