"""Highlight whole sentences in yellow in a .docx.
Usage: python3 hl_sentences.py IN.docx OUT.docx SENTENCES.txt (one sentence per line)."""
import html, re, sys, zipfile
sys.path.insert(0, __import__("os").path.dirname(__file__))
from mark_changes import PAR, hl_rpr

RUNX = re.compile(r"<w:r(?:\s[^>]*)?>(?:(<w:rPr>.*?</w:rPr>))?<w:t(?:\s[^>]*)?>([^<]*)</w:t></w:r>", re.S)

def mk(rpr, txt):
    return '<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>' % (rpr, html.escape(txt, quote=False))

def do_par(p, sents, found):
    runs = list(RUNX.finditer(p))
    text = "".join(html.unescape(m.group(2)) for m in runs)
    spans = []
    for s in sents:
        i = text.find(s)
        if i >= 0:
            spans.append((i, i + len(s))); found.add(s)
    if not spans:
        return p
    out, last, pos = [], 0, 0
    for m in runs:
        rpr = m.group(1) or ""
        t = html.unescape(m.group(2)); a, b = pos, pos + len(t); pos = b
        cuts = sorted({a, b} | {x for sp in spans for x in sp if a < x < b})
        pieces = []
        for c0, c1 in zip(cuts, cuts[1:]):
            inside = any(s0 <= c0 and c1 <= s1 for s0, s1 in spans)
            pieces.append(mk(hl_rpr(rpr) if inside else rpr, t[c0 - a:c1 - a]))
        out.append(p[last:m.start()]); out.append("".join(pieces)); last = m.end()
    out.append(p[last:])
    return "".join(out)

def main(src, dst, sfile):
    sents = [l.strip() for l in open(sfile) if l.strip()]
    zin = zipfile.ZipFile(src); found = set()
    xml = zin.read("word/document.xml").decode("utf8")
    xml = PAR.sub(lambda m: do_par(m.group(0), sents, found), xml)
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for it in zin.infolist():
            zout.writestr(it, xml.encode("utf8") if it.filename == "word/document.xml" else zin.read(it.filename))
    missing = [s for s in sents if s not in found]
    print("highlighted %d of %d sentences" % (len(found), len(sents)), *missing, sep="\n")

if __name__ == "__main__":
    main(*sys.argv[1:4])
