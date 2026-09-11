import type {
  Assessment,
  AssessmentResponse,
  CanonicalResult,
  Questionnaire,
  SessionState,
} from "./types";

const API_ROOT = "/pfi/api";
let csrfToken = "";

export class ApiError extends Error {
  constructor(
    message: string,
    readonly status: number,
    readonly code: string,
  ) {
    super(message);
  }
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_ROOT}${path}`, {
    credentials: "same-origin",
    ...init,
    headers: {
      ...(init?.body ? { "Content-Type": "application/json" } : {}),
      ...(csrfToken ? { "X-PFI-CSRF": csrfToken } : {}),
      ...init?.headers,
    },
  });
  const payload = (await response.json()) as T & {
    error?: { code?: string; message?: string };
  };
  if (!response.ok) {
    throw new ApiError(
      payload.error?.message ?? "The request could not be completed.",
      response.status,
      payload.error?.code ?? "request_failed",
    );
  }
  return payload;
}

export async function initializeSession(): Promise<SessionState> {
  const session = await request<SessionState>("/session");
  csrfToken = session.csrfToken;
  return session;
}

export function loadQuestionnaire(): Promise<Questionnaire> {
  return request<Questionnaire>("/questionnaire");
}

export function createAssessment(): Promise<Assessment> {
  return request<Assessment>("/assessments", { method: "POST", body: "{}" });
}

export function loadAssessment(id: string): Promise<Assessment> {
  return request<Assessment>(`/assessments/${encodeURIComponent(id)}`);
}

export function saveResponse(
  assessmentId: string,
  constructId: string,
  response: AssessmentResponse,
  version: number,
): Promise<Assessment> {
  return request<Assessment>(
    `/assessments/${encodeURIComponent(assessmentId)}/responses/${encodeURIComponent(constructId)}`,
    { method: "PUT", body: JSON.stringify({ response, version }) },
  );
}

export function submitAssessment(assessmentId: string, version: number): Promise<CanonicalResult> {
  return request<CanonicalResult>(`/assessments/${encodeURIComponent(assessmentId)}/submit`, {
    method: "POST",
    body: JSON.stringify({ version }),
  });
}

export function loadResult(id: string): Promise<CanonicalResult> {
  return request<CanonicalResult>(`/results/${encodeURIComponent(id)}`);
}

export function reportUrl(id: string): string {
  return `${API_ROOT}/results/${encodeURIComponent(id)}/report.pdf`;
}
