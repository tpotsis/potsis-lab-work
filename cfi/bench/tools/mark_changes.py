"""Highlight in yellow every word of NEW.docx that is new or changed compared with OLD.docx.

Usage: python3 mark_changes.py OLD.docx NEW.docx OUT.docx

Word-level diff (difflib) over the body text of both files. Only document.xml is
compared (comments, headers and deleted tracked text are ignored). Inserted and
replaced words in NEW are highlighted; deleted text is not shown.
"""
import html
import re
import sys
import zipfile
from difflib import SequenceMatcher

PAR = re.compile(r"<w:p(?:\s[^>]*)?>.*?</w:p>", re.S)
RUN = re.compile(r"<w:r(?:\s[^>]*)?>(.*?)</w:r>", re.S)
SIMPLE = re.compile(r"^(<w:rPr>.*?</w:rPr>)?<w:t(?:\s[^>]*)?>([^<]*)</w:t>$", re.S)
WT = re.compile(r"<w:t(?:\s[^>]*)?>([^<]*)</w:t>")
TOK = re.compile(r"\w+|\s+|[^\w\s]")
HL = '<w:highlight w:val="yellow"/>'
AFTER_HL = ("w:u", "w:effect", "w:bdr", "w:shd", "w:fitText", "w:vertAlign", "w:rtl",
            "w:cs", "w:em", "w:lang", "w:eastAsianLayout", "w:specVanish", "w:oMath")


def norm(s):
    return s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')


def doc_text(xml):
    """Body text, paragraphs joined by newline (same walk as used for marking)."""
    out = []
    for pm in PAR.finditer(xml):
        out.append("".join(html.unescape(t) for r in RUN.finditer(pm.group(0)) for t in WT.findall(r.group(1))))
    return "\n".join(out)


def hl_rpr(rpr):
    if HL in rpr:
        return rpr
    if not rpr:
        return "<w:rPr>" + HL + "</w:rPr>"
    inner = rpr[len("<w:rPr>"):-len("</w:rPr>")]
    inner = re.sub(r'<w:highlight [^>]*/>', "", inner)
    pos = len(inner)
    for tag in AFTER_HL:
        m = re.search("<" + tag + r"[\s/>]", inner)
        if m and m.start() < pos:
            pos = m.start()
    return "<w:rPr>" + inner[:pos] + HL + inner[pos:] + "</w:rPr>"


def main(old, new, out):
    old_xml = zipfile.ZipFile(old).read("word/document.xml").decode()
    new_xml = zipfile.ZipFile(new).read("word/document.xml").decode()
    a = TOK.findall(norm(doc_text(old_xml)))
    new_text = doc_text(new_xml)
    b = TOK.findall(norm(new_text))
    assert "".join(b) == norm(new_text)

    # character mask over new_text: True = changed
    mask = [False] * len(new_text)
    starts, pos = [], 0
    for t in b:
        starts.append(pos)
        pos += len(t)
    sm = SequenceMatcher(None, [t.lower() if not t.isspace() else " " for t in a],
                         [t.lower() if not t.isspace() else " " for t in b], autojunk=False)
    changed_tok = [False] * len(b)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op in ("insert", "replace"):
            for j in range(j1, j2):
                changed_tok[j] = not b[j].isspace()
    # fill short unchanged gaps (up to 2 words, same paragraph) between changed tokens,
    # so that rewritten sentences read as one block
    idx = [j for j in range(len(b)) if changed_tok[j]]
    for p, q in zip(idx, idx[1:]):
        gap = b[p + 1:q]
        if any("\n" in t for t in gap):
            continue
        if sum(1 for t in gap if re.match(r"\w", t)) <= 2:
            for j in range(p + 1, q):
                changed_tok[j] = True
    for j, t in enumerate(b):
        if changed_tok[j]:
            for k in range(starts[j], starts[j] + len(t)):
                mask[k] = True

    cursor = [0]
    nwords = [0]

    def do_par(pm):
        def do_run(rm):
            body = rm.group(1)
            m = SIMPLE.match(body)
            if not m:
                texts = [html.unescape(t) for t in WT.findall(body)]
                n = sum(len(t) for t in texts)
                c0 = cursor[0]
                cursor[0] += n
                if n and any(mask[c0:c0 + n]):
                    rp = re.match(r"<w:rPr>.*?</w:rPr>", body, re.S)
                    if rp:
                        body = hl_rpr(rp.group(0)) + body[rp.end():]
                    else:
                        body = "<w:rPr>" + HL + "</w:rPr>" + body
                    return rm.group(0).replace(rm.group(1), body, 1)
                return rm.group(0)
            rpr, text = m.group(1) or "", html.unescape(m.group(2))
            c0 = cursor[0]
            cursor[0] += len(text)
            flags = mask[c0:c0 + len(text)]
            if not any(flags):
                return rm.group(0)
            segs, cur, cur_f = [], "", flags[0]
            for ch, f in zip(text, flags):
                if f != cur_f:
                    segs.append((cur, cur_f))
                    cur, cur_f = "", f
                cur += ch
            segs.append((cur, cur_f))
            nwords[0] += sum(len(re.findall(r"\w+", t)) for t, f in segs if f)
            return "".join("<w:r>" + (hl_rpr(rpr) if f else rpr) +
                           '<w:t xml:space="preserve">' + html.escape(t, quote=False) + "</w:t></w:r>"
                           for t, f in segs)

        res = RUN.sub(do_run, pm.group(0))
        cursor[0] += 1  # paragraph separator
        return res

    marked = PAR.sub(do_par, new_xml)
    assert cursor[0] == len(new_text) + 1, (cursor[0], len(new_text))

    zin = zipfile.ZipFile(new)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            buf = marked.encode() if item.filename == "word/document.xml" else zin.read(item.filename)
            zout.writestr(item, buf)
    tot = len([t for t in b if re.match(r"\w", t)])
    print(f"highlighted about {nwords[0]} of {tot} words")


if __name__ == "__main__":
    main(*sys.argv[1:4])
