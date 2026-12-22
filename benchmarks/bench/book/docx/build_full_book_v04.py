"""Assemble the full book draft v0.4: Chapter 1 revised (with all v0.3 figures) + new Chapter 2.

Target: CWE_v0.3_ch1rev_04v2_09pending_10v3_tab11.docx (full book, Ch1 revised, all figures 1 to 26).
In Chapter 2:
  - old 2.1 intro, 2.1.1 (old Fig 13 v1) and old 2.2 Turbulence modelling (old Figs 16 to 18) are replaced by
    the new Sections 2.1, 2.2, 2.3 (docx made by pandoc from book/ch2/*.md);
  - old 2.1.2 Numerical methods -> 2.4, old 2.3 -> 2.5, old 2.4 -> 2.6, old 2.5 -> 2.7 (text and figures unchanged).
Everything else is copied unchanged. The static TOC is not updated: in Word, right-click it and Update field.
Usage: python build_full_book_v04.py"""
import copy
import os
import re
import zipfile
from lxml import etree

BOOK = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
TARGET = BOOK + "/docx/CWE_v0.3_ch1rev_04v2_09pending_10v3_tab11.docx"
SECTIONS = [BOOK + "/docx/CWE_v0.4_ch2_1_text_v1.docx",
            BOOK + "/docx/CWE_v0.4_ch2_2_text_v1.docx",
            BOOK + "/docx/CWE_v0.4_ch2_3_text_v1.docx"]
OUT = BOOK + "/docx/CWE_v0.4_full_book_ch1rev_ch2new.docx"

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
WP = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
PR = "http://schemas.openxmlformats.org/package/2006/relationships"
NS = {"w": W, "r": R, "wp": WP}
RENAME = {"2.1.2 Numerical methods": "2.4 Numerical methods",
          "2.3 Spatial and temporal discretization schemes": "2.5 Spatial and temporal discretization schemes",
          "2.4 Boundary conditions": "2.6 Boundary conditions",
          "2.5 Practical OpenFOAM setups": "2.7 Practical OpenFOAM setups"}


def q(tag):
    p, t = tag.split(":")
    return "{%s}%s" % (NS[p], t)


def ptext(el):
    return "".join(el.itertext()) if el.tag == q("w:p") else ""


def pstyle(el):
    s = el.find("w:pPr/w:pStyle", NS)
    return s.get(q("w:val")) if s is not None else ""


zt = zipfile.ZipFile(TARGET)
files = {n: zt.read(n) for n in zt.namelist()}
doc = etree.fromstring(files["word/document.xml"])
body = doc.find("w:body", NS)
rels = etree.fromstring(files["word/_rels/document.xml.rels"])
styles = etree.fromstring(files["word/styles.xml"])
numbering = etree.fromstring(files["word/numbering.xml"])

kids = list(body)


def find(text_start, style=None):
    for i, el in enumerate(kids):
        if ptext(el).strip().startswith(text_start) and (style is None or pstyle(el) == style):
            return i
    raise SystemExit("not found: " + text_start)


i_old21 = find("2.1 Introduction to Computational Fluid Dynamics", "Heading2")
i_num = find("2.1.2 Numerical methods", "Heading3")
i_old22 = find("2.2 Turbulence modelling", "Heading2")
i_old23 = find("2.3 Spatial and temporal", "Heading2")
assert i_old21 < i_num < i_old22 < i_old23
remove = kids[i_old21:i_num] + kids[i_old22:i_old23]
anchor = kids[i_old21 - 1]  # last paragraph of the chapter introduction

# ids already used in the target
rid_max = max(int(m) for m in re.findall(r"rId(\d+)", files["word/_rels/document.xml.rels"].decode()))
style_ids = {s.get(q("w:styleId")) for s in styles.findall("w:style", NS)}
abs_ids = [int(a.get(q("w:abstractNumId"))) for a in numbering.findall("w:abstractNum", NS)]
num_ids = [int(n.get(q("w:numId"))) for n in numbering.findall("w:num", NS)]
next_abs, next_num = max(abs_ids + [0]) + 1, max(num_ids + [0]) + 1
bm_offset = 100000
inserted = []

for k, path in enumerate(SECTIONS, start=1):
    zs = zipfile.ZipFile(path)
    sdoc = etree.fromstring(zs.read("word/document.xml"))
    srels = {r.get("Id"): r for r in etree.fromstring(zs.read("word/_rels/document.xml.rels"))}
    sstyles = etree.fromstring(zs.read("word/styles.xml"))
    snum = etree.fromstring(zs.read("word/numbering.xml"))
    sbody = sdoc.find("w:body", NS)
    content = []
    for el in sbody:
        if el.tag == q("w:sectPr") or el.find(".//w:sectPr", NS) is not None:
            continue
        if el.tag == q("w:p") and pstyle(el) in ("Title", "Heading1"):
            continue
        content.append(copy.deepcopy(el))
    # relationships (images)
    rid_map = {}
    for el in content:
        for node in el.iter():
            for att in (q("r:embed"), q("r:id"), q("r:link")):
                old = node.get(att)
                if old is None:
                    continue
                if old not in rid_map:
                    rel = srels[old]
                    rid_max += 1
                    new = "rId%d" % rid_max
                    tgt = rel.get("Target")
                    if rel.get("TargetMode") != "External":
                        src_name = "word/" + tgt
                        new_tgt = "media/ch2s%d_%s" % (k, os.path.basename(tgt))
                        files["word/" + new_tgt] = zs.read(src_name)
                        tgt = new_tgt
                    nr = etree.SubElement(rels, "{%s}Relationship" % PR)
                    nr.set("Id", new)
                    nr.set("Type", rel.get("Type"))
                    nr.set("Target", tgt)
                    if rel.get("TargetMode"):
                        nr.set("TargetMode", rel.get("TargetMode"))
                    rid_map[old] = new
                node.set(att, rid_map[old])
    # styles missing in the target
    for s in sstyles.findall("w:style", NS):
        sid = s.get(q("w:styleId"))
        if sid not in style_ids:
            styles.append(copy.deepcopy(s))
            style_ids.add(sid)
    # numbering (lists)
    num_map = {}
    snums = {n.get(q("w:numId")): n for n in snum.findall("w:num", NS)}
    sabs = {a.get(q("w:abstractNumId")): a for a in snum.findall("w:abstractNum", NS)}
    for el in content:
        for nid in el.iter(q("w:numId")):
            old = nid.get(q("w:val"))
            if old == "0":
                continue
            if old not in num_map:
                n = snums[old]
                a = copy.deepcopy(sabs[n.find("w:abstractNumId", NS).get(q("w:val"))])
                a.set(q("w:abstractNumId"), str(next_abs))
                for nsid in a.findall("w:nsid", NS):
                    a.remove(nsid)
                last_abs = numbering.findall("w:abstractNum", NS)[-1]
                last_abs.addnext(a)
                nn = etree.Element(q("w:num"))
                numbering.findall("w:num", NS)[-1].addnext(nn)
                nn.set(q("w:numId"), str(next_num))
                ea = etree.SubElement(nn, q("w:abstractNumId"))
                ea.set(q("w:val"), str(next_abs))
                num_map[old] = str(next_num)
                next_abs += 1
                next_num += 1
            nid.set(q("w:val"), num_map[old])
    # bookmarks: unique ids
    for el in content:
        for tag in ("w:bookmarkStart", "w:bookmarkEnd"):
            for b in el.iter(q(tag)):
                b.set(q("w:id"), str(int(b.get(q("w:id"))) + bm_offset))
    bm_offset += 10000
    inserted += content
    print("section %d: %d elements, %d images, %d lists" % (k, len(content), len(rid_map), len(num_map)))

# splice
for el in reversed(inserted):
    anchor.addnext(el)
for el in remove:
    body.remove(el)

# renumber old sections 2.4 to 2.7
for el in body:
    if el.tag != q("w:p"):
        continue
    t = ptext(el).strip()
    if t in RENAME:
        ts = el.findall(".//w:t", NS)
        ts[0].text = RENAME[t]
        for x in ts[1:]:
            x.text = ""
        if pstyle(el) == "Heading3":
            el.find("w:pPr/w:pStyle", NS).set(q("w:val"), "Heading2")
        print("renamed:", t, "->", RENAME[t])

# unique drawing ids
for n, d in enumerate(body.iter(q("wp:docPr")), start=1):
    d.set("id", str(n))

files["word/document.xml"] = etree.tostring(doc, xml_declaration=True, encoding="UTF-8", standalone=True)
files["word/_rels/document.xml.rels"] = etree.tostring(rels, xml_declaration=True, encoding="UTF-8", standalone=True)
files["word/styles.xml"] = etree.tostring(styles, xml_declaration=True, encoding="UTF-8", standalone=True)
files["word/numbering.xml"] = etree.tostring(numbering, xml_declaration=True, encoding="UTF-8", standalone=True)

# png content type and update fields on open
ct = files["[Content_Types].xml"].decode()
if 'Extension="png"' not in ct:
    ct = ct.replace("<Default ", '<Default Extension="png" ContentType="image/png"/><Default ', 1)
files["[Content_Types].xml"] = ct.encode()

with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as zo:
    for n in zt.namelist():
        zo.writestr(n, files.pop(n))
    for n, data in files.items():
        zo.writestr(n, data)
print("wrote", OUT, "removed old elements:", len(remove))
