import { useEffect, useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import { ApiError, createAssessment, initializeSession, saveResponse, submitAssessment } from "../api";
import { ErrorPanel, FrozenFooter, Loading } from "../components";
import { useQuestionnaire } from "../hooks";
import { firstIncompleteIndex } from "../resultHelpers";
import type { Assessment, AssessmentResponse, Question } from "../types";

type SaveState = "saved" | "saving" | "error";

export function AssessmentPage() {
  const questionnaire = useQuestionnaire();
  const [assessment, setAssessment] = useState<Assessment | null>(null);
  const [index, setIndex] = useState(0);
  const [loadError, setLoadError] = useState("");
  const [saveState, setSaveState] = useState<SaveState>("saved");
  const [pending, setPending] = useState<{ question: Question; response: AssessmentResponse } | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const heading = useRef<HTMLHeadingElement>(null);
  const navigate = useNavigate();
  const orderedQuestions = questionnaire.status === "ready" ? questionnaire.value.questions : null;

  useEffect(() => {
    if (!orderedQuestions) return;
    let active = true;
    initializeSession().then(async (session) => {
      const current = session.latestAssessment?.status === "in_progress" ? session.latestAssessment : await createAssessment();
      if (active) { setAssessment(current); setIndex(firstIncompleteIndex(orderedQuestions, current.responses)); }
    }).catch((error: unknown) => active && setLoadError(error instanceof Error ? error.message : "Assessment unavailable."));
    return () => { active = false; };
  }, [orderedQuestions]);

  useEffect(() => { heading.current?.focus(); }, [index]);

  const question = questionnaire.status === "ready" ? questionnaire.value.questions[index] : undefined;
  async function commit(question: Question, response: AssessmentResponse) {
    if (!assessment) return;
    setSaveState("saving");
    try {
      const updated = await saveResponse(assessment.id, question.construct_id, response, assessment.version);
      setAssessment(updated); setSaveState("saved");
    } catch (error) {
      if (error instanceof ApiError && error.code === "conflict") setLoadError("This assessment changed in another tab. Refresh to resume from the latest saved response.");
      else setSaveState("error");
    }
  }

  function choose(level: number) {
    if (!question) return;
    const response: AssessmentResponse = { state: "numeric", level };
    if (question.intentional_choice_eligible && level >= 3) setPending({ question, response });
    else void commit(question, response);
  }

  async function finish() {
    if (!assessment || assessment.completedCount !== 43) return;
    setSubmitting(true);
    try { const result = await submitAssessment(assessment.id, assessment.version); void navigate(`/results/${result.assessment_id}`); }
    catch (error) { setLoadError(error instanceof Error ? error.message : "The assessment could not be completed."); setSubmitting(false); }
  }

  function commitPendingNumeric(path: "capability" | "intentional_choice") {
    if (!pending || pending.response.state !== "numeric") return;
    void commit(pending.question, { ...pending.response, path });
    setPending(null);
  }

  if (questionnaire.status === "loading" || (!assessment && !loadError)) return <Loading label="Preparing the governed assessment…" />;
  if (questionnaire.status === "error") return <ErrorPanel message={questionnaire.message} onRetry={() => location.reload()} />;
  if (loadError || !assessment || !question) return <ErrorPanel message={loadError || "Assessment unavailable."} onRetry={() => location.reload()} />;
  const current = assessment.responses[question.construct_id];
  const dimension = questionnaire.value.dimensions.find((item) => item.code === question.dimension_code)!;
  const canAdvance = current !== undefined && saveState !== "saving";
  const saveLabel = saveState === "saving" ? "Saving…" : saveState === "error" ? "Save failed · select again" : assessment.completedCount ? "✓ Saved" : "Autosave ready";

  return <div className="frozen-assessment">
    <header className="frozen-header"><div className="frozen-brand"><a href="/pfi/">Carlos Ureña</a><span>·</span><span>Payments Franchise Index</span></div><a href="/pfi/">Exit assessment</a></header>
    <section className="assessment-shell" aria-labelledby="question-heading">
      <header className="assessment-meta"><div><p className="frozen-eyebrow">Current dimension</p><p>{dimension.name}</p></div><div><div className="assessment-progress-line"><span>Question {index + 1} of 43</span><span className={`assessment-save ${saveState}`} aria-live="polite">{saveLabel}</span></div><div className="assessment-progress" aria-label="Assessment progress"><span style={{ width: `${((index + 1) / 43) * 100}%` }} /></div></div></header>
      <div className="assessment-question"><p className="frozen-eyebrow">Consider the evidence</p><h1 id="question-heading" ref={heading} tabIndex={-1}>{question.question}</h1></div>
      <fieldset className="assessment-options"><legend className="sr-only">Response options for {question.construct_name}</legend>{question.options.map((option) => <label className={`assessment-option ${current?.state === "numeric" && current.level === option.value ? "selected" : ""}`} key={option.value}><input type="radio" name={question.construct_id} checked={current?.state === "numeric" && current.level === option.value} onChange={() => choose(option.value)} /><span className="radio" aria-hidden="true" /><span>{option.text}</span></label>)}</fieldset>
      <div className="assessment-actions"><button className="frozen-secondary" disabled={index === 0} onClick={() => setIndex(index - 1)}>← Previous</button><div>{question.structural_na_allowed && <button className="assessment-na" onClick={() => setPending({ question, response: { state: "structural_na" } })}>{current?.state === "structural_na" ? "Structural N/A confirmed" : "This construct is structurally not applicable"}</button>}</div>{index < 42 ? <button className="frozen-button" disabled={!canAdvance} onClick={() => setIndex(index + 1)}>Next →</button> : <button className="frozen-button" disabled={assessment.completedCount !== 43 || submitting} onClick={() => { void finish(); }}>{submitting ? "Generating result…" : "Complete assessment"}</button>}</div>
      {index === 42 && assessment.completedCount !== 43 && <button className="text-button incomplete" onClick={() => setIndex(firstIncompleteIndex(questionnaire.value.questions, assessment.responses))}>Go to first unanswered question ({43 - assessment.completedCount} remaining)</button>}
    </section>
    <FrozenFooter left="" />
    {pending && <div className="dialog-backdrop" role="presentation"><div className="dialog" role="dialog" aria-modal="true" aria-labelledby="confirmation-title"><p className="eyebrow">Confirmation required</p><h2 id="confirmation-title">{pending.response.state === "structural_na" ? "Confirm structural N/A" : "How should this response be recorded?"}</h2>{pending.response.state === "structural_na" ? <p>Confirm only if this construct is genuinely absent by structure. Limited evidence or weak performance is not structural N/A.</p> : <><p>The selected statement can reflect established capability or a deliberate, evidence-backed portfolio choice.</p><p>This confirmation does not change the numeric result. It preserves the evidence path for examination.</p></>}
      <div className="dialog-actions">{pending.response.state === "numeric" && <><button className="button primary" onClick={() => commitPendingNumeric("capability")}>Record as capability</button><button className="button secondary" onClick={() => commitPendingNumeric("intentional_choice")}>Confirm deliberate choice</button></>} {pending.response.state === "structural_na" && <button className="button primary" onClick={() => { void commit(pending.question, pending.response); setPending(null); }}>Confirm structural N/A</button>}<button className="text-button" onClick={() => setPending(null)}>Cancel</button></div></div></div>}
  </div>;
}
