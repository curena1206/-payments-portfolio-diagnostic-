import { useEffect } from "react";
import { BrowserRouter, Navigate, Route, Routes, useLocation } from "react-router-dom";
import { Shell } from "./components";
import { AssessmentPage } from "./pages/AssessmentPage";
import { HomePage } from "./pages/HomePage";
import { IllustrativeResultsPage } from "./pages/IllustrativeResultsPage";
import { AgendaPage, DimensionPage, ReportPage, ResultsPage } from "./pages/ResultsPages";

function ScrollToTop() {
  const { pathname } = useLocation();
  useEffect(() => { window.scrollTo({ top: 0, left: 0 }); }, [pathname]);
  return null;
}

export function App() {
  return <BrowserRouter basename="/pfi"><ScrollToTop /><Shell><Routes>
    <Route path="/" element={<HomePage />} />
    <Route path="/assessment" element={<AssessmentPage />} />
    <Route path="/illustrative-results" element={<IllustrativeResultsPage />} />
    <Route path="/results/:assessmentId" element={<ResultsPage />} />
    <Route path="/results/:assessmentId/dimensions/:dimensionCode" element={<DimensionPage />} />
    <Route path="/results/:assessmentId/agenda" element={<AgendaPage />} />
    <Route path="/results/:assessmentId/report" element={<ReportPage />} />
    <Route path="*" element={<Navigate to="/" replace />} />
  </Routes></Shell></BrowserRouter>;
}
