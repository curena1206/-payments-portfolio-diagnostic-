import { Link } from "react-router-dom";
import { FrozenFooter } from "../components";

export function HomePage() {
  return <div className="frozen-home">
    <header className="frozen-header"><div className="frozen-brand"><a href="#about">Carlos Ureña</a><span>·</span><span>Payments Franchise Index</span></div><nav aria-label="Primary navigation"><a href="#about">About</a><a href="#receive">Results</a><a href="#preview">Preview</a></nav></header>
    <section className="frozen-hero" id="about"><div className="frozen-container frozen-hero-inner">
      <div className="frozen-hero-top"><div className="frozen-hero-content"><h1>Payments growth can hide as much as it reveals.</h1><p className="frozen-lede">PFI brings eight dimensions of the payments franchise into one structured view, helping management see where the evidence is well supported, where the picture is uneven, and where deeper examination could matter.</p>
        <div className="fact-row" aria-label="PFI overview"><div><strong>43</strong><span>Evidence-based questions</span></div><div><strong>8</strong><span>Dimensions</span></div></div>
      </div>
      <aside className="frozen-receive" id="receive"><p className="frozen-eyebrow">What you'll receive</p><p>A clearer view of the business behind the result.</p><ul><li>PFI Composite, Classification and eight dimension results</li><li>Signals within the evidence</li><li>Supported connections across the assessment</li><li>Areas and questions for deeper examination</li></ul></aside>
      </div>
      <div className="frozen-how"><p className="frozen-eyebrow">How it works</p><div className="frozen-how-steps"><div><span>01</span><strong>Assess</strong><p>Consider the evidence. Respond thoughtfully to evidence-based statements about how the payments franchise operates today.</p></div><div><span>02</span><strong>See the picture</strong><p>Review the franchise together. Step back from individual answers and consider what the evidence shows when the franchise is viewed as a whole.</p></div><div><span>03</span><strong>Examine</strong><p>Know where to look next. Use the assessment to focus the questions that deserve a closer look, without turning the assessment into a diagnosis.</p></div></div></div>
      <Link className="frozen-button" to="/assessment">Begin assessment</Link><p className="frozen-micro">Designed to support examination, not replace management judgment.</p>
    </div></section>
    <section className="frozen-preview" id="preview"><div className="frozen-container preview-inner"><p className="frozen-eyebrow">See what you'll receive</p><h2>A focused view of your payments franchise</h2><p>See how your profile’s composite, classification and eight dimensions come together to show what the evidence reveals about the payments franchise.</p><Link to="/illustrative-results">View illustrative result →</Link><small>Illustrative product preview · Not a benchmark or target state</small></div></section>
    <FrozenFooter left="A structured view of the payments franchise" />
  </div>;
}
