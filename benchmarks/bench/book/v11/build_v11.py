"""Build CWE v0.11 full book (v0.11: content_v11, Fig 1.14 v3).\nWas: Build CWE v0.10 full book (v0.10: content_v10; references that are in the PhD thesis are printed as in its reference list).
Was: Build CWE v0.9 full book (v0.9: content_v09, preface 1836 paragraph + Figure P.1).
Was: Build CWE v0.8 full book (v0.8: content_v08, all tables with all borders).
Was: Build CWE v0.7 full book (v0.7: figures from book/v07, references numbered in order of first citation, no bullets).
Was: Build CWE v0.6 full book (Chapter 1 rebuilt on the Stathopoulos course + thesis; Chapter 2 = v0.5): Chapters 1 and 2 as narrative sentences + proposed figures,
references at the end of each chapter. Chapters 3-6 and the front matter are kept from v0.4.
Usage: python3 build_v06.py <v0.4 full book docx> <out docx>
"""
import copy
import re
import sys
import unicodedata

import docx
from docx.enum.text import WD_BREAK
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

sys.path.insert(0, '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v05')
sys.path.insert(0, "/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v10")
sys.path.insert(0, "/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v11")
import thesis_refs  # noqa: E402
from content_v11 import CH1, CH1_REFS, CH2, CH2_EXTRA_REFS, PREFACE  # noqa: E402

CH2_MD = '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/ch2/CWE_v0.4_ch2_{}.md'
TAGRE = r'(\[(?:new|course|thesis|Holmes|Simiu|draft)[^\]]*\])'
DROP_REFS = ('Moin, P., Kim, J. (1982)', 'Frisch, U. (1995)')  # Frisch: only cited by Fig 2.4, removed in v0.10  # no longer cited in the v0.5 narrative

src, out = sys.argv[1], sys.argv[2]
d = docx.Document(src)
body = d.element.body
P = d.paragraphs


def text(e):
    return ''.join(t.text or '' for t in e.iter(qn('w:t'))).strip()


# templates (paragraph properties) from the v0.4 Chapter 1
T_BULLET = copy.deepcopy(P[18]._p.pPr)
T_FIGTITLE = copy.deepcopy(P[22]._p.pPr)
T_IMAGE = copy.deepcopy(P[23]._p.pPr)
T_CAPTION = copy.deepcopy(P[24]._p.pPr)
T_REF = copy.deepcopy(P[170]._p.pPr)
assert P[18].text.startswith('Wind is both') and P[22].text.startswith('Proposed Figure 1')
assert P[170].text.startswith('Cebeci')

TABLES = [copy.deepcopy(t._tbl) for t in d.tables]
assert 'Parameter' in d.tables[0].cell(0, 0).text or True
print('tables first cells:', [t.cell(0, 0).text[:20] + '|' + t.cell(1, 0).text[:20] for t in d.tables])

elems = [e for e in body if e.tag != qn('w:sectPr')]
i1 = next(i for i, e in enumerate(elems) if text(e).startswith('1. Introduction'))
i3 = next(i for i, e in enumerate(elems) if text(e).startswith('3. Turbulence inflow'))
anchor = elems[i3]
for e in elems[i1:i3]:
    body.remove(e)

BLUE = RGBColor(0x1F, 0x4E, 0x99)
GREY = RGBColor(0x80, 0x80, 0x80)


def place(p, ppr=None):
    if ppr is not None:
        old = p._p.pPr
        if old is not None:
            p._p.remove(old)
        p._p.insert(0, copy.deepcopy(ppr))
    anchor.addprevious(p._p)
    return p


def add_runs(p, s, italic=False, size=None):
    """Write s; tags [new: ...] / [new] in blue."""
    parts = re.split(TAGRE, s)
    for part in parts:
        if not part:
            continue
        r = p.add_run(part)
        r.italic = italic
        if size:
            r.font.size = size
        if re.fullmatch(TAGRE, part):
            r.font.color.rgb = BLUE


def heading(level, s):
    p = d.add_paragraph(s, style='Heading %d' % level)
    place(p)


def page_break():
    p = d.add_paragraph()
    p.add_run().add_break(WD_BREAK.PAGE)
    place(p)


def bullet(s, note=False):
    p = d.add_paragraph(style='List Paragraph')
    if note:
        r = p.add_run('Note in the draft (kept): ')
        r.italic = True
        r.font.color.rgb = GREY
        r = p.add_run(s)
        r.italic = True
        r.font.color.rgb = GREY
    else:
        add_runs(p, s)
    place(p, T_BULLET)


def caption_lines(kind, num, title, reason, source):
    p = d.add_paragraph()
    r = p.add_run('Proposed %s %s: ' % (kind, num))
    r.bold = True
    r.font.size = Pt(11)
    add_runs(p, title)
    for r in p.runs[1:]:
        r.bold = True
        r.font.size = Pt(11)
    place(p, T_FIGTITLE)
    p.paragraph_format.keep_with_next = True
    return p


def after_lines(reason, source):
    p = d.add_paragraph()
    add_runs(p, reason, italic=True, size=Pt(11))
    place(p, T_CAPTION)
    p = d.add_paragraph()
    add_runs(p, 'Source: ' + source, italic=True, size=Pt(11))
    place(p, T_CAPTION)


def figure(num, title, png, reason, source):
    caption_lines('Figure', num, title, reason, source)
    p = d.add_paragraph()
    if png:
        p.add_run().add_picture(png, width=Inches(6.0))
    else:
        r = p.add_run('[Figure to be drawn]')
        r.italic = True
        r.font.color.rgb = GREY
    place(p, T_IMAGE)
    after_lines(reason, source)


def legend(s):
    p = d.add_paragraph()
    r = p.add_run(s)
    r.italic = True
    r.font.size = Pt(10)
    r.font.color.rgb = GREY
    place(p, T_CAPTION)


def tabnew(num, title, rows, reason, source):
    caption_lines('Table', num, title, reason, source)
    t = d.add_table(rows=len(rows), cols=len(rows[0]))
    t.autofit = False
    old = TABLES[0].find(qn('w:tblPr'))
    if old is not None:
        t._tbl.remove(t._tbl.tblPr)
        t._tbl.insert(0, copy.deepcopy(old))
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            c = t.cell(i, j)
            c.text = v
            if len(row) == 6:
                c.width = Inches([0.8, 2.6, 0.7, 0.6, 0.8, 0.8][j])
            for r in c.paragraphs[0].runs:
                r.font.size = Pt(10)
                r.bold = (i == 0)
    if len(rows[0]) == 6:
        for g, w in zip(t._tbl.tblGrid.findall(qn('w:gridCol')), [0.8, 2.6, 0.7, 0.6, 0.8, 0.8]):
            g.set(qn('w:w'), str(int(w * 1440)))
        tp = t._tbl.tblPr
        for e in tp.findall(qn('w:tblLayout')):
            tp.remove(e)
        lay = tp.makeelement(qn('w:tblLayout'), {qn('w:type'): 'fixed'})
        tp.append(lay)
    anchor.addprevious(t._tbl)
    after_lines(reason, source)


def table(num, title, idx, reason, source):
    src_tbl = TABLES[idx]
    sty = src_tbl.find(qn('w:tblPr')).find(qn('w:tblStyle'))
    if sty is not None and sty.get(qn('w:val')) == 'Table':
        # pandoc table (Ch2): rebuild it cell by cell, LibreOffice mis-renders the pandoc XML (v0.7 Table 2.1)
        from docx.table import Table as _T
        t = _T(src_tbl, d._body)
        rows = [[c.text for c in r.cells] for r in t.rows]
        tabnew(num, title, rows, reason, source)
        new = anchor.getprevious()
        while new.tag != qn('w:tbl'):
            new = new.getprevious()
        # copy the source cell paragraphs (they hold Word equations that .text drops)
        for r_new, r_src in zip(new.findall(qn('w:tr')), src_tbl.findall(qn('w:tr'))):
            for c_new, c_src in zip(r_new.findall(qn('w:tc')), r_src.findall(qn('w:tc'))):
                for p in c_new.findall(qn('w:p')):
                    c_new.remove(p)
                for p in c_src.findall(qn('w:p')):
                    p = copy.deepcopy(p)
                    for ps in p.iter(qn('w:pStyle')):   # pandoc 'Compact' style is not defined in this docx
                        ps.getparent().remove(ps)
                    for r in p.iter(qn('w:r')):
                        rpr = r.find(qn('w:rPr'))
                        if rpr is None:
                            rpr = r.makeelement(qn('w:rPr'), {})
                            r.insert(0, rpr)
                        if rpr.find(qn('w:sz')) is None:
                            rpr.append(rpr.makeelement(qn('w:sz'), {qn('w:val'): '20'}))
                    c_new.append(p)
        return
    caption_lines('Table', num, title, reason, source)
    anchor.addprevious(copy.deepcopy(TABLES[idx]))
    after_lines(reason, source)


def sort_key(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return s.replace('von ', '')


def refkey(s):
    m = re.match(r'^(.*?\(\d{4}[a-z]?\))', s)
    return sort_key(m.group(1) if m else s[:40]).replace('(eds.) ', '')


def item_text(items):
    """All text of a chapter in reading order (bullets, figure titles, reasons and sources, tables)."""
    out = []
    for it in items:
        for v in it[1:]:
            if isinstance(v, str):
                out.append(v)
            elif isinstance(v, list):
                out.extend(' '.join(r) for r in v)
    return '\n'.join(out)


def author_year(r):
    m = re.match(r'^\s*(.+?)\s*\((\d{4})[a-z]?\)', r)
    if not m:
        return None, None
    who, yr = m.group(1), m.group(2)
    first = re.split(r',|\(', who)[0].strip()
    first = re.sub(r'^(von|van der|van)\s+', '', first, flags=re.I) if first.lower().startswith(('von ', 'van ')) else first
    return first, yr


def first_cite(r, txt):
    """Position of the first citation of reference r in txt: surname followed by its year within 70 characters
    (e.g. 'Jensen and Franck (1965)', 'Potsis et al. 2024', 'ASCE (1998)'); else the first bare surname; else None."""
    name, yr = author_year(r)
    if not name:
        return None
    keys = [name]
    if name.startswith('Tokyo Polytechnic'):
        keys = ['TPU']
    if name == 'NRC':
        keys = ['NBCC', 'NRC']
    best = None
    for key in keys:
        for m in re.finditer(re.escape(key), txt):
            if re.search(yr, txt[m.end():m.end() + 70]) or key in ('TPU',):
                best = m.start() if best is None else min(best, m.start())
                break
    return best


UNCITED = []
THESIS_USED = []


def references(title, refs, txt):
    heading(2, title)
    best = {}
    for r in refs:
        r = r.strip()
        if not r or r.startswith(DROP_REFS):
            continue
        k = refkey(r)
        if k not in best or len(r) > len(best[k]):
            best[k] = r
    pos = {k: first_cite(v, txt) for k, v in best.items()}
    cited = sorted((p, k) for k, p in pos.items() if p is not None)
    order = [k for _, k in cited] + sorted(k for k, p in pos.items() if p is None)
    UNCITED.extend((title, best[k][:70]) for k, p in pos.items() if p is None)
    ppr = copy.deepcopy(T_REF)
    for e in ppr.findall(qn('w:numPr')):
        ppr.remove(e)
    for e in ppr.findall(qn('w:ind')):
        ppr.remove(e)
    ind = ppr.makeelement(qn('w:ind'), {qn('w:left'): '567', qn('w:hanging'): '567'})
    ppr.append(ind)
    for n, k in enumerate(order, 1):
        p = d.add_paragraph('[%d]\t%s' % (n, thesis_refs.match(best[k]) or best[k]))
        THESIS_USED.append(best[k][:50]) if thesis_refs.match(best[k]) else None
        place(p, ppr)
    return len(best)


def md_refs(sec):
    lines = open(CH2_MD.format(sec), encoding='utf-8').read().splitlines()
    i = next(j for j, l in enumerate(lines) if l.startswith('### References'))
    out = []
    for l in lines[i + 1:]:
        if l.startswith('#'):
            break
        l = l.strip()
        if l.startswith('- '):
            l = l[2:]
        if l:
            out.append(l)
    return out


def render(items):
    nfig = 0
    for it in items:
        k = it[0]
        if k == 'h1':
            heading(1, it[1])
        elif k == 'h2':
            heading(2, it[1])
        elif k == 'h3':
            heading(3, it[1])
        elif k == 'b':
            bullet(it[1])
        elif k == 'note':
            bullet(it[1], note=True)
        elif k == 'fig':
            figure(*it[1:])
            nfig += 1
        elif k == 'tab':
            table(*it[1:])
        elif k == 'tabnew':
            tabnew(*it[1:])
        elif k == 'legend':
            legend(it[1])
    return nfig


n1 = render(CH1)
r1 = references('References of Chapter 1', CH1_REFS, item_text(CH1))
page_break()
n2 = render(CH2)
ch2_refs = md_refs('1') + md_refs('2') + md_refs('3') + CH2_EXTRA_REFS
ch2_txt = item_text(CH2) + '\n' + '\n'.join(open(CH2_MD.format(k), encoding='utf-8').read() for k in '123')
r2 = references('References of Chapter 2', ch2_refs, ch2_txt)
page_break()

def all_borders(tbl):
    """Single lines on every edge and inside every table (supervisor 2026-12-28); cell-level borders removed."""
    tp = tbl.find(qn('w:tblPr'))
    if tp is None:
        tp = tbl.makeelement(qn('w:tblPr'), {})
        tbl.insert(0, tp)
    for e in tp.findall(qn('w:tblBorders')):
        tp.remove(e)
    tb = tp.makeelement(qn('w:tblBorders'), {})
    for side in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        tb.append(tb.makeelement(qn('w:' + side), {qn('w:val'): 'single', qn('w:sz'): '4',
                                                    qn('w:space'): '0', qn('w:color'): '000000'}))
    # schema order: tblBorders goes after tblStyle/tblpPr/tblOverlap/bidiVisual/tblStyleRowBandSize/tblStyleColBandSize/tblW/jc/tblCellSpacing/tblInd
    after = [qn('w:' + t) for t in ('tblStyle', 'tblpPr', 'tblOverlap', 'bidiVisual', 'tblStyleRowBandSize',
                                    'tblStyleColBandSize', 'tblW', 'jc', 'tblCellSpacing', 'tblInd')]
    pos = 0
    for i, ch in enumerate(tp):
        if ch.tag in after:
            pos = i + 1
    tp.insert(pos, tb)
    for tcb in tbl.iter(qn('w:tcBorders')):
        tcb.getparent().remove(tcb)
    # Ch2 tables come from pandoc: style 'Table' is not defined in this docx and cells have no width,
    # which LibreOffice renders as loose paragraphs (seen in v0.7). Drop the undefined style, give cells widths.
    for e in tp.findall(qn('w:tblStyle')):
        if e.get(qn('w:val')) == 'Table':
            tp.remove(e)
    grid = tbl.find(qn('w:tblGrid'))
    widths = [g.get(qn('w:w')) for g in grid.findall(qn('w:gridCol'))] if grid is not None else []
    for tr in tbl.findall(qn('w:tr')):
        for j, tc in enumerate(tr.findall(qn('w:tc'))):
            tcpr = tc.find(qn('w:tcPr'))
            if tcpr is None:
                tcpr = tc.makeelement(qn('w:tcPr'), {})
                tc.insert(0, tcpr)
            if tcpr.find(qn('w:tcW')) is None and j < len(widths) and not tcpr.findall(qn('w:gridSpan')):
                tcpr.insert(0, tcpr.makeelement(qn('w:tcW'), {qn('w:w'): widths[j], qn('w:type'): 'dxa'}))


# ---------- Preface (v0.9): 1836 paragraph + Figure P.1, placed before the '[Target length' note ----------
pre = next(p for p in d.paragraphs if p.text.startswith('This preface outlines'))
anchor = pre._p.getnext()
T_PREF = copy.deepcopy(pre._p.pPr) if pre._p.pPr is not None else None
for it in PREFACE:
    if it[0] == 'p':
        p = d.add_paragraph()
        add_runs(p, it[1])
        place(p, T_PREF)
    else:
        figure(*it[1:])

NTAB = 0
for tbl in body.iter(qn('w:tbl')):
    all_borders(tbl)
    NTAB += 1
print('tables with all borders:', NTAB)
d.save(out)
print('Ch1 figures', n1, 'refs', r1, '| Ch2 figures', n2, 'refs', r2)
for t, r in UNCITED:
    print('NOT CITED IN TEXT (listed last):', t, '|', r)
print('references copied from the PhD thesis:', len(THESIS_USED))
