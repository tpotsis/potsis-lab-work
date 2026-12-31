
## 2026-12-25 (cycle 11)
- 03, whole file: _build source rebased on the supervisor's commented Word file (DR.docx, 21 Dec, Romanic comments plus supervisor yellow notes), since Word is newer. Old source kept in rebase25/03_build_pre25dec.md.
- 03 §1.1: rewritten per supervisor answers of 25 Dec. S1 CWE prestandard cited (ASCE, 2026). S2 gap and positioning paragraphs in mild wording, Table 1 and its notes removed, China progress acknowledged without naming one university, Module 4 stated as the main step forward. S3/D3 Catarelli 2020 and Rajasekara Babu 2025 in Pillar 1. D4/R3 Shields 2023 and Humml 2023 in Pillar 2 (Chauhan 2026 left out until supervisor sends it). D5 stratification dropped from Theme B and DAWT metadata; Zheng et al. 2027 (helium, this tunnel) and Marucci and Carpentieri 2020 added. D6/R4 Theme D Romanic wording; R13 Snaiki added to Theme D. D7 Aboutabikh 2019, Le and Caracoglia 2019 and new Breakthrough 2. D11 phase-averaged DAWT. R5 "combinations of urban morphology, inflow condition and wind direction". S11 American spelling in §1.1.
- References: 10 added, all checked by DOI (Crossref).
- To do in 03: §1.2 (D10, D11, R8, R9, R19, R20, stratification in Table 3), §2.1 (S7, S8, D15, Table 4 removal), §4.1 (S9), §5.1 (S10, D30), American spelling in the rest, renumber tables after Tables 1 and 4 are removed.

## 2026-12-25 (cycle 12): 03_Assessment_Criteria_v1.docx
- 03 §1.2: R8 lateral uniformity check by the arms; D10 iterative learning control between runs, 10 to 20 repetitions, synchronized to flap trigger; R5 modular building blocks; R9 validation on unseen wind directions and layouts; D11 phase-averaged DAWT; stratification removed from metadata; typos (constraints, Potsis et al., 2026).
- 03 §2.1: S7 Thessaloniki 2011 doctorate and CAE Fellowship (no year); D15 Romanic lidar sentence; S8 Table 4 removed, replaced by a competency paragraph (no hiring wording); yellow notes removed.
- 03 §2.2: grammar (can build, Mila, comma).
- 03 §3: Module 2 intro and 2c helium now buoyant sources, cites Zheng et al. 2027 (D5); 2a ProCAP continuous-motion acquisition and real-time map (R19); 3b probes above 1 kHz, turbulence statistics kept (R20); Table 3 note and helium row; §3.2 bracket fixed.
- 03 §4.1: "award." kept, highlight removed (S9). §4.3 stratification removed from metadata.
- 03 §5.1: D30 derecho 2022, S10 Fiona 2022, 2024 tornado season, June 2026 Prairie storms, IBC 2016 to 2025 trend; 5 references added (IBC 2022, 2023, 2026a, 2026b; Western University 2025).
- 03 whole: American spelling in body (references keep original titles); tables renumbered 1 to 4; six orphan references removed (CCA 2012, Fritz 2008, Holmes 2014, Moss-Racusin 2012, NASEM 2020, Nielsen 2017; their citing text was already gone in the supervisor's Word file).
- build_docx.py: justified text in all paragraph styles (title stays centered); pPr placed before rPr in styles; "[Dataset]" no longer highlighted.
- Output: out/03_Assessment_Criteria_v1.docx, 19 pages of 25.

## 2026-12-25 (cycle 14): marked version and response to comments
- No text change in 03. Supervisor asked for v1 with all changes highlighted in yellow and a response-to-comments document grouped by DR, RS and ThP&TS.
- tools/mark_changes.py: word-level diff of review25/DR.docx (commented version) against out/03_Assessment_Criteria_v1.docx; inserted and replaced words highlighted in yellow, gaps of 2 words or less inside changed text filled. Output out/03_Assessment_Criteria_v1_changes.docx (19 pp, about 1,740 of 8,880 words highlighted).
- review25/response_to_comments_03_v1.md -> out/03_Response_to_Comments_v1.docx (5 pp): ThP&TS 1-11, DR 3-30, RS 3-20, list of deletions, 4 open points.

## 2026-12-25 cycle 16, 03_Assessment_Criteria, §3.1
- Removed the "Need:" label from 9 item descriptions (1a-3c); same content rewritten as one plain sentence each. Why: supervisor asked if the label is required. CFI 2027 Innovation Fund guidelines, Infrastructure criterion (p. 23) require "Each requested item and a justification of its need", not a label. Justification kept. Backup: rebase25/03_build_pre_need25dec.md.

## 2026-12-25 cycle 17, 03_Assessment_Criteria, §3.1
- Cycle 16 edit withdrawn (supervisor did not ask for file edits; source kept in rebase25/03_build_cycle16_rejected.md). Restarted from the v1 source (rebase25/03_build_pre_need25dec.md).
- Supervisor asked: remove the word "Need", give the need as a summary last sentence of each item, add it to Module 4, highlight every change in yellow. Done for 1a-3c (Need sentence replaced) and 4a, 4b (new sentence). Output out/03_Assessment_Criteria_v1_changes.docx = v1 highlights (mark_changes vs DR.docx) plus the 11 new sentences highlighted in full (tools/hl_sentences.py). 19 pp.

- 25 Dec 2026, 01 Project Summary, research areas paragraph and Objective 1: "under controlled thermal stratification" replaced by "including buoyant releases modelled with helium"; "buoyancy-controlled thermal stratification" removed from the uniqueness claim. Why: DR comment 5 (helium cannot produce stable or unstable stratification), consistent with 03 v1 (D5). Backup rebase25/01_build_pre_strat25dec.md.

## 2026-12-25 cycle 19, final 01 and 03
- No new text change. Supervisor asked for final versions, nothing pasted by him. Built clean finals from _build and copied the yellow versions: out/final25dec/{01_Project_Summary_final, 01_Project_Summary_final_changes, 03_Assessment_Criteria_final, 03_Assessment_Criteria_final_changes}.docx. Checked: clean and yellow text identical (pandoc plain diff), no "Need" label, stratification only in 03 Theme B future study and state of the art, 01 = 3 pp, 03 = 19 pp. Open bracket: 01 Objective 3 HQP [N].

## 2026-12-28 cycle 35, 03_Assessment_Criteria, rebase
- Supervisor sent 03_Assessment_Criteria_ThP_v0.docx. It replaces my copy: _build/03 now = pandoc conversion of it (images in _build/media_03_ThP_v0). Old source kept in rebase25/03_build_pre_ThP_v0_28dec.md. No text edits by me. Checks reported to supervisor by lab say.

## 2026-12-28 cycle 37, 03 and 01, Pillar 1 consistency and figure captions (supervisor request)
- 03 (base ThP_v0; backup rebase28/03_build_pre_cycle37.md). New changes marked {.mark .new} in source.
  - Theme B: removed repeat of Pillar 1 helium sentence; links to buoyant sources of Pillar 1, keeps Zheng 2027 and stratification outlook.
  - 1.2 Pillar 1 methodology: sentence on helium and smoke after inflow convergence.
  - Module 2 intro: pillar mapping of 2a to 2c; Figure 3 reference. 2b: dispersion of buoyant sources (Pillar 1). 2c: Pillar 1 and Theme B.
  - Table 3: P1 ● for 2c, P1 ○ for 2b.
  - 2.2 Poullis: reconstruction "from the images of Module 2 (Theme C)".
  - Figure 2, 3, 4 captions added; references in Module 1, 2, 3 intros.
- 01 (backup rebase28/01_build_pre_cycle37.md): Pillar 1 renamed + helium/smoke clause; Snaiki in extreme wind theme; HQP [N] -> 40 (sum of 03 Table 4).
- Delivered out/c37/*_c37_changes.docx (only new changes yellow; tools/build_new_marks.sh, tools/hl_table_cell.py). 03 21 pp, 01 3 pp.
- Wording list of 20 items sent in report, NOT applied.

## 2026-12-28 cycle 39, 03 wording, Module 4 figure, full version (supervisor: "apply all the wording items, create Module 4 figure, new complete version")
- 03 (backup rebase28/03_build_pre_cycle39.md): all 20 wording items of report 20261228-1719 applied (tools/apply_c39.py), marked {.mark .new}. Item 19 kept "does not exist elsewhere in Canada", removed "but that no existing Canadian facility can provide". Item 20: "Quebec" everywhere except the French name "Ordre des ingénieurs du Québec".
- 03 Module 4: new Figure 5 (closed-loop diagram, tools/fig_module4.py -> _build/fig5_module4.png, colours of Figure 1), caption and reference "(Figure 5)" in the Module 4 intro.
- 01: no new change this cycle (c37 changes kept).
- Full set built: out/c39/*_c39.docx (tools/build_full.sh). In 01 and 03 only the c37 and c39 changes are yellow. Pages (LibreOffice): 01 3, 02 1, 03 22/25, 04 2, 05 3, 06 2, 07 2, 08 5, 09 3.

2026-12-28 | 03 | §1.2 Pillar 1-3 methodology, §1.1 Pillar 2 | Draft only in Draft/drafts/c43_methodology.md (not in _build): principles + methods to be tried, RL out of P2, AL on measurement locations, concentration dropped (supervisor 28 Dec). Fig 5 v3 in out/c43 (not in _build).

- 2026-12-28 (cycle 48), 03, Module 4 intro (section 3.1): added 2 sentences on the interactive HTML model with a [Dropbox link] bracket, after "(Figure 5).". Why: supervisor asked to place the HTML demo link there. Backup ../rebase28/03_build_pre_cycle48.md.

## 2026-12-29 cycle 51, Concordia_Laboratory.blend (v8 -> v9), supervisor request
- Removed the Concordia sign, maroon bar and "Wind Engineering Laboratory" lettering (bay numbers 01-04 kept).
- Removed the three wall benches with instruments and the five wall rack cabinets.
- Control desk enlarged (length x1.75, depth x1.35); monitor recentred.
- GPU server (4a) moved from under the desk to an open 19-inch rack at the desk's right end: 4U chassis, 1U switch, UPS.
- Made visible: 1c incident probe rake (was hidden), 2b smoke generator case with duct to S1, 2c helium cylinder on a cart with regulator and line to H1.
- Realism: whites less glossy, arm colour rings muted, light lens distortion and vignette in the compositor, floor cable covers.
- Scripts: blender/work/edit_v9.py, edit_v9b.py; render blender/work/render.py (Cycles OptiX, 384 spp, OIDN).
| 2026-12-29 | figure | Lab render v9 | Added 11 labelled tiles + arrows (tools/label_lab.py) -> out/c52/Concordia_Laboratory_v9_labelled.png | supervisor request cycle 52 |

- 2026-12-29 (cycle 54) | HTML demo | Concordia_CFI_v9.html (out/c54, built by tools/build_html_v9.py from the supervisor's v7) | Landing page = labelled v9 lab render (tiles from tools/label_lab.py, clickable, open the module); in the lab the 3D scene panel shows the same render with the active module's tiles highlighted; landing controls for the old canvas figure hidden (3D/Elevation, Display, PNG, keys H/S); footer OSM attribution; renamed top-level JS constant `chrome` -> `chromeTone` (SyntaxError in Chrome, v7 did not run there). Why: supervisor request 29 Dec ("landing page look like this ... same image to display the modules").

- 2026-12-29 (cycle 56) | HTML demo | Concordia_CFI_v10.html (out/c56, tools/build_html_v10.py from the supervisor's v8) | All v8 functions kept (interactive lab, Diagram, Drawings). Only: Lab view #labImage replaced by v9 render (same camera, 2520x1189, WebP q86); marker 04 x 48.97% -> 52.2% (new monitor); alt text adds smoke, helium, GPU server; V8 labels -> V10; JS const `chrome` -> `chromeTone` outside base64 (declared twice, SyntaxError in Chrome). v9 approach (static photo over the lab scene) dropped. Why: supervisor 29 Dec: keep all functions, only replace the AI-looking picture with the latest render.

## 2026-12-30 cycle 62, 03 rebased on supervisor's v2 + discussion decisions of 30 Dec (supervisor)
- 03 rebased on 03_Assessment_Criteria_v2.docx (pandoc, media in _build/media_03_v2; old source rebase30/03_build_pre_c62.md). Old highlights stripped; only cycle 62 changes yellow. Script tools/apply_c62.py.
- 03 rename: Pillar(s) -> Major functionality/functionalities 1-3; Theme(s) -> Research capacity/capacities A-E, everywhere incl. 1.2 headings, Table 1 rows, Table 3 legend and header (P1-P3 -> F1-F3), 4a, 4b, Fig 5 caption. Fig 5 box titles renamed (tools/fig_module4_v4.py -> _build/fig5_module4_v4.png). Kept: "three pillars of Concordia's EDI action plan" (2.3), CFI's "research capacity" (Objective 2). Table 1 now a pipe table (wider first column); Table 3 F2/F3 columns widened.
- 03 1.1: Breakthrough potential first outcome -> "to the team's knowledge, one of the first experimental databases"; positioning -> "among the first to combine all four modules" + modular sentence (adoptable by other Canadian facilities, software shared openly).
- 03 2.1: new ECR paragraph (Snaiki, Hernandez-Garcia, Wong) after the bios (source drafts/c62_ecr.md) + draft team schematic (tools/fig_team_schematic.py -> _build/fig_team_schematic_v1.png), caption "Figure [X]".
- 03 2.2: RWDI / Volt-Age Impact sentence at start of the engineering firms bullet (title verified on concordia.ca Volt-Age Impact projects page).
- 03 5.1: modular sentence added to Economic benefits.
- 01 (backup rebase30/01_build_pre_c62.md): "three interconnected pillars" -> "major functionalities"; "various research areas" -> "five research capacities"; old c37/c39 highlights removed.
- 05: no pillar or theme terms, no change.
- Built out/c62/03_Assessment_Criteria_c62_changes.docx (23/25 pp) and 01_Project_Summary_c62_changes.docx (3 pp) with tools/build_c62.sh.

- 2026-12-30 (c63) | 03 | 2.1 team schematic | New v2 figure (tools/fig_team_schematic_v2.py; out/c63/fig_team_schematic_v2.png/.pdf): black and white, Times-metric serif, square boxes, measured wrapping (fixes "Module 1Active" overlaps), ECR as dagger; content unchanged from v1 except full names (ETS, generative flow networks, DAWT spelled out). Why: supervisor found v1 poor, AI-looking, coloured. Not yet placed in 03.

## 2026-12-30 (cycle 64)
- 03, section 2.1, team schematic: ECR mark changed from dagger to asterisk (supervisor: the dagger reads as a death mark). tools/fig_team_schematic_v3.py, out/c64/fig_team_schematic_v3.png/.pdf, copy in _build. No .md text used the dagger.

- 2026-12-31 | 03 (figure only) | 2.1 team schematic | v4 circular diagram (tools/fig_team_circles_v4.py), colour per research capacity, at supervisor request. Not yet placed in the .md.
