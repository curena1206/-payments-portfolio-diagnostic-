export type NumericResponse = {
  state: "numeric";
  level: number;
  path?: "capability" | "intentional_choice";
};

export type StructuralNaResponse = { state: "structural_na" };
export type AssessmentResponse = NumericResponse | StructuralNaResponse;

export type QuestionOption = { value: number; text: string };

export type Question = {
  construct_id: string;
  construct_name: string;
  question: string;
  options: QuestionOption[];
  structural_na_allowed: boolean;
  intentional_choice_eligible: boolean;
  dimension_code: string;
  dimension_name: string;
};

export type Dimension = { code: string; name: string; construct_count: number };

export type Questionnaire = {
  version: string;
  dimensions: Dimension[];
  questions: Question[];
};

export type Assessment = {
  id: string;
  status: "in_progress" | "complete";
  responses: Record<string, AssessmentResponse>;
  version: number;
  createdAt: string;
  updatedAt: string;
  completedAt: string | null;
  completedCount: number;
};

export type Qes = {
  construct_id: string;
  dimension_code: string;
  response_state: "numeric" | "structural_na";
  level: number | null;
  path: "capability" | "intentional_choice" | null;
  anchor_text: string | null;
  inference_boundary: string;
};

export type Signal = {
  source: "ES-1S" | "ES-1U";
  construct_id: string;
  level: number;
};

export type Provenance = {
  source_family: string;
  source_id: string;
  route_id: string;
  level?: number;
  relationship_state?: string;
  constructs?: string[];
  output_ids?: string[];
};

export type ExecutiveOutput = {
  output_id: string;
  type: "Alignment" | "Disconnect" | "Higher-order Pattern";
  title: string;
  pfi_sees: string;
  executive_sees: string;
  examination_question: string;
  relationship_id: string;
  relationship_state: string;
  proposition_id?: string | null;
};

export type AtomicLanguageOutput = {
  output_id: string;
  family: "Direct" | "ES-4";
  title: string;
  explanation: string;
  examination_direction: string;
  protection_classification: "Section-level boundary." | "Bounded wording." | "Explicit item-level limitation.";
};

export type AgendaItem = {
  topic_id: string;
  topic_name: string;
  md_id: string;
  md_label: string;
  unresolved_determination: string;
  boundary_ceiling: string;
  provenance: Provenance[];
  executive_outputs?: ExecutiveOutput[];
  atomic_language_outputs?: AtomicLanguageOutput[];
};

export type QerEvaluation = {
  relationship_id: string;
  relationship_state: string;
  authorized_relational_object?: string;
  inference_boundary?: string;
  output_ids?: string[];
};

export type CanonicalResult = {
  assessment_id: string;
  completed_at: string;
  questionnaire_version: string;
  engine_version: "0.4.0";
  registry_version: string;
  engine_sha256: string;
  registry_sha256: string;
  dimension_results: Record<string, number>;
  published_dimension_results: Record<string, number>;
  composite_full_precision: number;
  published_result: number;
  classification: "Reactive" | "Developing" | "Established" | "Disciplined" | "Strategic";
  qes: Qes[];
  signals: Signal[];
  qer_evaluations: QerEvaluation[];
  active_es4: string[];
  examination_agenda: AgendaItem[];
  qer_executive_outputs?: ExecutiveOutput[];
  executive_output_authority?: { registry: string; version: string; sha256: string };
  direct_es4_language_authority?: {
    projection: string;
    version: string;
    sha256: string;
    source_sha256: { Direct: string; "ES-4": string };
  };
};

export type SessionState = {
  csrfToken: string;
  latestAssessment: Assessment | null;
};
