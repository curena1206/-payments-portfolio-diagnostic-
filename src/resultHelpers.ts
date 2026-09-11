import type { AgendaItem, CanonicalResult, Dimension, Qes, Question } from "./types";

export function questionMap(questions: Question[]): Map<string, Question> {
  return new Map(questions.map((question) => [question.construct_id, question]));
}

export function dimensionQuestions(questions: Question[], code: string): Question[] {
  return questions.filter((question) => question.dimension_code === code);
}

export function qesForDimension(result: CanonicalResult, questions: Question[], code: string): Qes[] {
  const ids = new Set(dimensionQuestions(questions, code).map((question) => question.construct_id));
  return result.qes.filter((item) => ids.has(item.construct_id));
}

export function agendaForDimension(result: CanonicalResult, questions: Question[], code: string): AgendaItem[] {
  const ids = new Set(dimensionQuestions(questions, code).map((question) => question.construct_id));
  return result.examination_agenda.filter((item) =>
    item.provenance.some((source) =>
      source.constructs?.some((construct) => ids.has(construct)) || ids.has(source.source_id),
    ),
  );
}

export function firstIncompleteIndex(questions: Question[], responses: Record<string, unknown>): number {
  const index = questions.findIndex((question) => !(question.construct_id in responses));
  return index === -1 ? questions.length - 1 : index;
}

export function dimensionByCode(dimensions: Dimension[], code: string): Dimension | undefined {
  return dimensions.find((dimension) => dimension.code === code);
}

export function sourceSummary(item: AgendaItem): string {
  const sources = item.provenance.map((source) => source.source_id);
  return [...new Set(sources)].join(", ");
}
