"""Build CFI-formatted .docx files from the markdown drafts in this folder.

Usage (from any directory):
    python3 -I build_docx.py <build_dir> <out_dir>

Formatting follows the CFI CAMS guide (March 2026, section 6.2):
US Letter, single column, 1-inch margins, 12-pt black font, single spacing,
header "Concordia University | <section> | 48097", empty footer.
Tables use 11-pt text (check with OVPRII; enlarge to 12 pt if requested).
"""
import re
import subprocess
import sys
import zipfile
from pathlib import Path

PROJECT = "48097"
INSTITUTION = "Concordia University"

# (markdown source, output docx, header section title)
DOCS = [
    ("01_Project_Summary.md", "01_Project_Summary.docx", "Project summary"),
    ("02_Plain_Language_Summary.md", "02_Plain_Language_Summary.docx", "Plain language summary"),
    ("03_Assessment_Criteria.md", "03_Assessment_Criteria.docx", "Assessment criteria"),
    ("04_OM_Financial_Resources.md", "04_OM_Financial_Resources.docx", "Operation and maintenance (CAMS entry)"),
    ("05_Finance_Module.md", "05_Finance_Module.docx", "Finance module (CAMS entry)"),
    ("06_Renovation_Plans.md", "06_Renovation_Plans.docx", "Renovation plans"),
    ("07_Research_Security.md", "07_Research_Security.docx", "Research security (CAMS entry)"),
    ("08_Team_Reviewers_CVs.md", "08_Team_Reviewers_CVs.docx", "Team, reviewers and CVs (CAMS entry)"),
    ("09_Quebec_SiiR_PSOv3.md", "09_Quebec_SiiR_PSOv3.docx", "Demande SiiR PSOv3"),
]

FONT = '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="Times New Roman" w:cs="Times New Roman" />'


def set_style(styles, sid, ppr=None, rpr=None):
    """Replace pPr and/or rPr of a paragraph style."""
    m = re.search(r'<w:style [^>]*w:styleId="%s".*?</w:style>' % sid, styles, re.S)
    if not m:
        return styles
    block = m.group(0)
    new = block
    if ppr is not None:
        new = re.sub(r"<w:pPr>.*?</w:pPr>|<w:pPr\s*/>", "", new, flags=re.S)
        if "<w:rPr>" in new:  # pPr must precede rPr (ECMA-376)
            new = new.replace("<w:rPr>", "<w:pPr>%s</w:pPr><w:rPr>" % ppr, 1)
        else:
            new = new.replace("</w:style>", "<w:pPr>%s</w:pPr></w:style>" % ppr)
    if rpr is not None:
        new = re.sub(r"<w:rPr>.*?</w:rPr>|<w:rPr\s*/>", "", new, flags=re.S)
        new = new.replace("</w:style>", "<w:rPr>%s</w:rPr></w:style>" % rpr)
    return styles.replace(block, new)


def make_reference(build_dir):
    base = build_dir / "ref_base.docx"
    ref = build_dir / "reference.docx"
    data = subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"],
                          check=True, capture_output=True).stdout
    base.write_bytes(data)
    zin = zipfile.ZipFile(base)
    styles = zin.read("word/styles.xml").decode()
    # fonts and colours: Times New Roman, black
    styles = re.sub(r"<w:rFonts [^>]*/>", FONT, styles)
    styles = re.sub(r'<w:color w:val="[0-9A-Fa-f]{6}"[^>]*/>', '<w:color w:val="000000" />', styles)
    # default paragraph spacing: single line, 6 pt after
    styles = styles.replace('<w:spacing w:after="200" />',
                            '<w:spacing w:after="120" w:line="240" w:lineRule="auto" />')
    # justified text everywhere (supervisor, 25 Dec 2026); Title stays centred
    JC = '<w:jc w:val="both" />'
    styles = set_style(styles, "Normal", ppr='<w:spacing w:after="120" w:line="240" w:lineRule="auto" />' + JC)
    styles = set_style(styles, "BodyText", ppr='<w:spacing w:before="0" w:after="120" />' + JC)
    for sid in ("FirstParagraph", "BlockText", "Bibliography", "Abstract"):
        styles = set_style(styles, sid, ppr='<w:spacing w:before="0" w:after="120" />' + JC)
    styles = set_style(styles, "Compact", ppr='<w:spacing w:before="0" w:after="0" />' + JC,
                       rpr='<w:sz w:val="22" /><w:szCs w:val="22" />')
    styles = set_style(styles, "Title",
                       ppr='<w:keepNext /><w:keepLines /><w:spacing w:before="0" w:after="120" /><w:jc w:val="center" />',
                       rpr=FONT + '<w:b /><w:bCs /><w:color w:val="000000" /><w:sz w:val="28" /><w:szCs w:val="28" />')
    heads = {
        "Heading1": ("240", "120", "0", '<w:b /><w:bCs /><w:caps />', "26"),
        "Heading2": ("200", "80", "1", '<w:b /><w:bCs />', "24"),
        "Heading3": ("160", "60", "2", '<w:b /><w:bCs /><w:i /><w:iCs />', "24"),
        "Heading4": ("120", "40", "3", '<w:i /><w:iCs />', "24"),
    }
    for sid, (before, after, lvl, extra, size) in heads.items():
        styles = set_style(
            styles, sid,
            ppr=('<w:keepNext /><w:keepLines /><w:spacing w:before="%s" w:after="%s" />' + JC
                 + '<w:outlineLvl w:val="%s" />') % (before, after, lvl),
            rpr=FONT + extra + '<w:color w:val="000000" /><w:sz w:val="%s" /><w:szCs w:val="%s" />' % (size, size))
    for sid in ("Caption", "ImageCaption", "TableCaption"):
        styles = set_style(styles, sid, ppr='<w:spacing w:before="0" w:after="120" />' + JC,
                           rpr='<w:i /><w:sz w:val="22" /><w:szCs w:val="22" />')
    # table borders on the default "Table" style
    borders = ('<w:tblBorders>'
               + "".join('<w:%s w:val="single" w:sz="4" w:space="0" w:color="000000" />' % b
                         for b in ("top", "left", "bottom", "right", "insideH", "insideV"))
               + '</w:tblBorders>')
    styles = styles.replace('<w:tblInd w:w="0" w:type="dxa" />\n      <w:tblCellMar>',
                            '<w:tblInd w:w="0" w:type="dxa" />' + borders + '<w:tblCellMar>', 1)
    styles = styles.replace('<w:top w:w="0" w:type="dxa" />', '<w:top w:w="29" w:type="dxa" />', 1)
    styles = styles.replace('<w:bottom w:w="0" w:type="dxa" />', '<w:bottom w:w="29" w:type="dxa" />', 1)
    # bold, shaded header row
    styles = styles.replace('<w:vAlign w:val="bottom"/>',
                            '<w:vAlign w:val="bottom"/><w:shd w:val="clear" w:color="auto" w:fill="D9D9D9"/>')
    styles = styles.replace('<w:tblStylePr w:type="firstRow">',
                            '<w:tblStylePr w:type="firstRow"><w:rPr><w:b /><w:bCs /></w:rPr>', 1)
    with zipfile.ZipFile(ref, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            buf = zin.read(item.filename)
            if item.filename == "word/styles.xml":
                buf = styles.encode()
            zout.writestr(item, buf)
    return ref


HEADER_XML = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:hdr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
<w:p><w:pPr><w:tabs><w:tab w:val="center" w:pos="4680"/><w:tab w:val="right" w:pos="9360"/></w:tabs><w:spacing w:after="0"/></w:pPr>
<w:r><w:rPr>{font}<w:sz w:val="20"/></w:rPr><w:t xml:space="preserve">{inst}</w:t></w:r>
<w:r><w:rPr>{font}<w:sz w:val="20"/></w:rPr><w:tab/><w:t xml:space="preserve">{title}</w:t></w:r>
<w:r><w:rPr>{font}<w:sz w:val="20"/></w:rPr><w:tab/><w:t xml:space="preserve">{proj}</w:t></w:r>
</w:p></w:hdr>"""

SECTPR = ('<w:sectPr><w:headerReference w:type="default" r:id="rIdCfiHdr1"/>'
          '<w:pgSz w:w="12240" w:h="15840"/>'
          '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" '
          'w:header="720" w:footer="720" w:gutter="0"/><w:cols w:space="720"/></w:sectPr>')


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# Elements that must follow w:highlight inside w:rPr (ECMA-376 order).
_AFTER_HL = ("w:u", "w:effect", "w:bdr", "w:shd", "w:fitText", "w:vertAlign", "w:rtl",
             "w:cs", "w:em", "w:lang", "w:eastAsianLayout", "w:specVanish", "w:oMath")
_HL = '<w:highlight w:val="yellow"/>'


def _hl_rpr(rpr):
    """Return an rPr string with a yellow highlight added."""
    if not rpr:
        return "<w:rPr>" + _HL + "</w:rPr>"
    inner = rpr[len("<w:rPr>"):-len("</w:rPr>")]
    pos = len(inner)
    for tag in _AFTER_HL:
        m = re.search("<" + tag + r"[\s/>]", inner)
        if m and m.start() < pos:
            pos = m.start()
    return "<w:rPr>" + inner[:pos] + _HL + inner[pos:] + "</w:rPr>"


_RUN = re.compile(r"<w:r(?:\s[^>]*)?>(.*?)</w:r>", re.S)
_SIMPLE = re.compile(r"^(<w:rPr>.*?</w:rPr>)?<w:t(?:\s[^>]*)?>([^<]*)</w:t>$", re.S)


def highlight_placeholders(doc_xml):
    """Highlight in yellow every [ ... ] placeholder, including the brackets."""
    def do_par(pm):
        par = pm.group(0)
        depth = [0]

        def do_run(rm):
            m = _SIMPLE.match(rm.group(1))
            if not m:
                return rm.group(0)
            rpr, text = m.group(1) or "", m.group(2)
            segs, cur, cur_hl = [], "", depth[0] > 0
            for ch in text:
                if ch == "[" and depth[0] == 0:
                    if cur:
                        segs.append((cur, cur_hl))
                    cur, cur_hl = "", True
                    depth[0] = 1
                    cur += ch
                    continue
                if ch == "[":
                    depth[0] += 1
                cur += ch
                if ch == "]" and depth[0] > 0:
                    depth[0] -= 1
                    if depth[0] == 0:
                        segs.append((cur, True))
                        cur, cur_hl = "", False
            if cur:
                segs.append((cur, cur_hl))
            # "[Dataset]" in a reference is a citation tag, not a placeholder
            segs = [(t, False if t == "[Dataset]" else h) for t, h in segs]
            if not any(h for _, h in segs):
                return rm.group(0)
            out = []
            for t, h in segs:
                out.append("<w:r>" + (_hl_rpr(rpr) if h else rpr) +
                           '<w:t xml:space="preserve">' + t + "</w:t></w:r>")
            return "".join(out)

        return _RUN.sub(do_run, par)

    return re.sub(r"<w:p(?:\s[^>]*)?>.*?</w:p>", do_par, doc_xml, flags=re.S)


def postprocess(docx, title):
    """Add the CFI header, Letter page size and 1-inch margins."""
    tmp = docx.with_suffix(".tmp")
    zin = zipfile.ZipFile(docx)
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename.endswith("/"):
                continue  # drop folder entries
            buf = zin.read(item.filename)
            if item.filename == "word/document.xml":
                d = buf.decode()
                if 'xmlns:r=' not in d[:2000]:
                    d = d.replace("<w:document ",
                                  '<w:document xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" ', 1)
                d = re.sub(r"<w:sectPr\b[^>]*/>|<w:sectPr\b.*?</w:sectPr>", "", d, flags=re.S)
                d = d.replace("</w:body>", SECTPR + "</w:body>")
                d = highlight_placeholders(d)
                buf = d.encode()
            elif item.filename == "word/_rels/document.xml.rels":
                r = buf.decode().replace(
                    "</Relationships>",
                    '<Relationship Id="rIdCfiHdr1" Type="http://schemas.openxmlformats.org/officeDocument/2006/'
                    'relationships/header" Target="cfiheader1.xml"/></Relationships>')
                buf = r.encode()
            elif item.filename == "[Content_Types].xml":
                c = buf.decode().replace(
                    "</Types>",
                    '<Override PartName="/word/cfiheader1.xml" ContentType="application/'
                    'vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/></Types>')
                buf = c.encode()
            zout.writestr(item, buf)
        zout.writestr("word/cfiheader1.xml",
                      HEADER_XML.format(font=FONT, inst=esc(INSTITUTION), title=esc(title), proj=PROJECT))
    tmp.replace(docx)


def main():
    build_dir = Path(sys.argv[1]).resolve()
    out_dir = Path(sys.argv[2]).resolve()
    ref = make_reference(build_dir)
    for src, out, title in DOCS:
        out_path = out_dir / out
        subprocess.run(["pandoc", str(build_dir / src), "-f", "markdown", "-o", str(out_path),
                        "--reference-doc", str(ref), "--resource-path", str(build_dir)],
                       check=True)
        postprocess(out_path, title)
        print("built", out_path.name)


if __name__ == "__main__":
    main()
