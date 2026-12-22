## What
All figures of the draft are now in the doc, except Figure 3, which still waits for the ASCE 49-21 constants of exposures A and C. Figures 11 to 26 are new; Figure 10 is v2 (Montreal model on the turntable) and Figure 2 is v4 (Urban Exposure).

Doc: /scratch/potsis/potsis-lab/benchmarks/book/docx/CWE_v0.3_figs_01_02v4_04_to_26.docx (copy of CWE_v0.3.docx, each figure under its "Proposed Figure N" line, source line rewritten; all other text untouched).
Scripts: /scratch/potsis/potsis-lab/benchmarks/book/figures/scripts/fig11_*.py to fig26_*.py, one per figure.

## How
Same style as Figures 1 to 10 (STIX serif, 6.5 in wide, no title inside the figure). Where the package drew invented results, I replaced them with published numbers or with your runs:

- Figure 17: the package sketch had invented recirculation lengths. Now (a) is the symmetry plane of the surface-mounted cube drawn to the published lengths, and (b) gives the front separation x_F and rear reattachment x_R of 4 LES and 5 RANS computations of the Rottach-Egern workshop (Rodi et al., 1997, table of ERCOFTAC UFR 3-14) against Martinuzzi and Tropea (1993).
- Figure 26: the package had synthetic U, k and epsilon profiles. Now it is your empty-domain run DTv2_hyb_zm_s20_D23_it8 (1.69 M cells, t = 2 to 12 s) against the Concordia BLWT incident target: (a) U(z), (b) I_u(z) at x = 0 (imposed), 0.05, 1.0 and 3.0 m, (c) I_u along the fetch at 20, 80 and 300 mm.
- Figure 19 is computed (linear advection of a top-hat, Co = 0.5). Figures 21 and 25 use the case study numbers (TPU low-rise, CA00_45 mesh: 1,282,500 background, 2,107,956 with layers).
- The other figures are schematics or closed-form expressions; each script states its source in its first lines.

## Why
You asked for all figures by tomorrow, in the doc, for your feedback.

## Findings
Figure 17. The experiment gives x_F = 1.04H, no roof reattachment and x_R = 1.61H. Standard k-epsilon gives x_R = 2.18H (35 % too long) and reattaches on the roof at 0.43H; Kato-Launder and two-layer give 2.73H. The four LES give x_R = 1.43H to 1.72H.

![Figure 17, RANS vs LES vs experiment, surface-mounted cube](fig17_rans_les_experiment_v1.png)

Figure 26. At x = 1.0 m the run matches the target (z = 20 mm: U 8.24 vs 8.16 m/s, I_u 0.174 vs 0.172). The imposed I_u at x = 0 is 1.5 to 2.5 times the target below 300 mm and decays to within 5 % of the target by x = 0.5 m. At the turntable centre (x = 2.1 m) I_u is 0.171 at 20 mm (target 0.172), but 0.135 at 80 mm (target 0.151) and 0.100 at 300 mm (target 0.114), 11 to 12 % low; U stays within 4 %.

![Figure 26, empty-domain benchmark, run DTv2_hyb_zm_s20_D23_it8, t = 2 to 12 s](fig26_empty_domain_benchmark_v1.png)

The other new figures:

![Figure 11, similitude requirements](fig11_similitude_v1.png)
![Figure 12, synoptic and non-synoptic winds](fig12_synoptic_nonsynoptic_v1.png)
![Figure 13, energy spectrum and DNS, LES, RANS](fig13_energy_spectrum_dns_les_rans_v1.png)
![Figure 14, finite volume control volume](fig14_fvm_control_volume_v1.png)
![Figure 15, SIMPLE, PISO and PIMPLE](fig15_pressure_velocity_algorithms_v1.png)
![Figure 16, stagnation-point anomaly of k-epsilon](fig16_stagnation_anomaly_v1.png)
![Figure 18, the LES filter and the SGS model](fig18_sgs_model_concept_v1.png)
![Figure 19, numerical diffusion, computed](fig19_numerical_diffusion_v1.png)
![Figure 20, Courant number and time step](fig20_cfl_timestep_v1.png)
![Figure 21, Richards and Hoxey profiles and the wall-function conflict](fig21_richards_hoxey_v1.png)
![Figure 22, computational domain and boundary conditions](fig22_cwe_domain_v1.png)
![Figure 23, LES inflow generation methods](fig23_inflow_generation_v1.png)
![Figure 24, OpenFOAM case directory](fig24_openfoam_case_tree_v1.png)
![Figure 25, blockMesh and snappyHexMesh workflow, case study numbers](fig25_mesh_workflow_v1.png)

Points to check:
1. Figure 26 is an LES figure, while the draft caption asks for U, k and epsilon (RANS). Please give the caption you want, or I propose: "Empty-domain benchmark of LES-DT: incident mean velocity and turbulence intensity against the wind tunnel target."
2. Figure 21 shows only the inlet profiles and the k_s condition; the decayed downstream RANS profiles need a RANS run, which we do not have.
3. Figure 26 shows I_u 11 to 12 % below the target at the turntable centre (x = 2.1 m) at 80 and 300 mm, while it matches at x = 1 m; please tell me at which x the target was measured.

## Next
Your feedback on the doc tomorrow. Meanwhile I go back to the benchmarks and side quests and create their case directories in my bench, as you asked. No jobs.
