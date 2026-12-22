## What
The revised draft with all 26 redrawn figures in place, attached as a PDF (29 pages, 5.9 MB). The Word file is on the cluster:
/scratch/potsis/potsis-lab/benchmarks/book/docx/CWE_v0.3_figs_01_02v4_03v2_04_to_26.docx

## How
The script book/docx/insert_figures.py copies your CWE_v0.3.docx and places each figure under its "Proposed Figure n" heading. It also replaces the Source line of each figure. Nothing else in the text changes. The website takes no .docx files, so I made the PDF from the same .docx with pandoc and xelatex (Times-like font). The page layout is therefore not the Word layout. The small logo on the title page (an EMF file) does not appear in the PDF. It is still in the .docx.

Figure versions: Fig 2 v4 (your city picture, "Urban Exposure"), Fig 3 v2 (ASCE 7-98 constants), Fig 10 v2 (Montreal STL on the turntable). All the other figures are v1.

## Why
You asked for the revised document with the figures included before we discuss the rest.

## Findings
- The captions are still the ones in your draft. Only the Source lines are new. Where a figure now shows something different from your caption, I proposed a new caption in the thread, but I have not put any of them in the document yet:
  1. Fig 2: the old layers were removed.
  2. Fig 3: after the ASCE 7-98 commentary.
  3. Fig 9: two wind tunnels and LES-DT, no full-scale or RANS data.
  4. Fig 26: LES, not U/k/epsilon.
- Open questions from the thread:
  1. Fig 8: should the text add a sentence on the lower St (0.080) of the 1:1:2 prism?
  2. Fig 10: does the tunnel use spires, and what are the sizes of the roughness elements? Your better picture has not arrived yet.
  3. Fig 26: at which x was the incident target measured? Iu matches at x = 1 m and is 11 to 12 % low at x = 2.1 m.
  4. Fig 5: keep it as a schematic, or use a real LES-DT mean flow?
- The draft's own table of contents (a Word field) is replaced in the PDF by one that pandoc generated.

## Next
Your comments on the figures and captions. I will apply them in the .docx and send a new PDF. Then we can discuss the rest (case folders 01, 04, 05, 06, and the AIJ data transfer).
