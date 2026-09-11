import { useEffect, useState } from "react";
import { loadQuestionnaire, loadResult } from "./api";
import type { CanonicalResult, Questionnaire } from "./types";

type LoadState<T> =
  | { status: "loading" }
  | { status: "error"; message: string }
  | { status: "ready"; value: T };

export function useQuestionnaire(): LoadState<Questionnaire> {
  const [state, setState] = useState<LoadState<Questionnaire>>({ status: "loading" });
  useEffect(() => {
    let active = true;
    loadQuestionnaire().then(
      (value) => active && setState({ status: "ready", value }),
      (error: unknown) => active && setState({ status: "error", message: error instanceof Error ? error.message : "Questionnaire unavailable." }),
    );
    return () => { active = false; };
  }, []);
  return state;
}

export function useResult(id: string | undefined): LoadState<CanonicalResult> {
  const [state, setState] = useState<LoadState<CanonicalResult>>(
    id ? { status: "loading" } : { status: "error", message: "No completed assessment was specified." },
  );
  useEffect(() => {
    let active = true;
    if (!id) return () => { active = false; };
    loadResult(id).then(
      (value) => active && setState({ status: "ready", value }),
      (error: unknown) => active && setState({ status: "error", message: error instanceof Error ? error.message : "Result unavailable." }),
    );
    return () => { active = false; };
  }, [id]);
  return state;
}
