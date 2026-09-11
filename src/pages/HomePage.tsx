import { Link } from "react-router-dom";

const dimensions = [
  "Client & Proposition Value", "Governance & Management Control", "Revenue & Monetization",
  "Payment Portfolio & Strategic Readiness", "Payment Execution, Access & Resilience",
  "Balance Sheet & Liquidity Economics", "Margin & Cost Economics", "Commercialization & Growth",
];

export function HomePage() {
  return <>
    <section className="home-hero">
      <div><p className="eyebrow">Payments Franchise Index</p><h1>Payments growth can hide as much as it reveals.</h1><p className="lede">A structured assessment for examining the evidence behind a payments franchise—across client value, management control, economics, portfolio choices, execution and growth.</p><div className="actions"><Link className="button primary" to="/assessment">Begin assessment</Link><a className="button secondary" href="#how-it-works">How it works</a></div></div>
      <aside className="hero-card"><p className="eyebrow">The assessment</p><strong>43</strong><span>governed evidence questions</span><strong>8</strong><span>connected franchise dimensions</span><strong>1</strong><span>examination agenda</span></aside>
    </section>
    <section className="section split"><div><p className="eyebrow">Why PFI</p><h2>A portfolio view, not a product scorecard.</h2></div><div><p>Payments performance is shaped by connected choices: who the franchise serves, how value is created, what the operating model can sustain, and where economics truly accrue.</p><p>PFI brings those choices into one evidence-led view. It does not diagnose root causes or prescribe action.</p></div></section>
    <section className="section"><p className="eyebrow">Eight dimensions</p><h2>The full franchise in view.</h2><div className="dimension-list">{dimensions.map((name, index) => <div key={name}><span>{String(index + 1).padStart(2, "0")}</span><h3>{name}</h3></div>)}</div></section>
    <section className="section process" id="how-it-works"><p className="eyebrow">How it works</p><h2>From evidence to examination.</h2><ol><li><span>01</span><h3>Assessment</h3><p>Select the statement that best reflects current, supportable evidence.</p></li><li><span>02</span><h3>Portfolio view</h3><p>See one composite and the complete eight-dimension profile.</p></li><li><span>03</span><h3>Examination</h3><p>Explore signals, response evidence and unresolved determinations.</p></li><li><span>04</span><h3>Detailed report</h3><p>Carry the same canonical result into a portable PDF.</p></li></ol></section>
    <section className="section final-cta"><p className="eyebrow">Begin when ready</p><h2>Build an evidence-based view of the franchise.</h2><p>Your progress is saved automatically in this browser session.</p><Link className="button primary" to="/assessment">Begin assessment</Link></section>
  </>;
}
