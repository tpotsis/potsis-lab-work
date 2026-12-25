"""Extract comments (with anchor text), highlighted runs and tracked changes from an unzipped docx."""
import sys, re
from xml.etree import ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
d = sys.argv[1]

def text(el):
    return "".join(t.text or "" for t in el.iter() if t.tag in (W + "t", W + "delText"))

# comments
coms = {}
try:
    croot = ET.parse(d + "/word/comments.xml").getroot()
    for c in croot.findall(W + "comment"):
        cid = c.get(W + "id")
        paras = ["".join(t.text or "" for t in p.iter(W + "t")) for p in c.iter(W + "p")]
        coms[cid] = (c.get(W + "author"), c.get(W + "date"), " / ".join(x for x in paras if x))
except FileNotFoundError:
    pass

root = ET.parse(d + "/word/document.xml").getroot()
body = root.find(W + "body")

# walk paragraphs; track open comment ranges; heading context
open_ranges = {}
anchors = {k: "" for k in coms}
heading = ""
highlights = []
changes = []
for p in body.iter(W + "p"):
    ptxt = text(p)
    sty = p.find(W + "pPr/" + W + "pStyle")
    if sty is not None and "eading" in (sty.get(W + "val") or ""):
        heading = ptxt[:80]
    for el in p.iter():
        if el.tag == W + "commentRangeStart":
            open_ranges[el.get(W + "id")] = True
        elif el.tag == W + "commentRangeEnd":
            open_ranges.pop(el.get(W + "id"), None)
        elif el.tag == W + "r":
            t = "".join(x.text or "" for x in el.findall(W + "t"))
            for cid in open_ranges:
                anchors[cid] = anchors.get(cid, "") + t
            hl = el.find(W + "rPr/" + W + "highlight")
            shd = el.find(W + "rPr/" + W + "shd")
            if hl is not None and t:
                highlights.append((heading, hl.get(W + "val"), t, ptxt))
        elif el.tag == W + "commentReference":
            cid = el.get(W + "id")
            if cid in coms and not anchors.get(cid):
                anchors[cid] = "(point) " + ptxt[:200]
        elif el.tag in (W + "ins", W + "del"):
            changes.append((heading, el.tag[len(W):], el.get(W + "author"), text(el)))
    # store heading for comments
    for cid in list(coms):
        pass

print("=== COMMENTS ===")
for cid, (a, dt, c) in coms.items():
    print(f"[{cid}] {a} {dt}\n  ANCHOR: {anchors.get(cid,'')[:400]}\n  COMMENT: {c}\n")

print("=== HIGHLIGHTS (merged by paragraph) ===")
last = None
for h, col, t, ptxt in highlights:
    key = (h, col, ptxt)
    if key != last:
        print(f"\n[{col}] §{h}\n  PARA: {ptxt[:600]}\n  HL: ", end="")
        last = key
    print(t, end="")
print()
print("=== TRACKED CHANGES ===")
for h, k, a, t in changes:
    if t.strip():
        print(f"§{h} {k} {a}: {t[:400]}")
