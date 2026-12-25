"""Save Chapter 2 of the v0.4 full book unchanged as Chapter2_v1.00.docx.
Keeps the title page, removes front matter (TOC, Preface), Chapter 1 and Chapters 3-6.
Usage: python3 make_ch2_v100.py <v0.4 full book docx> <out docx>
"""
import sys
import docx
from docx.oxml.ns import qn

src, out = sys.argv[1], sys.argv[2]
d = docx.Document(src)
body = d.element.body
elems = [e for e in body if e.tag != qn('w:sectPr')]


def text(e):
    return ''.join(t.text or '' for t in e.iter(qn('w:t'))).strip()


def is_h1(e, start):
    if e.tag != qn('w:p'):
        return False
    ps = e.find(qn('w:pPr'))
    st = ps.find(qn('w:pStyle')) if ps is not None else None
    return st is not None and st.get(qn('w:val')) in ('Heading1', '1') and text(e).startswith(start)


i_toc = next(i for i, e in enumerate(elems) if is_h1(e, 'Table of Contents'))
i_ch2 = next(i for i, e in enumerate(elems) if is_h1(e, '2. Foundations'))
i_ch3 = next(i for i, e in enumerate(elems) if is_h1(e, '3. Turbulence'))
drop = elems[i_toc:i_ch2] + elems[i_ch3:]
for e in drop:
    body.remove(e)
d.save(out)
print('removed', len(drop), 'elements; kept Chapter 2 from', text(elems[i_ch2]))
