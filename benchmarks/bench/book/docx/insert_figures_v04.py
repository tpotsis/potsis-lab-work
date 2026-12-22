"""Build the working copy of the book draft: put the redrawn figures under their captions.
Only the listed figures change; every other part of the .docx is copied byte for byte.
Usage: python insert_figures.py  (edit FIGS and OUT when a new figure is ready)"""
import os
import re
import struct
import zipfile

BOOK = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SRC = BOOK + "/draft/CWE_v0.3.docx"
OUT = BOOK + "/docx/CWE_v0.3_ch1rev_04v2_09pending_10v3_tab11.docx"
# number: (png, width in inches, new source line or None)
FIGS = {1: ("fig01_global_circulation_v1.png", 6.0,
            "Source: Drawn for this book; standard meteorology reference, e.g. Stull (1988), "
            "An Introduction to Boundary Layer Meteorology"),
        2: ("fig02_abl_structure_v4.png", 6.0,
            "Source: Profiles drawn for this book over the author's city illustration; power-law constants as in Figure 3 "
            "(ASCE 7-98 type table)"),
        3: ("fig03_abl_wind_characteristics_v2.png", 6.0,
            "Source: Drawn for this book; constants of ASCE 7-98, Minimum Design Loads for Buildings and Other "
            "Structures, Commentary Table C6-4 (Exposures A, B and C)"),
        4: ("fig04_power_spectral_density_v2.png", 6.0,
            "Source: Drawn for this book; spectrum of von Kármán (1948), Proc. Natl. Acad. Sci. 34(11), 530-539; "
            "wind tunnel data of the author, Concordia University boundary layer wind tunnel, empty tunnel, "
            "incident flow of the Montreal data set (Cobra probe, z = 20 mm at 1:500)"),
        5: ("fig05_bluff_body_flow_v1.png", 6.0,
            "Source: Drawn for this book, after Holmes (2015), Wind Loading of Structures"),
        6: ("fig06_davenport_chain_v1.png", 6.0,
            "Source: Drawn for this book, after Davenport (1982), The interaction of wind and structures; "
            "Isyumov (2012), Alan G. Davenport's mark on wind engineering, J. Wind Eng. Ind. Aerodyn."),
        7: ("fig07_cp_distribution_v1.png", 6.0,
            "Source: Drawn for this book; wind tunnel data from the TPU Aerodynamic Database, Tokyo Polytechnic "
            "University (high-rise building 1:1:2, wind normal to the face)"),
        8: ("fig08_vortex_shedding_v1.png", 6.0,
            "Source: Drawn for this book; (a) after Lyn et al. (1995), J. Fluid Mech. 304, 285-319; (b) and (c) "
            "wind tunnel data from the TPU Aerodynamic Database, Tokyo Polytechnic University (high-rise building "
            "1:1:2, 0 deg)"),
        10: ("fig10_wind_tunnel_v3.png", 6.0,
             "Source: Drawn for this book after Potsis and Stathopoulos (2022), Buildings 12, 788, Fig. 1 (CC BY); "
             "Concordia University boundary layer wind tunnel (Stathopoulos, 1984); Montreal city model (STL) of the "
             "author's Montreal data set (1:500)"),
        12: ("fig12_synoptic_nonsynoptic_v1.png", 6.0,
             "Source: Drawn for this book; (a) downburst profile of Wood et al. (2001), J. Wind Eng. Ind. Aerodyn. "
             "89, 1599-1615; (b) Rankine and Burgers-Rott vortex models"),
        13: ("fig13_energy_spectrum_dns_les_rans_v1.png", 6.0,
             "Source: Drawn for this book; model spectrum of Pope (2000), Turbulent Flows, Eq. 6.246"),
        14: ("fig14_fvm_control_volume_v1.png", 6.0,
             "Source: Drawn for this book after Versteeg and Malalasekera (2007), An Introduction to Computational "
             "Fluid Dynamics, Ch. 4 and 5"),
        15: ("fig15_pressure_velocity_algorithms_v1.png", 6.0,
             "Source: Drawn for this book after Patankar (1980); Issa (1986), J. Comput. Phys. 62, 40-65; "
             "OpenFOAM User Guide"),
        16: ("fig16_stagnation_anomaly_v1.png", 6.0,
             "Source: Drawn for this book from the model equations of Launder and Spalding (1974), Kato and "
             "Launder (1993) and Durbin (1996)"),
        17: ("fig17_rans_les_experiment_v1.png", 6.0,
             "Source: Drawn for this book; lengths from the Rottach-Egern LES workshop, Rodi et al. (1997), "
             "J. Wind Eng. Ind. Aerodyn. 69-71, 55-75 (ERCOFTAC UFR 3-14); experiment of Martinuzzi and Tropea "
             "(1993), J. Fluids Eng. 115, 85-92"),
        18: ("fig18_sgs_model_concept_v1.png", 6.0,
             "Source: Drawn for this book; Smagorinsky (1963), Mon. Weather Rev. 91, 99-164; Nicoud and Ducros "
             "(1999), Flow Turbul. Combust. 62, 183-200"),
        19: ("fig19_numerical_diffusion_v1.png", 6.0,
             "Source: Computed for this book (linear advection of a top-hat, Co = 0.5)"),
        20: ("fig20_cfl_timestep_v1.png", 6.0,
             "Source: Drawn for this book; Courant et al. (1928); Co = 0.2 after Potsis and Stathopoulos (2022)"),
        21: ("fig21_richards_hoxey_v1.png", 6.0,
             "Source: Drawn for this book from Richards and Hoxey (1993), J. Wind Eng. Ind. Aerodyn. 46-47, "
             "145-153, and Blocken et al. (2007), Atmos. Environ. 41, 238-252"),
        22: ("fig22_cwe_domain_v1.png", 6.0,
             "Source: Drawn for this book after Franke et al. (2007), COST Action 732, and Tominaga et al. (2008), "
             "J. Wind Eng. Ind. Aerodyn. 96, 1749-1761"),
        23: ("fig23_inflow_generation_v1.png", 6.0,
             "Source: Drawn for this book after Tabor and Baba-Ahmadi (2010), Comput. Fluids 39, 553-567, and "
             "Potsis (2024), PhD thesis, Concordia University"),
        24: ("fig24_openfoam_case_tree_v1.png", 6.0,
             "Source: Drawn for this book from the case study of this book (TPU low-rise building); OpenFOAM User "
             "Guide"),
        25: ("fig25_mesh_workflow_v1.png", 6.0,
             "Source: Drawn for this book; cell counts and checks of the case study (TPU low-rise building "
             "12 x 16 x 24 m, 1:400, isolated, 45 deg, OpenFOAM v2312)"),
        26: ("fig26_empty_domain_benchmark_v1.png", 6.0,
             "Source: LES-DT results of the author (empty Concordia wind tunnel domain, 1.69 M cells, run "
             "DTv2_hyb_zm_s20_D23_it8, t = 2 to 12 s); target: Concordia boundary layer wind tunnel incident "
             "flow (Montreal data set)")}

zin = zipfile.ZipFile(SRC)
doc = zin.read("word/document.xml").decode("utf8")
rels = zin.read("word/_rels/document.xml.rels").decode("utf8")
media = {}
PAR = re.compile(r"<w:p[ >](?:(?!</w:p>).)*</w:p>", re.S)
T = re.compile(r"(<w:t(?: [^>]*)?>)([^<]*)")
A = "http://schemas.openxmlformats.org/drawingml/2006/"


def text(p):
    return "".join(m[1] for m in T.findall(p))


def drawing(rid, n, cx, cy):
    return (f'<w:p><w:pPr><w:keepNext/><w:spacing w:before="40" w:after="40"/><w:jc w:val="center"/></w:pPr>'
            f'<w:r><w:rPr><w:noProof/></w:rPr><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0">'
            f'<wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{9000 + n}" name="Figure {n}"/>'
            f'<a:graphic xmlns:a="{A}main"><a:graphicData uri="{A}picture"><pic:pic xmlns:pic="{A}picture">'
            f'<pic:nvPicPr><pic:cNvPr id="{9000 + n}" name="Figure {n}"/><pic:cNvPicPr/></pic:nvPicPr>'
            f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic>'
            f'</wp:inline></w:drawing></w:r></w:p>')


for n, (png, width, source) in FIGS.items():
    data = open(f"{BOOK}/figures/png/{png}", "rb").read()
    w, h = struct.unpack(">II", data[16:24])
    cx = int(width * 914400)
    cy = int(cx * h / w)
    rid = f"rIdFig{n:02d}"
    media[f"word/media/book_fig{n:02d}.png"] = data
    rels = rels.replace("</Relationships>",
                        f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/'
                        f'2006/relationships/image" Target="media/book_fig{n:02d}.png"/></Relationships>')
    ps = list(PAR.finditer(doc))
    k = [i for i, m in enumerate(ps) if text(m.group()).strip() == f"Proposed Figure {n}"]
    assert len(k) == 1, (n, k)
    k = k[0]
    if source:
        j = next(i for i in range(k + 1, k + 6) if text(ps[i].group()).startswith("Source:"))
        old = ps[j].group()
        runs = iter([source])  # all the text goes in the first run, the others are emptied
        doc = doc[:ps[j].start()] + T.sub(lambda m: m.group(1) + next(runs, ""), old) + doc[ps[j].end():]
    nxt = ps[k + 1]
    end = nxt.end() if "<w:drawing" in nxt.group() else ps[k].end()  # replace an old picture
    doc = doc[:ps[k].end()] + drawing(rid, n, cx, cy) + doc[end:]


# ---- v04 (supervisor, 2026-12-22): caption text of Figs 4, 9, 10; Figure 11 becomes Table 1 ----
CAPS = {4: ("Proposed Figure 4", "Power spectral density of the longitudinal velocity at z = 10 m",
            "Normalised spectrum of the longitudinal velocity at z = 10 m (full scale): the von Kármán (1948) model "
            "against the Concordia boundary layer wind tunnel (Cobra probe, z = 20 mm at 1:500, 1000 Hz, 33 s; Welch "
            "estimate with 2 s segments, frequencies up to 300 Hz). U = 8.16 m/s, Iu = 0.17 and Lux = 0.252 m "
            "(126 m full scale) are taken from the same record.", None),
        9: ("Proposed Figure 9", "Jensen's model law: full-scale and wind tunnel pressures on a small hut",
            "First field measurements of wind pressures on a small hut and their wind tunnel calibration: the model "
            "pressures agree with full scale only when the model is tested in a boundary layer whose roughness is "
            "scaled with the model, so that H/z0 (the Jensen number) is the same. [Figure pending: values to be "
            "redrawn from the original figure of Jensen (1958).]",
            "Source: Jensen (1958), The model-law for phenomena in natural wind, Ingeniøren, International "
            "Edition 2(4), 121-128"),
        10: ("Proposed Figure 10", "The Concordia boundary layer wind tunnel",
             "Elevation of the Concordia boundary layer wind tunnel, drawn to scale with the roughness fetch "
             "shortened: fan and contraction, roughness carpet (8 blocks of 1.20 m), measurement stations PO to EP "
             "and the 1.80 m turntable with the Montreal city model (1:500). Arrows show the flow direction and the "
             "boundary layer that develops over the carpet (profile shape illustrative).", None),
        11: ("Proposed Table 1 (Figure 11 in v0.3)", "Similitude requirements",
             "Dimensionless parameters of an ABL wind tunnel test, full scale against model. Example: building "
             "height H = 100 m and UH = 40 m/s at full scale; model 1:400 with UH = 10 m/s (velocity scale 1:4, "
             "time scale 1:100); ν = 1.5×10⁻⁵ m²/s.",
             "Source: After Cermak (1971), AIAA J. 9(9), 1746-1754, and ASCE/SEI 49-21")}
for n, (head, title, desc, source) in CAPS.items():
    ps = list(PAR.finditer(doc))
    k = [i for i, m in enumerate(ps) if text(m.group()).strip() == f"Proposed Figure {n}"]
    assert len(k) == 1, (n, k)
    k = k[0]
    off = 2 if "<w:drawing" in ps[k + 1].group() else 1
    new_txt = {k: head, k + off: title, k + off + 1: desc}
    if source:
        new_txt[k + off + 2] = source
    for i in sorted(new_txt, reverse=True):
        old = ps[i].group()
        assert len(T.findall(old)) == 1, (n, i)
        esc = new_txt[i].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        doc = doc[:ps[i].start()] + T.sub(lambda m: m.group(1).replace("<w:t>", '<w:t xml:space="preserve">') + esc,
                                          old) + doc[ps[i].end():]


def run(t, va=None, it=False, b=False):
    rp = ("<w:b/>" if b else "") + ("<w:i/>" if it else "") + (f'<w:vertAlign w:val="{va}"/>' if va else "")
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f'<w:r><w:rPr>{rp}<w:sz w:val="18"/></w:rPr><w:t xml:space="preserve">{t}</w:t></w:r>'


def cell(s, w, it=False, b=False, shade=None):
    """s uses _{..} for subscripts and ^{..} for superscripts."""
    out = ""
    for m in re.finditer(r"_\{([^}]*)\}|\^\{([^}]*)\}|([^_^]+)", s):
        if m.group(1) is not None:
            out += run(m.group(1), "subscript", it, b)
        elif m.group(2) is not None:
            out += run(m.group(2), "superscript", it, b)
        else:
            out += run(m.group(3), None, it, b)
    sh = f'<w:shd w:val="clear" w:color="auto" w:fill="{shade}"/>' if shade else ""
    return (f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{sh}</w:tcPr><w:p><w:pPr><w:spacing w:before="20" '
            f'w:after="20"/></w:pPr>{out}</w:p></w:tc>')


ROWS = [("Length scale", "L_{m}/L_{p}", "100 m", "0.25 m"),
        ("Jensen number", "H/z_{0}", "333", "333"),
        ("Turbulence intensity", "I_{u} = σ_{u}/U", "0.15 to 0.30", "0.15 to 0.30"),
        ("Integral scale ratio", "L_{u}^{x}/H", "1 to 3", "0.5 to 3"),
        ("Spectral shape", "f S_{u}/σ_{u}^{2}", "von Kármán", "von Kármán"),
        ("Reynolds number", "U H/ν", "2.7 × 10^{8}", "1.7 × 10^{5}"),
        ("Strouhal number", "f_{s} B/U", "0.08 to 0.13", "0.08 to 0.13"),
        ("Reduced time", "t U/L", "10 min", "6 s"),
        ("Blockage ratio", "A_{model}/A_{tunnel}", "–", "< 5 %")]
W = [2700, 2200, 2000, 2000]
bd = '<w:{0} w:val="single" w:sz="{1}" w:space="0" w:color="191919"/>'
tbl = ('<w:tbl><w:tblPr><w:tblW w:w="8900" w:type="dxa"/><w:jc w:val="center"/><w:tblBorders>'
       + bd.format("top", 8) + bd.format("bottom", 8) + '</w:tblBorders><w:tblLayout w:type="fixed"/>'
       '<w:tblCellMar><w:left w:w="80" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar></w:tblPr>'
       '<w:tblGrid>' + "".join(f'<w:gridCol w:w="{w}"/>' for w in W) + '</w:tblGrid>')
tbl += ('<w:tr><w:trPr><w:tblHeader/></w:trPr>' + "".join(
    cell(h, w, b=True).replace("</w:tcPr>", '<w:tcBorders>' + bd.format("bottom", 6) + '</w:tcBorders></w:tcPr>')
    for h, w in zip(("Parameter", "Definition", "Full scale", "Model 1:400"), W)) + '</w:tr>')
for i, r in enumerate(ROWS):
    sh = "F4F4F4" if i % 2 == 0 else None
    tbl += "<w:tr>" + "".join(cell(c, w, it=(j == 1), shade=sh) for j, (c, w) in enumerate(zip(r, W))) + "</w:tr>"
tbl += "</w:tbl>"
ps = list(PAR.finditer(doc))
k = [i for i, m in enumerate(ps) if text(m.group()).strip().startswith("Proposed Table 1")]
assert len(k) == 1
doc = doc[:ps[k[0]].end()] + tbl + doc[ps[k[0]].end():]

new = {"word/document.xml": doc.encode("utf8"), "word/_rels/document.xml.rels": rels.encode("utf8")}
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for it in zin.infolist():
        z.writestr(it, new.get(it.filename, zin.read(it.filename)), zipfile.ZIP_DEFLATED)
    for k, v in media.items():
        z.writestr(k, v)
print(OUT)
