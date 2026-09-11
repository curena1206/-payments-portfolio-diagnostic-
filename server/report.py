from __future__ import annotations

from datetime import datetime, timezone
import re
import textwrap
from typing import Any


PAGE_WIDTH = 612
PAGE_HEIGHT = 792
NAVY = (0.043, 0.129, 0.208)
BLUE = (0.157, 0.365, 0.506)
GOLD = (0.741, 0.580, 0.157)
INK = (0.102, 0.169, 0.220)
MUTED = (0.365, 0.447, 0.506)
LINE = (0.835, 0.867, 0.886)
WASH = (0.956, 0.969, 0.976)


def _ascii(value: Any) -> str:
    return (
        str(value)
        .replace("\u2019", "'")
        .replace("\u2018", "'")
        .replace("\u201c", '"')
        .replace("\u201d", '"')
        .replace("\u2013", "-")
        .replace("\u2014", "-")
        .replace("\u2192", "->")
        .encode("latin-1", "replace")
        .decode("latin-1")
    )


def _escape(value: Any) -> str:
    return _ascii(value).replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


class Canvas:
    def __init__(self) -> None:
        self.commands: list[str] = []

    def fill(self, color: tuple[float, float, float]) -> None:
        self.commands.append(f"{color[0]} {color[1]} {color[2]} rg")

    def stroke(self, color: tuple[float, float, float]) -> None:
        self.commands.append(f"{color[0]} {color[1]} {color[2]} RG")

    def rect(self, x: float, y: float, w: float, h: float, *, fill: bool = False) -> None:
        self.commands.append(f"{x:.2f} {y:.2f} {w:.2f} {h:.2f} re {'f' if fill else 'S'}")

    def line(self, x1: float, y1: float, x2: float, y2: float) -> None:
        self.commands.append(f"{x1:.2f} {y1:.2f} m {x2:.2f} {y2:.2f} l S")

    def text(self, x: float, y: float, value: Any, size: float = 10, *, bold: bool = False) -> None:
        font = "F2" if bold else "F1"
        self.commands.append(f"BT /{font} {size:.2f} Tf {x:.2f} {y:.2f} Td ({_escape(value)}) Tj ET")

    def wrapped(
        self,
        x: float,
        y: float,
        value: Any,
        width: int,
        size: float = 9,
        leading: float = 12,
        *,
        bold: bool = False,
        max_lines: int | None = None,
    ) -> float:
        lines = textwrap.wrap(_ascii(value), width=width, break_long_words=False) or [""]
        if max_lines and len(lines) > max_lines:
            lines = lines[:max_lines]
            lines[-1] = lines[-1].rstrip(" .") + "..."
        for line in lines:
            self.text(x, y, line, size, bold=bold)
            y -= leading
        return y

    def stream(self) -> bytes:
        return "\n".join(self.commands).encode("latin-1")


def _header(canvas: Canvas, section: str, assessment_label: str) -> None:
    canvas.fill(NAVY)
    canvas.rect(0, 742, PAGE_WIDTH, 50, fill=True)
    canvas.fill(GOLD)
    canvas.rect(0, 738, PAGE_WIDTH, 4, fill=True)
    canvas.fill((1, 1, 1))
    canvas.text(42, 765, "PAYMENTS FRANCHISE INDEX", 12, bold=True)
    canvas.text(430, 765, section.upper(), 7)
    canvas.fill(MUTED)
    canvas.text(42, 24, assessment_label, 7)
    canvas.text(464, 24, "Detailed PFI Report", 7)


def _profile_page(result: dict[str, Any], dimensions: list[dict[str, Any]], label: str) -> Canvas:
    c = Canvas()
    _header(c, "Portfolio Overview", label)
    c.fill(NAVY)
    c.text(42, 704, "Portfolio Overview", 24, bold=True)
    c.fill(MUTED)
    c.text(42, 682, "Assessment result and eight-dimension profile", 10)
    c.fill(WASH)
    c.rect(42, 584, 528, 76, fill=True)
    c.fill(NAVY)
    c.text(60, 638, "STANDARD PFI COMPOSITE", 8, bold=True)
    c.text(60, 598, result["published_result"], 34, bold=True)
    c.text(104, 600, "/ 100", 11)
    c.fill(GOLD)
    c.text(186, 618, f"PFI {result['classification']}", 14, bold=True)
    c.fill(INK)
    c.wrapped(186, 599, "The Composite establishes the overall position. The Profile reveals the shape of that position.", 61, 8, 10, max_lines=3)
    c.fill(NAVY)
    c.text(42, 554, "Eight-Dimension Portfolio Profile", 15, bold=True)
    y = 526
    for dimension in dimensions:
        score = result["published_dimension_results"][dimension["code"]]
        c.fill(INK)
        c.text(42, y, dimension["name"], 8, bold=True)
        c.text(538, y, score, 8, bold=True)
        c.fill(LINE)
        c.rect(274, y - 2, 244, 6, fill=True)
        c.fill(BLUE)
        c.rect(274, y - 2, 244 * score / 100, 6, fill=True)
        y -= 32
    c.fill(NAVY)
    c.text(42, 250, "Qualifying Signals", 13, bold=True)
    c.fill(INK)
    signals = result.get("signals", [])
    if signals:
        visible = signals if len(signals) <= 18 else signals[:18]
        names = ", ".join(f"{item['source']}:{item['construct_id']} (Level {item['level']})" for item in visible)
        if len(signals) > 18:
            names += f"; complete {len(signals)}-Signal register follows"
        c.wrapped(42, 232, names, 105, 8, 10, max_lines=5)
    else:
        c.text(42, 232, "No construct-level Signals qualified under the governed rules.", 8)
    c.fill(NAVY)
    c.text(42, 166, "Interpretation boundary", 11, bold=True)
    c.fill(INK)
    c.wrapped(42, 148, "PFI identifies where to look; deeper examination determines what, if anything, should change. The result is not a diagnosis, benchmark, priority ranking or recommendation.", 104, 8, 11, max_lines=4)
    return c


def _dimension_page(result: dict[str, Any], dimensions: list[dict[str, Any]], label: str) -> Canvas:
    c = Canvas()
    _header(c, "Dimension Evidence", label)
    c.fill(NAVY)
    c.text(42, 704, "Dimension Results and Evidence", 22, bold=True)
    c.fill(MUTED)
    c.text(42, 684, "Factual orientation from the canonical engine result", 9)
    qes = {item["construct_id"]: item for item in result.get("qes", [])}
    signals = {item["construct_id"] for item in result.get("signals", [])}
    y = 648
    for dimension in dimensions:
        members = [item for item in qes.values() if item["dimension_code"] == dimension["code"]]
        score = result["published_dimension_results"][dimension["code"]]
        c.stroke(LINE)
        c.rect(42, y - 57, 528, 66)
        c.fill(NAVY)
        c.text(54, y - 8, dimension["name"], 10, bold=True)
        c.text(530, y - 8, score, 10, bold=True)
        applicable = sum(item["response_state"] == "numeric" for item in members)
        na_count = len(members) - applicable
        signal_count = sum(item["construct_id"] in signals for item in members)
        c.fill(INK)
        c.text(54, y - 27, f"Assessment finding: {applicable} applicable governed responses produce this Dimension Result.", 7.3)
        c.fill(MUTED)
        evidence = f"{signal_count} qualifying Signal{'s' if signal_count != 1 else ''}"
        if na_count:
            evidence += f"; {na_count} confirmed Structural N/A state{'s' if na_count != 1 else ''}"
        c.text(54, y - 43, evidence + ". Supporting anchors remain available in the live dimension view.", 7.3)
        y -= 76
    c.fill(INK)
    c.wrapped(42, 50, "Dimension Results provide orientation. They do not create dimension classifications, causal findings, severity, priority or prescribed action.", 106, 7.5, 9, max_lines=3)
    return c


def _agenda_page(items: list[dict[str, Any]], label: str, page_index: int, page_count: int) -> Canvas:
    c = Canvas()
    _header(c, "Examination Agenda", label)
    c.fill(NAVY)
    c.text(42, 704, "Examination Agenda", 22, bold=True)
    c.fill(MUTED)
    c.text(42, 684, f"Canonical Topic then Management Determination order - not priority or severity  |  {page_index}/{page_count}", 8)
    if not items:
        c.fill(INK)
        c.wrapped(42, 640, "No Examination candidate qualified under the governed evidence, relationship and exact-configuration routes for this assessment.", 100, 10, 14)
        return c
    y = 650
    for item in items:
        c.fill(NAVY)
        c.text(42, y, f"{item['topic_id']}  {item['md_id']}  {item['topic_name']}", 6.6, bold=True)
        c.fill(INK)
        c.text(42, y - 13, item["md_label"], 7.5, bold=True)
        c.fill(MUTED)
        c.wrapped(42, y - 25, item["unresolved_determination"], 114, 6.3, 7.2, max_lines=2)
        sources = ", ".join(
            f"{p['source_family']}:{p['source_id']}"
            + (f" [{','.join(p['constructs'])}]" if p.get("constructs") else "")
            for p in item["provenance"]
        )
        c.wrapped(42, y - 43, f"Provenance: {sources}", 132, 5.6, 6.2, max_lines=2)
        c.stroke(LINE)
        c.line(42, y - 63, 570, y - 63)
        y -= 78
    return c


def _agenda_pages(result: dict[str, Any], label: str) -> list[Canvas]:
    agenda = result.get("examination_agenda", [])
    # Seven complete atomic determinations fit legibly on one accepted agenda page.
    # Dense governed outputs receive additional agenda pages rather than truncation.
    chunks = [agenda[index:index + 7] for index in range(0, len(agenda), 7)] or [[]]
    return [_agenda_page(items, label, index + 1, len(chunks)) for index, items in enumerate(chunks)]


def _signal_pages(result: dict[str, Any], label: str) -> list[Canvas]:
    signals = result.get("signals", [])
    if len(signals) <= 18:
        return []
    chunks = [signals[index:index + 28] for index in range(0, len(signals), 28)]
    pages = []
    for page_index, items in enumerate(chunks, 1):
        c = Canvas()
        _header(c, "Signal Register", label)
        c.fill(NAVY)
        c.text(42, 704, "Complete Signal Register", 22, bold=True)
        c.fill(MUTED)
        c.text(42, 684, f"Governed source, construct and response level  |  {page_index}/{len(chunks)}", 8)
        y = 650
        for item in items:
            c.fill(INK)
            c.text(42, y, f"{item['source']}:{item['construct_id']}", 8, bold=True)
            c.fill(MUTED)
            c.text(180, y, f"Governed Level {item['level']} Signal", 7.5)
            c.stroke(LINE)
            c.line(42, y - 7, 570, y - 7)
            y -= 20
        pages.append(c)
    return pages


def _ladder_page(result: dict[str, Any], label: str) -> Canvas:
    c = Canvas()
    _header(c, "Assessment to Examination", label)
    c.fill(NAVY)
    c.text(42, 704, "From Assessment to Management Decision", 21, bold=True)
    c.fill(MUTED)
    c.text(42, 684, "A governed sequence of increasing evidentiary authority", 9)
    stages = [
        ("01", "Assessment", "Establishes the governed response evidence, Dimension Results, Standard PFI Composite, Classification, Signals and supported relationships."),
        ("02", "Portfolio Examination", "Examines underlying business evidence in the areas surfaced by PFI and determines what, if anything, the assessment evidence means operationally or commercially."),
        ("03", "Decision Agenda", "Only after deeper examination can management determine which decisions, trade-offs or choices deserve consideration."),
        ("04", "Execution Roadmap", "Only after management decisions are made can sequencing, ownership, measures and execution mechanics be established."),
    ]
    y = 618
    for number, title, body in stages:
        c.fill(GOLD)
        c.text(42, y, number, 17, bold=True)
        c.fill(NAVY)
        c.text(88, y, title, 14, bold=True)
        c.fill(INK)
        c.wrapped(88, y - 20, body, 86, 9, 13, max_lines=4)
        y -= 122
    c.fill(WASH)
    c.rect(42, 74, 528, 72, fill=True)
    c.fill(NAVY)
    c.text(56, 126, "Assessment boundary", 9, bold=True)
    c.fill(INK)
    c.wrapped(56, 108, "This report does not diagnose root cause, prescribe intervention, assign priority, or create a Decision Agenda or Execution Roadmap. Those require deeper evidence and management judgment.", 101, 8, 10, max_lines=4)
    c.fill(MUTED)
    c.text(42, 50, f"Engine {result['engine_version']}  |  Registry {result['registry_version']}", 7)
    return c


def _build_pdf(pages: list[Canvas], title: str) -> bytes:
    objects: list[bytes] = []

    def add(body: bytes) -> int:
        objects.append(body)
        return len(objects)

    catalog_id = add(b"")
    pages_id = add(b"")
    font_regular = add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
    font_bold = add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>")
    page_ids: list[int] = []
    for canvas in pages:
        stream = canvas.stream()
        content_id = add(b"<< /Length %d >>\nstream\n" % len(stream) + stream + b"\nendstream")
        page_id = add(
            (
                f"<< /Type /Page /Parent {pages_id} 0 R /MediaBox [0 0 {PAGE_WIDTH} {PAGE_HEIGHT}] "
                f"/Resources << /Font << /F1 {font_regular} 0 R /F2 {font_bold} 0 R >> >> "
                f"/Contents {content_id} 0 R >>"
            ).encode("ascii")
        )
        page_ids.append(page_id)
    objects[catalog_id - 1] = f"<< /Type /Catalog /Pages {pages_id} 0 R >>".encode("ascii")
    kids = " ".join(f"{item} 0 R" for item in page_ids)
    objects[pages_id - 1] = f"<< /Type /Pages /Kids [{kids}] /Count {len(page_ids)} >>".encode("ascii")
    info_id = add(
        f"<< /Title ({_escape(title)}) /Producer (PFI production report service) >>".encode("latin-1")
    )
    output = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0]
    for index, body in enumerate(objects, 1):
        offsets.append(len(output))
        output.extend(f"{index} 0 obj\n".encode("ascii"))
        output.extend(body)
        output.extend(b"\nendobj\n")
    xref = len(output)
    output.extend(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
    output.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        output.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    output.extend(
        f"trailer\n<< /Size {len(objects) + 1} /Root {catalog_id} 0 R /Info {info_id} 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode("ascii")
    )
    return bytes(output)


def generate_report(result: dict[str, Any], dimensions: list[dict[str, Any]], assessment_id: str, completed_at: str) -> bytes:
    if result.get("engine_version") != "0.4.0" or len(result.get("dimension_results", {})) != 8 or len(result.get("published_dimension_results", {})) != 8:
        raise ValueError("Report generation requires one complete Phase 2 v0.4.0 canonical result.")
    date = completed_at[:10] if completed_at else datetime.now(timezone.utc).date().isoformat()
    label = f"Assessment completed {date}  |  Reference {assessment_id[:8].upper()}"
    pages = [
        _profile_page(result, dimensions, label),
        _dimension_page(result, dimensions, label),
        *_signal_pages(result, label),
        *_agenda_pages(result, label),
        _ladder_page(result, label),
    ]
    return _build_pdf(pages, f"PFI Detailed Report {assessment_id[:8].upper()}")


def extract_pdf_text(pdf: bytes) -> str:
    """Test helper for the uncompressed text streams generated above."""
    return " ".join(re.findall(r"\((.*?)\) Tj", pdf.decode("latin-1"))).replace("\\(", "(").replace("\\)", ")")
