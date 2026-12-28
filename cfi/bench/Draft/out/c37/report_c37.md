## What
Tasks 1 to 4 on 03_Assessment_Criteria_ThP_v0 (your latest Word version) and 01_Project_Summary. Two files attached. Only this cycle's changes are yellow (your older highlights are removed in these copies). 03 = 21 of 25 pages, 01 = 3 pages.

## How
Read all of 03 against the new Pillar 1 text. Searched 01, 02, 04 to 09 for pillar, helium, smoke, buoyant and theme mentions. Looked at the three module figures in your file. The 3D figure you attached today is the same image as Figure 1, so I left Figure 1 as it is.

## Why
The new Pillar 1 puts helium and smoke in Pillar 1. Several places still tied them only to Theme B or Pillar 3, and 01 still named Pillar 1 "advanced atmospheric simulation" only.

## Findings

**1. Inconsistencies fixed (yellow)**

03:
- Theme B: the helium sentence repeated Pillar 1 word for word. Now one sentence that links Theme B to the buoyant sources of Pillar 1 and keeps Zheng et al. (2027) and the stratification outlook.
- 1.2 Pillar 1 methodology had nothing on helium and smoke. Added: "Helium releases and smoke visualization will start only after the inflow has converged, so that every buoyant source and its dispersion are studied under a documented incident flow."
- Module 2 intro: added which pillar each item serves (helium and smoke: Pillar 1; ProCAP: Pillar 2; ProCAP maps and smoke images: Pillar 3).
- 2b smoke: now also serves "the dispersion of buoyant sources (Pillar 1)". 2c helium: "studies of Pillar 1 and Theme B".
- Table 3: P1 mark added for 2c helium (●) and 2b smoke (○).
- 2.2, Poullis: neural-field reconstruction runs on Module 4, not in Module 2. Now "from the images of Module 2 (Theme C)".

01:
- Pillar 1 is now "advanced atmospheric simulation and environmental monitoring", with one added clause on helium and smoke.
- Extreme wind theme: Snaiki added (03 lists Stathopoulos, Romanic, Snaiki).
- HQP [N] filled with 40. This is the total of 03 Table 4 (3 + 15 + 10 + 8 + 4).

**2. Wording that can be improved (not applied, your choice)**
1. 1.1 Context: "design criteria need to be addressed in order to establish" → "design criteria are needed in order to establish".
2. 1.1 Gap: "Although the way experiments ... has changed little during the last decades, new questions are now posed to wind tunnel technology." → "The way wind tunnel experiments are conducted has changed little over the last decades, while the questions posed to them have changed considerably."
3. "in some cases more than others" → "some more than others", or delete.
4. "which is slow, operator-dependent and very difficult to reproduce transient non-synoptic events, such as the downbursts-like flows ... and Gaetano et al., (2014)" → "which is slow and operator-dependent, and cannot easily reproduce transient non-synoptic events, such as the downburst-like outflows and gust fronts described by Fujita (1985) and De Gaetano et al. (2014)."
5. "more relevant in ABL flows due to the impact of climate change in terms of frequency and intensity of severe convective environments" → "more relevant, since climate change is expected to increase the frequency and intensity of severe convective environments".
6. "too small in order to validate CWE" → "too small to validate CWE".
7. "These inspired the proposed platform." → "These shortcomings motivate the proposed platform."
8. "The research program rests on four modules, as seen in Figure 1 and is based on three pillars that relate to five research themes in total." → "The platform consists of four modules (Figure 1), and the research program is organized in three pillars and five research themes."
9. Pillar 1: two sentences in a row start with "Also,". Drop the second one.
10. Pillar 1 last sentence: "this pillar can further improve the cumulative knowledge of wind engineering on how ..." → "this pillar will show how atmospheric simulation can be integrated into a closed loop with the measurements, and how buoyant plumes and their dispersion can be monitored under the same controlled incident flow."
11. Breakthrough, third point: "making way for industrial integration" → "which opens the way to industrial use".
12. 1.2 Pillar 2: "on a benchmark configuration already existing in the wind tunnel of a real urban configuration" → "on the existing benchmark model of downtown Montreal (Potsis et al., 2026)". Also "subject to the experimental constraints such as" → "subject to experimental constraints, such as".
13. Table 2 intro: "how the team will overcome them" → "how the team will mitigate them".
14. 2.1 heading: "High Qualified Personnel" → "Highly qualified personnel".
15. 2.2 Mila bullet: the first sentence has no verb, and it uses "Prof." where the other bullets do not. → "Mila provides machine learning expertise through Hernandez-Garcia, a core academic member of Mila and an IVADO professor. Mila and Concordia already collaborate in many projects, and the platform will create further opportunities for student co-supervision and joint projects."
16. 4.1: the useful-life sentence is about 90 words long. Split it after "remains in full operation after more than 50)".
17. 4.2: "campaigns could run unattended ... and each campaign will conclude faster" mixes could and will. Use "can" in both places.
18. 4.4: "35,000 CAD per year" → "$35,000 per year", to match the rest of the document.
19. 5.3: "which does not exist elsewhere in Canada" and "that no existing Canadian facility can provide" say the same thing. Keep one.
20. "Québec" (1.1) and "Quebec" (1.3, 5.1) are both used. Pick one.

**3. Captions and text references (yellow)**
- Figure 2: "Schematic of Module 1: the active grid (1a) at the inlet, the motorized roughness elements (1b) along the floor fetch and the flow monitoring probes (1c) at the turntable entrance." Cited in the Module 1 intro.
- Figure 3: "Schematic of Module 2 over an urban model on the turntable: a ProCAP measurement plane (2a), a smoke source (2b, S1) and a helium injection point (2c, H1)." Cited in the Module 2 intro.
- Figure 4: "Schematic of Module 3 at the downstream end of the test section: the two robotic arms (3a, Arm A and Arm B) positioning the 14-hole probes (3b) over the turntable, and the five cameras (3c)." Cited in the Module 3 intro.
- I did not use the "1.00 m clear" label of Figure 4 in the caption, because the text does not define it.
- Figure 1 labels Module 4 "Data Assimilated Wind Twin". The text uses "Data-Assimilated". Fix this in the HTML if it is easy.

**4. Figure ideas for Module 4**
1. Closed-loop diagram (recommended). Three loops around the GPU server: inflow (1c probes → RL → grid and roughness), sampling (active learning → arms → 14-hole probes) and assimilation (probes, ProCAP and smoke → neural field → DAWT database). It shows what Module 4 does and needs no data. It matches the colours of Figure 1.
2. Screenshots of the "autonomous campaign" and "decision history" panels of your HTML: the inflow profile converging to its target over the iterations, and the points selected by active learning. Label it as illustrative.
3. DAWT entry for downtown Montreal: the Montreal model with a reconstructed velocity slice and the probe locations. It would use the published dataset (Potsis et al., 2026), so it shows real data.
4. DAWT database view: one entry with its metadata (inflow, morphology, wind direction, instruments, uncertainty), together with a query across configurations. It supports the FAIR text of 4.3.

My pick is 1, or 1 and 3 as two panels.

**Not changed, for you to decide**
- Theme D lead: 03 §2.1 says Stathopoulos leads Themes A, C and D, and Romanic leads Theme D.
- 02 and 09 (plain language) mention smoke but not helium. They can stay as they are. If you want helium in them, it is one clause each (02 has a character limit).
- 01 still uses the old figure (fig_modules.png). Should it use the v7 figure, as 03 does?

## Next
I will apply any wording items you accept, and make the Module 4 figure you choose.
