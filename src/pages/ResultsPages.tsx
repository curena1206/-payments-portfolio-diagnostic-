import { Link, useParams } from "react-router-dom";
import { EmptyEvidence, ErrorPanel, Loading, PageIntro, Profile, ResultNav } from "../components";
import { useQuestionnaire, useResult } from "../hooks";
import { agendaForDimension, dimensionByCode, qesForDimension, questionMap, sourceSummary } from "../resultHelpers";
import { reportUrl } from "../api";
import type { AgendaItem, CanonicalResult, Questionnaire } from "../types";

function ResultLoader({ children }: { children: (result: CanonicalResult, questionnaire: Questionnaire) => React.ReactNode }) {
  const { assessmentId } = useParams();
  const result = useResult(assessmentId);
  const questionnaire = useQuestionnaire();
  if (result.status === "loading" || questionnaire.status === "loading") return <Loading label="Preparing your result…" />;
  if (result.status === "error") return <ErrorPanel message={result.message} />;
  if (questionnaire.status === "error") return <ErrorPanel message={questionnaire.message} />;
  return <>{children(result.value, questionnaire.value)}</>;
}

export function ResultsPage() {
  return <ResultLoader>{(result, questionnaire) => <div className="results-page">
    <ResultNav id={result.assessment_id} />
    <section className="result-hero"><div><p className="eyebrow">Payments Franchise Index</p><h1>Your portfolio result</h1><p className="lede">A connected view of current evidence across the payments franchise.</p></div><div className="score"><strong>{result.published_result}</strong><span>Standard PFI Composite</span><em>{result.classification}</em></div></section>
    <section className="result-section profile-section"><div className="section-heading"><div><p className="eyebrow">Portfolio profile</p><h2>Eight dimensions. One connected view.</h2></div><p>Dimension results are shown on a 0–100 scale. Select any dimension to inspect the governed response evidence.</p></div><Profile result={result} dimensions={questionnaire.dimensions} /></section>
    <section className="result-section"><div className="section-heading"><div><p className="eyebrow">Signals</p><h2>Evidence points worth carrying forward.</h2></div><p>Signals identify where the governed response pattern routes attention. They are not diagnoses, priorities or recommendations.</p></div>{result.signals.length ? <div className="signal-grid">{result.signals.map((signal) => { const question = questionnaire.questions.find((item) => item.construct_id === signal.construct_id)!; return <Link key={`${signal.source}-${signal.construct_id}`} to={`/results/${result.assessment_id}/dimensions/${question.dimension_code}`}><span>{signal.construct_id}</span><h3>{question.construct_name}</h3><p>{signal.source} · Level {signal.level} · {question.dimension_name}</p></Link>; })}</div> : <EmptyEvidence>No qualifying construct-level Signals were generated from this response set.</EmptyEvidence>}</section>
    <section className="result-section agenda-preview"><div><p className="eyebrow">Examination Agenda</p><h2>{result.examination_agenda.length} unresolved {result.examination_agenda.length === 1 ? "determination" : "determinations"} to examine.</h2><p>The agenda consolidates direct, relational and approved cross-construct evidence without assigning priority or prescribing action.</p><Link className="button primary" to={`/results/${result.assessment_id}/agenda`}>Open the complete agenda</Link></div><div>{result.examination_agenda.slice(0, 4).map((item) => <article key={item.md_id}><span>{item.md_id}</span><h3>{item.md_label}</h3><p>{item.topic_name}</p></article>)}</div></section>
    <section className="result-section principle"><p>PFI identifies where to look; deeper examination determines what, if anything, should change.</p></section>
  </div>}</ResultLoader>;
}

export function DimensionPage() {
  const { dimensionCode } = useParams();
  return <ResultLoader>{(result, questionnaire) => {
    const dimension = dimensionByCode(questionnaire.dimensions, dimensionCode ?? "");
    if (!dimension) return <ErrorPanel message="That dimension is not part of this result." />;
    const items = qesForDimension(result, questionnaire.questions, dimension.code);
    const questions = questionMap(questionnaire.questions);
    const signals = new Set(result.signals.map((signal) => signal.construct_id));
    const agenda = agendaForDimension(result, questionnaire.questions, dimension.code);
    return <div className="detail-page"><ResultNav id={result.assessment_id} /><Link className="back-link" to={`/results/${result.assessment_id}`}>← Portfolio overview</Link><PageIntro eyebrow="Dimension drill-down" title={dimension.name}><p>Response evidence and examination routes for this dimension.</p></PageIntro>
      <div className="dimension-score"><strong>{result.published_dimension_results[dimension.code]}</strong><span>Dimension Result / 100</span></div>
      <section className="result-section"><div className="section-heading"><div><p className="eyebrow">Governed response evidence</p><h2>What the assessment recorded.</h2></div><p>These statements preserve the selected evidence and its inference boundary. They do not establish a diagnosis.</p></div><div className="evidence-list">{items.map((item, index) => { const question = questions.get(item.construct_id)!; return <article key={item.construct_id}><div className="evidence-meta"><span>{String(index + 1).padStart(2, "0")}</span><span>{item.construct_id}</span>{signals.has(item.construct_id) && <strong>Signal</strong>}{item.response_state === "structural_na" && <strong>Structural N/A</strong>}{item.path === "intentional_choice" && <strong>Intentional Choice</strong>}</div><h3>{question.construct_name}</h3><p className="question-text">{question.question}</p><blockquote>{item.anchor_text ?? "Confirmed structurally not applicable."}</blockquote><details><summary>Inference boundary</summary><p>{item.inference_boundary}</p></details></article>; })}</div></section>
      <section className="result-section"><div className="section-heading"><div><p className="eyebrow">Connected examination</p><h2>Agenda items supported by this evidence.</h2></div></div>{agenda.length ? <AgendaList items={agenda} /> : <EmptyEvidence>No examination-agenda item is routed from this dimension’s current evidence.</EmptyEvidence>}</section>
    </div>;
  }}</ResultLoader>;
}

function AgendaList({ items }: { items: AgendaItem[] }) {
  return <div className="agenda-list">{items.map((item) => <article key={item.md_id}><div className="agenda-id"><span>{item.topic_id}</span><strong>{item.md_id}</strong></div><div><p className="topic-name">{item.topic_name}</p><h3>{item.md_label}</h3><p>{item.unresolved_determination}</p><details><summary>Boundary and provenance</summary><p><strong>Boundary ceiling:</strong> {item.boundary_ceiling}</p><p><strong>Routed from:</strong> {sourceSummary(item)}</p></details></div></article>)}</div>;
}

export function AgendaPage() {
  return <ResultLoader>{(result) => <div className="detail-page"><ResultNav id={result.assessment_id} /><Link className="back-link" to={`/results/${result.assessment_id}`}>← Portfolio overview</Link><PageIntro eyebrow="Examination Agenda" title="Questions for deeper examination"><p>Atomic unresolved determinations generated from the governed evidence routes. Their order is structural, not a priority ranking.</p></PageIntro>{result.examination_agenda.length ? <AgendaList items={result.examination_agenda} /> : <EmptyEvidence>No examination-agenda items were generated from this response set.</EmptyEvidence>}</div>}</ResultLoader>;
}

export function ReportPage() {
  return <ResultLoader>{(result, questionnaire) => <div className="detail-page"><ResultNav id={result.assessment_id} /><Link className="back-link" to={`/results/${result.assessment_id}`}>← Portfolio overview</Link><PageIntro eyebrow="Detailed report" title="The same result, ready to carry forward"><p>The PDF is generated from this assessment’s stored canonical result—the same object that powers the interactive Web Results.</p></PageIntro><section className="report-card"><div><p className="eyebrow">PFI detailed report</p><h2>{result.published_result} · {result.classification}</h2><p>Includes the complete eight-dimension profile, qualifying signals, dimension evidence and the full Examination Agenda with provenance.</p><a className="button primary" href={reportUrl(result.assessment_id)} download>Download PDF report</a></div><Profile result={result} dimensions={questionnaire.dimensions} interactive={false} /></section><section className="result-section principle"><p>PFI identifies where to look; deeper examination determines what, if anything, should change.</p></section></div>}</ResultLoader>;
}
