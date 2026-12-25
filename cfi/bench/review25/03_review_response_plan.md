# 03 Assessment Criteria: how to address the RS, DR and supervisor comments

Status: proposals only. I have not changed 03. Reply per item with OK, change or drop.

## A. Supervisor notes (yellow, DR file)

S1. §1.1 opening. "some them" becomes "some of them". "ASCE 2026" was added after "three decades". I cannot tell which document this is (ASCE 7-22 is the current edition). Question: which ASCE 2026 document do you mean (title or link)? If you mean a new ASCE CWE or wind tunnel standard, I will check it and add the full reference.

S2. §1.1 "The gap". Merge your three notes into one paragraph with softer wording:
"Although the experimental approach has remained largely stable, new questions are now posed to wind tunnel technology, and the way experiments are conducted has changed little. From the team's perspective, three shortcomings limit current ABL facilities, in some cases more than others."
The three shortcomings stay as they are.

S3. §1.1 Pillar 1, your note "Although some progress has been done there, there are still questions". Combined with DR 3: cite the UF Flow Field Modulator and Terraformer (Catarelli et al., 2020) and the multi-fan tunnels (Cao et al., 2001), then state the open question: existing systems control the inflow alone, and none couples it with robotic sampling and a twin in one loop.

S4. §1.1 Table 1. Remove the table, as you asked. Replace it with one mild paragraph, about 120 words: facilities in Europe (Oldenburg active grid, Surrey EnFlo), the USA (UF NHERI automated terrain and fan array, active learning of roughness) and China (Tongji multi-fan actively controlled tunnel) already have some of these components. To the team's knowledge, no facility combines automated inflow, robotic autonomous sampling and a data-assimilated twin in one loop. Module 4, the DAWT, is the most novel part and is stated last, as the main step forward. Removing the table also settles DR 8 and RS 7 (the circle criteria) and frees about a third of a page.

S5. §1.1 "For China, significant progress...". Proposed sentence: "In China, significant progress has been made with actively controlled multiple-fan wind tunnels (Cao et al., 2001; Cao and Cao, 2017), although these systems control the inflow only." Question: do you have a specific Chinese facility in mind beyond Tongji (for example SWJTU or HIT)? If so, give me its name and I will find a source.

S6. §1.1 "Especially module 4 very promising direction". Handled in S4: the paragraph and the Breakthrough potential put the DAWT first as the main novelty.

S7. §2.1 Stathopoulos. Verified on Concordia pages: honorary doctorates from Aristotle University of Thessaloniki (2011) and Eindhoven (2015), and Fellow of the Canadian Academy of Engineering. New text: "...honorary doctorates from the Aristotle University of Thessaloniki (2011) and Eindhoven University of Technology (2015), Fellowship of the Canadian Academy of Engineering and of the Institution of Civil Engineers (2016)...". Question: in which year was he elected CAE Fellow? Without the year I write it with no year.

S8. §2.1 Table 4. Remove the competency matrix. Replace it with a short paragraph: the critical competencies (structural, environmental, extreme winds, turbulence and DA, robotics, AI, vision and neural fields), the members who cover each one, and one sentence saying that gaps will be filled by new hires (students, postdoctoral fellows, technician). This also takes in DR 15 (Romanic under environmental and turbulence) and RS 13 (Snaiki under Theme D). Question: is it OK to write "new hires" with no number? I will not give a number unless you give me one.

S9. §4.1 the word "award." is highlighted. Question: what should change here? Options: (a) replace "the present award" with "the CFI and Quebec contributions"; (b) delete the clause.

S10. §5.1 "Recent event even after 2022". Add one sentence after DR 30 (see D10): "Post-tropical storm Fiona (September 2022) then became the costliest extreme weather event on record in Atlantic Canada, with more than $800 million in insured damage (IBC, 2023)." Source: Insurance Bureau of Canada, 5 Jan 2023. Question: is Fiona OK, or do you prefer a later wind event (2023 to 2026)? If so, name it and I will find a source.

S11. Spelling. You changed "recognised" to "recognized" and "mobilised" to "mobilized". Should I switch to -ize in all of 03 (and in 01, 02, 09 for consistency)?

## B. Romanic (DR)

D3. Active-grid novelty. Accept. Cite Catarelli et al. (2020), the UF NHERI Terraformer (1116 elements) and Flow Field Modulator (319 fans). Move the novelty to "automated inflow, robotic probing and the wind twin in one loop".

D4. "Not yet applied to ABL wind engineering". Accept: this claim is wrong. Use Romanic's wording with Shields et al. (2023). I also add Humml et al. (2023), raised by Snaiki (R3), who used a robot-moved multi-hole probe with real-time adaptive sampling at ETH Zürich:
"Active learning has recently been used to select roughness configurations in a boundary layer wind tunnel (Shields et al., 2023), and a robot-guided multi-hole probe has been steered by real-time uncertainty estimates in an aerodynamic wind tunnel (Humml et al., 2023). In both cases the inflow and the sampling were treated separately. The proposed platform links them: the same loop decides the inflow, where to measure with the robotic arms, and assimilates each measurement into the DAWT."

D5. Helium stratification. Accept the concern. My rough check, using 1.80 m test section, 0.5 m boundary layer, 3 m/s at its top, and a mild bulk Richardson number of -0.1: about 20 % helium by volume would be needed over the full boundary layer, which is about 0.4 m³/s of helium, or a few standard cylinders per minute. Also, a light gas cannot create a stable layer at the floor. Thus, bulk stratification with helium is not realistic. Proposal: helium is used only for buoyant sources (buoyant plumes, exhausts and buoyant ventilation openings, matched by densimetric Froude number). Remove "stable, neutral and unstable stratification" from Theme B, item 2c, the DAWT metadata (§1.1, §1.2) and Table 3. 01 mentions stratification twice and would change the same way. The $3,200 budget line fits local sources and needs no change. Question: OK to drop stratification?

D6. Theme D downburst wording. Accept Romanic's text as it is. This also settles R4 (Snaiki, "downburst-like").

D7. Breakthrough 2. Accept his rewording. Cite Aboutabikh et al. (2019) and Le and Caracoglia (2019) as the first two. Also, add one clause in §1.1: "downburst-like outflows have been generated in conventional tunnels with active blade systems (Le and Caracoglia, 2019; Aboutabikh et al., 2019)".

D8. Table 1 circle criteria and the WindEEE robot arm. Settled by S4 (table removed). No mention of the WindEEE arm, as he advised.

D10. Gust time scale. Accept. His numbers check out: time scale = (1/300)/(1/2.5) = 1/120, so 60 s becomes 0.5 s. Use his wording (iterative learning control between runs, 10 to 20 repetitions, acquisition synchronised to the flap trigger). The 10 to 20 comes from Romanic, who is a team member. Question: OK to use it?

D11. The twin is steady. Accept. Add to Pillar 3 methodology: "For non-stationary events, the DAWT stores phase-averaged reconstructions over the ensemble of repeated runs, synchronised to the flap trigger, so that the twin resolves the time evolution of each event." This depends on R20 (probe frequency response).

D15. Romanic role. Add his lidar sentence after the WindEEE sentence, as he wrote it. The Table 4 circles are handled by S8.

D30. Derecho. Add his sentence. Source for the facts: Northern Tornadoes Project, Western University, and IBC (insured damage above $875 million). I will cite the IBC release so the sentence has a reference.

## C. Snaiki (RS)

R3. Humml et al. (2023) is verified (Flow 3, E3) and goes into D4. "Chauhan et al. (2026)": I found the UF active-learning roughness work by Chauhan, Ojeda-Tuz, Shields and Masters, but no confirmed 2026 paper. I cite Shields et al. (2023), which has Chauhan as co-author. Question for Snaiki (through you): the exact title or DOI of Chauhan et al. (2026), if he wants it cited.

R4. "Downburst-like outflows". Accept, through D6.

R5. "Hundreds" of morphologies. Make it clear: "hundreds of combinations of urban morphology, inflow condition and wind direction". Add to Pillar 2 methodology: "Models are built from modular building blocks, so that a test matrix of plan density, height variability and wind direction can be covered with short changeovers." No number added.

R7. FIU partial active flow control. Settled by S4 (table removed). FIU is not named in the new paragraph.

R8. Lateral uniformity. Accept. Add to Pillar 1 methodology: "Because the five monitoring probes lie on one vertical line, the robotic arms will verify the lateral uniformity of the converged inflow across the turntable before each campaign."

R9. Generalization. Accept. Pillar 3 validation becomes: "by leaving out a subset of probe measurements, and by predicting wind directions and urban layouts not used in training."

R13. Snaiki under Theme D. Accept: "Theme D: Extreme wind modelling (Stathopoulos, Romanic, Snaiki)". This matches §2.1.

R19. ProCAP vs arms and cameras. Add one sentence to item 2a: the robotic arms only position the probe; ProCAP adds the probe-camera synchronisation and software that record velocity while the probe moves continuously, and build the mean-field map in real time. Thus, it replaces stop-and-measure traversing, and the arms and Module 3 cameras alone cannot do this. Question: does the ProCAP quote confirm continuous-motion acquisition and real-time mapping? I will copy its wording.

R20. Probe frequency response. Accept: about 50 Hz cannot resolve turbulence spectra at model scale. Change the 3b need from "turbulence statistics" to "mean velocity and low-order statistics in separated flow at high flow angles". Turbulence spectra come from fast-response probes. Question: does the lab already own fast-response probes (Cobra or hot-wire) that I can name as existing equipment in §3? If not, adding them would change the budget, and that is your decision.

## New references (all checked)

- Aboutabikh, M., Ghazal, T., Chen, J., Elgamal, S., Aboshosha, H. (2019). Designing a blade-system to generate downburst outflows at boundary layer wind tunnel. J. Wind Eng. Ind. Aerodyn. 186, 169-191. https://doi.org/10.1016/j.jweia.2019.01.005
- Cao, S., Nishi, A., Hirano, K., et al. (2001). An actively controlled wind tunnel and its application to the reproduction of the atmospheric boundary layer. Boundary-Layer Meteorol. 101, 61-76. https://doi.org/10.1023/A:1019288828837
- Cao, S., Cao, J. (2017). Toward better understanding of turbulence effects on bridge aerodynamics. Front. Built Environ. 3, 72. https://doi.org/10.3389/fbuil.2017.00072
- Catarelli, R.A., Fernández-Cabán, P.L., Phillips, B.M., Bridge, J.A., Masters, F.J., Gurley, K.R., Prevatt, D.O. (2020). Automation and new capabilities in the University of Florida NHERI Boundary Layer Wind Tunnel. Front. Built Environ. 6, 558151. https://doi.org/10.3389/fbuil.2020.558151
- Humml, J., Schaufelberger, F., Rösgen, T., Meyer, D.W. (2023). Real-time flow measurement system: physics-informed reconstruction and sampling strategy. Flow 3, E3. https://doi.org/10.1017/flo.2022.32
- Le, V., Caracoglia, L. (2019). Generation and characterization of a non-stationary flow field in a small-scale wind tunnel using a multi-blade flow device. J. Wind Eng. Ind. Aerodyn. 186, 1-16. https://doi.org/10.1016/j.jweia.2018.12.017
- Shields, M.D., Gurley, K.R., Catarelli, R., Chauhan, M., Ojeda-Tuz, M., Masters, F.J. (2023). Active learning applied to automated physical systems increases the rate of discovery. Sci. Rep. 13, 8402. https://doi.org/10.1038/s41598-023-35257-7
- IBC (2022). News release on insured damage from the 21 May 2022 derecho (ranked 6th largest insured loss event in Canada). Insurance Bureau of Canada. https://www.ibc.ca/news-insights/news/derecho-storm-ranks-6th-largest (I will copy the exact title from the page when I edit 03)
- IBC (2023). Insured damages from Hurricane Fiona now over $800 million. Insurance Bureau of Canada. https://www.ibc.ca/news-insights/news/insured-damages-from-hurricane-fiona-now-over-800-million

Verified but not proposed (Romanic listed them as optional): Aldereguía Sánchez et al. (2023), Appl. Sci. 13, 8064, https://doi.org/10.3390/app13148064; Yuan et al. (2024), Phys. Fluids 36, 077152, https://doi.org/10.1063/5.0220379. I can add them if there is space.

## Effect on length

Removing Tables 1 and 4 saves about 0.6 page. The new text adds about 0.5 page. I will check the page count after the edit.
