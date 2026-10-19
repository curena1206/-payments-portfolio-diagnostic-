import type { PropsWithChildren, ReactNode } from "react";
import { Link, NavLink, useLocation } from "react-router-dom";
import type { CanonicalResult, Dimension } from "./types";

export function Shell({ children }: PropsWithChildren) {
  const { pathname } = useLocation();
  const frozenSurface = pathname === "/" || pathname === "/assessment" || pathname === "/illustrative-results" || /^\/results\/[^/]+$/.test(pathname);
  if (frozenSurface) return <><a className="skip-link" href="#main">Skip to main content</a><main id="main">{children}</main></>;
  return (
    <>
      <a className="skip-link" href="#main">Skip to main content</a>
      <header className="site-header">
        <Link className="brand" to="/">Payments Franchise Index</Link>
        <nav aria-label="Primary navigation"><Link to="/assessment">Assessment</Link></nav>
      </header>
      <main id="main">{children}</main>
      <footer>
        <p>PFI identifies where to look; deeper examination determines what, if anything, should change.</p>
        <p>© {new Date().getFullYear()} Carlos Ureña</p>
      </footer>
    </>
  );
}

export function FrozenFooter({ left }: { left: string }) {
  return <footer className="frozen-footer"><span>{left}</span><span>© 2026 Carlos Ureña</span></footer>;
}

export function PageIntro({ eyebrow, title, children }: PropsWithChildren<{ eyebrow: string; title: string }>) {
  return <header className="page-intro"><p className="eyebrow">{eyebrow}</p><h1>{title}</h1>{children}</header>;
}

export function Loading({ label = "Loading…" }: { label?: string }) {
  return <div className="state-panel" role="status"><span className="spinner" aria-hidden="true" />{label}</div>;
}

export function ErrorPanel({ message, onRetry }: { message: string; onRetry?: () => void }) {
  return <div className="state-panel error" role="alert"><h2>We couldn’t complete that request</h2><p>{message}</p>{onRetry && <button onClick={onRetry}>Try again</button>}</div>;
}

export function ResultNav({ id }: { id: string }) {
  const links: Array<[string, string]> = [[`/results/${id}`, "Overview"], [`/results/${id}/agenda`, "Examination Agenda"], [`/results/${id}/report`, "Detailed Report"]];
  return <nav className="result-nav" aria-label="Result navigation">{links.map(([to, label]) => <NavLink key={to} end={label === "Overview"} to={to}>{label}</NavLink>)}</nav>;
}

export function Profile({ result, dimensions, interactive = true }: { result: CanonicalResult; dimensions: Dimension[]; interactive?: boolean }) {
  return <div className="profile-grid">{dimensions.map((dimension) => {
    const score = result.published_dimension_results[dimension.code];
    const body = <><div className="profile-heading"><span>{dimension.name}</span><strong>{score}</strong></div><div className="profile-track" aria-hidden="true"><span style={{ width: `${score}%` }} /></div></>;
    return interactive ? <Link className="profile-row" key={dimension.code} to={`/results/${result.assessment_id}/dimensions/${dimension.code}`} aria-label={`${dimension.name}: ${score} out of 100. View evidence.`}>{body}</Link> : <div className="profile-row" key={dimension.code}>{body}</div>;
  })}</div>;
}

export function EmptyEvidence({ children }: { children: ReactNode }) {
  return <div className="empty-evidence"><p>{children}</p></div>;
}
