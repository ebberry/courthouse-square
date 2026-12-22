#!/usr/bin/env python3
# Build the Burton Inn lease document set, reusing the house document style
# (fonts, styles, markdown renderer, numbered footer) from build_lease_docs.py.
#
# The lease is one standalone document, burton-inn/lease.md: a whole-building,
# single-tenant lease that keeps the Two-Tier rent structure and the owner's
# standard protections but no longer incorporates the shared multi-tenant form
# (forms/two-tier-v2.1.md). The earlier three-section draft is kept in
# burton-inn/archive/two-tier-draft/.
#
# Output: burton-inn/lease.pdf

import re
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, PageBreak, CondPageBreak

import build_lease_docs as house
import lease_marks as marks

ROOT = house.ROOT
BDIR = ROOT + '/burton-inn'
STANDARD_FORM = ROOT + '/forms/two-tier-v2.1.md'   # Sections 2/3 & 3/3, Version 2.1


def version_of(md):
    """Pull 'Draft v0.7, July 14, 2026' out of the '**Draft v0.7 — July 14, 2026 — ...**' line."""
    m = re.search(r'\*\*(Draft v[\w.]+)\s+—\s+([^—*]+?)\s+—', md)
    return f'{m.group(1)}, {m.group(2)}' if m else 'Draft'


def check_glyphs(*mds):
    """Fail loudly if any character isn't in the body font (Libre Baskerville).
    Missing glyphs render as empty rectangles ('tofu') in the PDF. Soft
    dependency: skip with a warning if fontTools isn't installed."""
    try:
        from fontTools.ttLib import TTFont
    except ImportError:
        print('build_burton_lease: fontTools not installed; skipping glyph check '
              '(pip install fonttools to enable)')
        return
    import unicodedata
    cmap = TTFont(ROOT + '/fonts/LibreBaskerville-400.ttf').getBestCmap()
    missing = {ch for md in mds for ch in md if ord(ch) > 0x7F and ord(ch) not in cmap}
    if missing:
        lines = [f"  U+{ord(c):04X} {c!r}  {unicodedata.name(c, '?')}" for c in sorted(missing)]
        raise SystemExit("build_burton_lease: characters missing from Libre Baskerville "
                         "(would render as tofu). Replace them:\n" + "\n".join(lines))


def highlighted_story(md):
    """Render the lease with yellow numbers and blue blanks (see lease_marks.py)."""
    plain = house.inline

    def inline(text):
        return (plain(text).replace(marks.NUM, '<font backColor="#fff176">')
                           .replace(marks.BLANK, '<font backColor="#a9dcf5">')
                           .replace(marks.END, '</font>'))
    house.inline = inline
    try:
        return house.md_to_story(marks.mark_all(md))
    finally:
        house.inline = plain


def keep_headings(story):
    """Start a new page when a section heading would be stranded at the bottom."""
    out = []
    for f in story:
        if getattr(getattr(f, 'style', None), 'name', '') == 'h2':
            out.append(CondPageBreak(1.5 * inch))
        out.append(f)
    return out


def build(story, out, title, footer):
    doc = SimpleDocTemplate(out, pagesize=letter,
                            leftMargin=0.85 * inch, rightMargin=0.85 * inch,
                            topMargin=0.8 * inch, bottomMargin=0.8 * inch,
                            title=title)
    doc.build(story, canvasmaker=house.footer_canvas(footer))
    print('wrote', out)


if __name__ == '__main__':
    with open(BDIR + '/lease.md') as f:
        md = f.read()
    ver = version_of(md)
    check_glyphs(md)
    build(keep_headings(highlighted_story(md)), BDIR + '/lease.pdf',
          'The Burton Inn Lease',
          f'The Burton Inn Lease    {ver}')
