"""
exporter.py - turn a Markdown brief into a polished, McKinsey-style Word document.

It reads the brief, recognizes common Markdown (headings, tables, bullet/numbered
lists, bold, code blocks, rules), and applies professional styling: a title page,
an optional one-page Executive Overview, navy headings, section dividers, styled
tables, clean fonts, and page numbers.

Standalone use (regenerates a Word doc from a saved brief, adding the overview):
    python3 exporter.py output/brief_Citibank_2026-06-27.md
    python3 exporter.py output/brief_Citibank_2026-06-27.md --no-overview
"""
import re
import sys
import datetime
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x0F, 0x2A, 0x4A)
ACCENT = RGBColor(0x1F, 0x49, 0x7D)
DARK = RGBColor(0x22, 0x22, 0x22)
GREY = RGBColor(0x55, 0x55, 0x55)
FONT = "Calibri"
MONO = "Consolas"
HDR_FILL = "1F497D"
CODE_FILL = "F2F2F2"
RULE_GREY = "C8C8C8"


def _inline(p, text, size=10.5, color=DARK, bold=False):
    """Add text to a paragraph, honoring **bold** and *italic* and stripping `backticks`."""
    bold_state = bold
    for chunk in re.split(r"(\*\*)", text):
        if chunk == "**":
            bold_state = not bold_state
            continue
        if not chunk:
            continue
        italic_state = False
        for sub in re.split(r"(\*)", chunk):
            if sub == "*":
                italic_state = not italic_state
                continue
            if not sub:
                continue
            run = p.add_run(sub.replace("`", ""))
            run.font.name = FONT
            run.font.size = Pt(size)
            run.bold = bold_state
            run.italic = italic_state
            run.font.color.rgb = color


def _shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear')
    sh.set(qn('w:fill'), hexcolor)
    tcPr.append(sh)


def _base(doc):
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(10.5)
    st.font.color.rgb = DARK
    st.paragraph_format.space_after = Pt(6)
    st.paragraph_format.line_spacing = 1.15
    for s in doc.sections:
        s.top_margin = Inches(0.8)
        s.bottom_margin = Inches(0.8)
        s.left_margin = Inches(0.9)
        s.right_margin = Inches(0.9)


def _page_numbers(doc):
    p = doc.sections[0].footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    f1 = OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'), 'begin')
    instr = OxmlElement('w:instrText'); instr.set(qn('xml:space'), 'preserve'); instr.text = "PAGE"
    f2 = OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'), 'end')
    run._r.append(f1); run._r.append(instr); run._r.append(f2)
    run.font.size = Pt(9); run.font.color.rgb = GREY; run.font.name = FONT


def _divider(doc):
    """A thin light-grey rule used to separate major sections."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr'); bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single'); bottom.set(qn('w:sz'), '4')
    bottom.set(qn('w:space'), '1'); bottom.set(qn('w:color'), RULE_GREY)
    pbdr.append(bottom); pPr.append(pbdr)


def _heading(doc, text, level):
    sizes = {1: 16, 2: 13, 3: 11.5, 4: 10.5}
    before = {1: 14, 2: 8, 3: 8, 4: 6}
    after = {1: 6, 2: 4, 3: 2, 4: 2}
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before[level])
    p.paragraph_format.space_after = Pt(after[level])
    p.paragraph_format.keep_with_next = True
    _inline(p, text, size=sizes[level], color=(NAVY if level <= 2 else ACCENT), bold=True)
    if level == 1:
        pPr = p._p.get_or_add_pPr()
        pbdr = OxmlElement('w:pBdr'); bottom = OxmlElement('w:bottom')
        bottom.set(qn('w:val'), 'single'); bottom.set(qn('w:sz'), '6')
        bottom.set(qn('w:space'), '2'); bottom.set(qn('w:color'), HDR_FILL)
        pbdr.append(bottom); pPr.append(pbdr)


def _table(doc, rows):
    ncol = max(len(r) for r in rows)
    t = doc.add_table(rows=0, cols=ncol)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for ci in range(ncol):
            val = row[ci] if ci < len(row) else ""
            cell = cells[ci]
            cell.paragraphs[0].text = ""
            if ri == 0:
                _shade(cell, HDR_FILL)
                r = cell.paragraphs[0].add_run(val.replace("**", "").replace("`", ""))
                r.bold = True
                r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                r.font.size = Pt(9.5)
                r.font.name = FONT
            else:
                _inline(cell.paragraphs[0], val, size=9.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def _code(doc, code_lines):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"
    cell = t.rows[0].cells[0]
    _shade(cell, CODE_FILL)
    cell.paragraphs[0].text = ""
    first = True
    for cl in code_lines:
        p = cell.paragraphs[0] if first else cell.add_paragraph()
        first = False
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        run = p.add_run(cl if cl else " ")
        run.font.name = MONO
        run.font.size = Pt(8)
        run.font.color.rgb = DARK
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def _row_cells(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def _is_sep(line):
    return bool(re.match(r"^\s*\|?[\s:\-|]+\|?\s*$", line)) and "-" in line


def _render(doc, markdown_text, dividers=False):
    """Parse Markdown and add it to the doc. If dividers=True, place a rule
    before each main (H2) section for clean visual separation."""
    lines = markdown_text.split("\n")
    seen_h2 = False
    i, n = 0, len(lines)
    while i < n:
        raw = lines[i]
        s = raw.strip()

        if s.startswith("```"):
            i += 1
            block = []
            while i < n and not lines[i].strip().startswith("```"):
                block.append(lines[i]); i += 1
            i += 1
            _code(doc, block)
            continue

        if s.startswith("|") and i + 1 < n and _is_sep(lines[i + 1]):
            rows = [_row_cells(s)]
            i += 2
            while i < n and lines[i].strip().startswith("|"):
                if not _is_sep(lines[i]):
                    rows.append(_row_cells(lines[i]))
                i += 1
            _table(doc, rows)
            continue

        if not s:
            i += 1
            continue

        if re.match(r"^(\*\*\*+|---+|___+)$", s):
            i += 1  # skip raw Markdown rules; we use styled dividers instead
            continue

        m = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m:
            level = len(m.group(1))
            if dividers and level == 2:
                if seen_h2:
                    _divider(doc)
                seen_h2 = True
            _heading(doc, m.group(2), level)
            i += 1
            continue

        if re.match(r"^[-*]\s+", s):
            p = doc.add_paragraph(style="List Bullet")
            p.paragraph_format.space_after = Pt(2)
            _inline(p, re.sub(r"^[-*]\s+", "", s))
            i += 1
            continue

        if re.match(r"^\d+\.\s+", s):
            p = doc.add_paragraph(style="List Number")
            p.paragraph_format.space_after = Pt(2)
            _inline(p, re.sub(r"^\d+\.\s+", "", s))
            i += 1
            continue

        if s.startswith(">"):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.3)
            _inline(p, s.lstrip("> ").strip(), color=GREY)
            i += 1
            continue

        p = doc.add_paragraph()
        _inline(p, s)
        i += 1


def brief_to_docx(markdown_text, company, out_path, overview=None):
    doc = Document()
    _base(doc)
    _page_numbers(doc)

    # ---- title page ----
    label = doc.add_paragraph(); label.alignment = WD_ALIGN_PARAGRAPH.CENTER
    label.paragraph_format.space_before = Pt(130)
    r = label.add_run("AI PRE-SALES BRIEF")
    r.font.name = FONT; r.font.size = Pt(13); r.bold = True; r.font.color.rgb = ACCENT
    title = doc.add_paragraph(); title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = title.add_run(company)
    r.font.name = FONT; r.font.size = Pt(30); r.bold = True; r.font.color.rgb = NAVY
    sub = doc.add_paragraph(); sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = sub.add_run(datetime.date.today().strftime("%B %d, %Y") + "    |    Confidential - For Discussion")
    r.font.size = Pt(10); r.italic = True; r.font.color.rgb = GREY; r.font.name = FONT
    doc.add_page_break()

    # ---- one-page executive overview (optional) ----
    if overview:
        _render(doc, overview, dividers=False)
        doc.add_page_break()

    # ---- full brief, with section dividers ----
    _render(doc, markdown_text, dividers=True)

    doc.save(out_path)
    return out_path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python3 exporter.py <path-to-brief.md> [--no-overview]")
    md_path = sys.argv[1]
    with open(md_path, "r", encoding="utf-8") as f:
        text = f.read()
    company = md_path.split("brief_")[-1].rsplit("_", 1)[0].replace("_", " ") if "brief_" in md_path else "Company"

    overview = None
    if "--no-overview" not in sys.argv:
        try:
            import agents
            overview = agents.executive_overview(company, text)
        except Exception as e:
            print(f"(overview skipped: {e})")

    out = md_path.rsplit(".", 1)[0] + ".docx"
    brief_to_docx(text, company, out, overview=overview)
    print("Saved:", out)
