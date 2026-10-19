import { Link, useParams } from "react-router-dom";
import { EmptyEvidence, ErrorPanel, FrozenFooter, Loading, PageIntro, Profile, ResultNav } from "../components";
import { useQuestionnaire, useResult } from "../hooks";
import { agendaForDimension, dimensionByCode, qesForDimension, questionMap, sourceSummary } from "../resultHelpers";
import { reportUrl } from "../api";
import type { AgendaItem, CanonicalResult, Questionnaire } from "../types";

function FindingLanguage({ item, compact = false }: { item: AgendaItem; compact?: boolean }) {
  if (!item.executive_outputs?.length) return <><h3>{item.md_label}</h3><p>{item.unresolved_determination}</p></>;
  return <div className="qer-executive-language">{item.executive_outputs.map((output) => <div key={output.output_id}>
    <h3>{output.title.trim()}</h3>
    <p>{output.executive_sees.trim()}</p>
    {!compact && <p className="examination-question"><strong>Examine:</strong> {output.examination_question.trim().replace(/^Examine\s+/i, "")}</p>}
  </div>)}</div>;
}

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
  return <ResultLoader>{(result, questionnaire) => {
    const findings = result.examination_agenda;
    const preview = findings.slice(0, 3);
    return <div className="illustrative-page live-results-page"><header className="frozen-header"><div className="frozen-brand"><Link to="/">Carlos Ureña</Link><span>·</span><span>Payments Franchise Index</span></div><Link to="/">Back to PFI</Link></header><div className="illustrative-main frozen-container">
      <header className="illustrative-intro"><p className="frozen-eyebrow">Completed assessment result</p><h1>A focused view of the payments franchise</h1><p>The on-screen result is designed for orientation. Deeper supporting analysis remains available in the Detailed PFI Report.</p></header>
      <section className="illustrative-overall"><div><p className="frozen-eyebrow">PFI Composite</p><strong>{result.published_result} <span>/100</span></strong></div><div><p className="frozen-eyebrow">Classification</p><h2>{result.classification}</h2><p>The Composite establishes the overall position. The Profile reveals the shape of that position.</p></div></section>
      <section className="illustrative-card"><p className="frozen-eyebrow">Eight-dimension profile</p><div className="illustrative-profile">{questionnaire.dimensions.map((dimension) => { const score = result.published_dimension_results[dimension.code]; return <div key={dimension.code}><span>{dimension.name}</span><i><b style={{ width: `${score}%` }} /></i><small>{score}</small></div>; })}</div></section>
      <section className="illustrative-card"><p className="frozen-eyebrow">What stands out</p>{preview.length ? <div className="illustrative-observations">{preview.map((item) => <article key={item.md_id}><span className="illustrative-finding-meta">{item.topic_name}</span><FindingLanguage item={item} compact /></article>)}</div> : <div className="illustrative-empty"><h3>No examination findings were generated.</h3><p>This completed assessment did not qualify any governed Examination Agenda finding.</p></div>}{findings.length > 3 && <p className="illustrative-findings-link">PFI identified {findings.length} findings · <Link to={`/results/${result.assessment_id}/agenda`}>View all findings →</Link></p>}</section>
      <section className="illustrative-closing"><div><h2>Continue into the Detailed PFI Report.</h2><p>Review the complete governed finding set, supporting evidence and examination agenda.</p></div><Link className="frozen-button" to={`/results/${result.assessment_id}/report`}>Detailed PFI Report →</Link></section>
    </div><FrozenFooter left="" /></div>;
  }}</ResultLoader>;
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
  return <div className="agenda-list">{items.map((item) => <article key={item.md_id}><div className="agenda-id"><span>{item.topic_id}</span><strong>{item.md_id}</strong></div><div><p className="topic-name">{item.topic_name}</p><FindingLanguage item={item} /><details><summary>Boundary and provenance</summary><p><strong>Internal determination:</strong> {item.md_label} — {item.unresolved_determination}</p><p><strong>Boundary ceiling:</strong> {item.boundary_ceiling}</p><p><strong>Routed from:</strong> {sourceSummary(item)}</p>{item.executive_outputs?.length && <p><strong>Approved output IDs:</strong> {item.executive_outputs.map((output) => output.output_id).join(", ")}</p>}</details></div></article>)}</div>;
}

export function AgendaPage() {
  return <ResultLoader>{(result) => <div className="detail-page"><ResultNav id={result.assessment_id} /><Link className="back-link" to={`/results/${result.assessment_id}`}>← Portfolio overview</Link><PageIntro eyebrow="Examination Agenda" title="Questions for deeper examination"><p>Atomic unresolved determinations generated from the governed evidence routes. Their order is structural, not a priority ranking.</p></PageIntro>{result.examination_agenda.length ? <AgendaList items={result.examination_agenda} /> : <EmptyEvidence>No examination-agenda items were generated from this response set.</EmptyEvidence>}</div>}</ResultLoader>;
}

export function ReportPage() {
  return <ResultLoader>{(result, questionnaire) => <div className="detail-page"><ResultNav id={result.assessment_id} /><Link className="back-link" to={`/results/${result.assessment_id}`}>← Portfolio overview</Link><PageIntro eyebrow="Detailed report" title="The same result, ready to carry forward"><p>The PDF is generated from this assessment’s stored canonical result—the same object that powers the interactive Web Results.</p></PageIntro><section className="report-card"><div><p className="eyebrow">PFI detailed report</p><h2>{result.published_result} · {result.classification}</h2><p>Includes the complete eight-dimension profile, qualifying signals, dimension evidence and the full Examination Agenda with provenance.</p><a className="button primary" href={reportUrl(result.assessment_id)} download>Download PDF report</a></div><Profile result={result} dimensions={questionnaire.dimensions} interactive={false} /></section><section className="result-section principle"><p>PFI identifies where to look; deeper examination determines what, if anything, should change.</p></section></div>}</ResultLoader>;
}
