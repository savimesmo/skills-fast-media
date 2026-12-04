"""Converte os .md de fontes/ em .docx editáveis em docx/ (títulos, listas, tabelas, negrito, código).
Uso: python -I md2docx.py [arquivo.md ...]   (sem argumentos: converte tudo em fontes/)
"""
import os, re, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "fontes")
OUT = os.path.join(HERE, "docx")
INLINE = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`)")


def runs(par, text):
    for part in INLINE.split(text):
        if not part:
            continue
        if part.startswith("**"):
            r = par.add_run(part[2:-2]); r.bold = True
        elif part.startswith("`"):
            r = par.add_run(part[1:-1]); r.font.name = "Consolas"; r.font.size = Pt(9.5)
        else:
            par.add_run(part)


def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), color)
    tcPr.append(shd)


def build(md_path):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.2); sec.top_margin = sec.bottom_margin = Cm(2)
    st = doc.styles["Normal"]; st.font.name = "Arial"; st.font.size = Pt(10.5)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    for name, size in (("Heading 1", 17), ("Heading 2", 13), ("Heading 3", 11.5)):
        h = doc.styles[name]; h.font.name = "Arial"; h.font.size = Pt(size); h.font.bold = True; h.font.color.rgb = RGBColor(0x1F, 0x2A, 0x44)
        h.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    lines = open(md_path, encoding="utf-8").read().splitlines()
    i = 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1; continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            n = max(len(r) for r in rows)
            t = doc.add_table(rows=len(rows), cols=n); t.style = "Table Grid"
            for ri, r in enumerate(rows):
                for ci in range(n):
                    cell = t.cell(ri, ci); cell.text = ""
                    p = cell.paragraphs[0]; runs(p, r[ci] if ci < len(r) else "")
                    for rr in p.runs:
                        rr.font.size = Pt(9.5)
                        if ri == 0: rr.bold = True
                    if ri == 0: shade(cell, "E6EAF2")
            doc.add_paragraph()
            continue
        m = re.match(r"(#{1,3})\s+(.*)", ln)
        if m:
            doc.add_heading(m.group(2), level=len(m.group(1))); i += 1; continue
        m = re.match(r"(\s*)[-*]\s+(.*)", ln)
        if m:
            p = doc.add_paragraph(style="List Bullet 2" if len(m.group(1)) >= 2 else "List Bullet"); runs(p, m.group(2)); i += 1; continue
        m = re.match(r"(\s*)\d+\.\s+(.*)", ln)
        if m:
            p = doc.add_paragraph(style="List Number"); runs(p, m.group(2)); i += 1; continue
        if ln.startswith(">"):
            p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.6); runs(p, ln.lstrip("> ")); i += 1; continue
        p = doc.add_paragraph(); runs(p, ln); i += 1
    os.makedirs(OUT, exist_ok=True)
    out = os.path.join(OUT, os.path.splitext(os.path.basename(md_path))[0] + ".docx")
    doc.save(out)
    return out


if __name__ == "__main__":
    files = sys.argv[1:] or [os.path.join(SRC, f) for f in sorted(os.listdir(SRC)) if f.endswith(".md")]
    for f in files:
        print(build(f))
