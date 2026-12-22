#!/usr/bin/env python3
# Build an editable Word (.docx) of the Burton Inn lease for redlining.
# Combines Section 1/3 (burton-inn/terms-sheet.md — Articles 1-9 + Exhibits A-J)
# and Sections 2/3 & 3/3 of the Two-Tier form (forms/two-tier-v2.1.md, reused
# verbatim) into one document, mirroring the merged lease.pdf. Uses real
# Word heading styles so the document is navigable and Track Changes works
# cleanly. Plain python-docx; absolute paths.
#
# Note: Sections 2/3 & 3/3 are the shared form — redline Section 1/3 (and its
# Exhibit H, Addendum) only and leave the form unchanged.

import os, re
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.text import WD_BREAK, WD_COLOR_INDEX
from docx.shared import Pt, RGBColor

import lease_marks as marks

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BDIR = ROOT + '/burton-inn'
INK = RGBColor(0x1E, 0x31, 0x28)   # match the PDF's deep evergreen headings


def add_marked(paragraph, text):
    """Add text as runs, highlighting the spans lease_marks.py marked."""
    colour, runs = None, []
    for part in re.split(f'([{marks.NUM}{marks.BLANK}{marks.END}])', text):
        if part == marks.NUM:
            colour = WD_COLOR_INDEX.YELLOW
        elif part == marks.BLANK:
            colour = WD_COLOR_INDEX.TURQUOISE
        elif part == marks.END:
            colour = None
        elif part:
            run = paragraph.add_run(part)
            if colour is not None:
                run.font.highlight_color = colour
            runs.append(run)
    return runs


def add_runs(paragraph, text):
    """Render inline **bold** and *italic* markdown into Word runs."""
    for i, chunk in enumerate(re.split(r'\*\*(.+?)\*\*', text)):
        if i % 2 == 1:
            for run in add_marked(paragraph, chunk):
                run.bold = True
        else:
            for j, sub in enumerate(re.split(r'(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)', chunk)):
                if not sub:
                    continue
                for run in add_marked(paragraph, sub):
                    if j % 2 == 1:
                        run.italic = True


def emit(doc, md, first):
    """Append one markdown document's blocks to the Word doc."""
    lines = md.split('\n')
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s == '':
            i += 1; continue
        if s == '---':                      # section divider — skip (headings carry structure)
            i += 1; continue
        if s.startswith('# '):              # document title
            if not first:
                doc.add_page_break()
            first = False
            doc.add_heading(s[2:].strip(), level=0)
            i += 1; continue
        if s.startswith('## '):
            doc.add_heading(s[3:].strip(), level=1)
            i += 1; continue
        if s.startswith('### '):
            doc.add_heading(s[4:].strip(), level=2)
            i += 1; continue
        if s.startswith('> '):              # applicability / note blockquote
            p = doc.add_paragraph(style='Intense Quote')
            add_runs(p, s[2:].strip())
            i += 1; continue
        if s.startswith('- '):              # bullet list
            while i < len(lines) and lines[i].strip().startswith('- '):
                p = doc.add_paragraph(style='List Bullet')
                add_runs(p, lines[i].strip()[2:])
                i += 1
            continue
        p = doc.add_paragraph()             # ordinary paragraph (incl. bold-lead fields)
        add_runs(p, s)
        i += 1
    return first


def style_document(doc):
    """Legal-document look: Times New Roman body, black serif headings."""
    normal = doc.styles['Normal']
    normal.font.name = 'Times New Roman'
    normal.font.size = Pt(11)
    for name in ('Title', 'Heading 1', 'Heading 2'):
        st = doc.styles[name]
        st.font.name = 'Times New Roman'
        st.font.color.rgb = INK
    # Centre the title block's header lines are left as-is; headings navigable via the styles.


if __name__ == '__main__':
    with open(BDIR + '/lease.md') as f:
        md = f.read()

    doc = Document()
    style_document(doc)
    emit(doc, marks.mark_all(md), first=True)

    out = BDIR + '/lease.docx'
    doc.save(out)
    print('wrote', out)
