# Python scripts for the figures of book draft v0.5

Draft: shared/book/CWE_v0.5_full_book.docx (Chapter 2 also in shared/book/Chapter2_v1.00.docx).
All 30 drawn figures have a script. The 7 proposed figures marked "to be drawn" or "pending" (1.5, 1.6, 1.9, 1.12, 2.4, 2.5, 2.12) have no script yet.

Run: `python scripts/<name>.py` (matplotlib, numpy, pandas, PIL). Every script imports `bookstyle.py` (common style: STIX serif, 6.5 in wide, 300 dpi) and writes `<name>_vN.png` to `../png`. Scripts marked "data" read a csv in `data/`, made by the `*_data.py` script beside it. Four scripts read files on the cluster by absolute path (column "Input").

| Fig. | Title | Script | Input |
|---|---|---|---|
| 1.1 | Global atmospheric circulation | fig01_global_circulation.py | none (schematic) |
| 1.2 | ABL structure over open, suburban and urban terrain | fig02_abl_structure_v4.py | your draft picture image3.png (book/draft/media/media/image3.png) |
| 1.3 | ABL wind characteristics | fig03_abl_wind_characteristics_v2.py | ASCE 7-98 C6-4 constants in the script |
| 1.4 | PSD of u at z = 10 m | fig04_power_spectral_density_v2.py | Zenodo Montreal empty WT record, IncidentFlow/Model_A_emptyWT_900mm_from_centre_txt/20.000 (Ve).txt |
| 1.7 | Flow around a sharp-edged bluff body | fig05_bluff_body_flow.py | none (schematic) |
| 1.8 | Surface Cp distribution | fig07_cp_distribution.py | data: tpu112_0deg_meanCp_025.csv (fig07_data.py, TPU 1:1:2) |
| 1.10 | Vortex shedding and Strouhal number | fig08_vortex_shedding.py | data: tpu112_0deg_CL_025.csv, _CL_psd_025.csv (fig08_data.py, TPU 1:1:2) |
| 1.11 | Davenport wind loading chain | fig06_davenport_chain.py | none (diagram) |
| 1.13 | Concordia boundary layer wind tunnel | fig10_wind_tunnel_v3.py | Zenodo geometry/Montreal_city_SW.stl |
| 1.14 | Inter-facility scatter of Cp | fig09_fullscale_comparison.py | data: fig09_row3.csv (fig09_data.py, TPU112A + CWT 112 taps) |
| 1.15 | Synoptic vs non-synoptic profiles | fig12_synoptic_nonsynoptic.py | none (formulas) |
| 2.1 | Turbulent/non-turbulent interface | figN1_turbulent_interface.py | none (synthetic, Klebanoff 1955 erf) |
| 2.2 | Cylinder regimes vs Re | figN2_cylinder_regimes.py | none (schematic) |
| 2.3 | Energy cascade | figN5_energy_cascade.py | none (Pope 2000 model spectrum) |
| 2.6 | Law of the wall | figN7_law_of_wall.py | none (Spalding 1961, rough log law) |
| 2.7 | Stagnation-point anomaly of k-eps | fig16_stagnation_anomaly.py | none (model equations) |
| 2.8 | Spectrum decomposition RANS/URANS/LES | fig13_spectrum_decomposition_v2.py | none (after Sagaut 2006 Figs 1.1-1.3) |
| 2.9 | Filter kernels | figN8_filter_kernels.py | none (formulas) |
| 2.10 | Anisotropic filters | figN10_anisotropic_filter.py | none (formulas) |
| 2.11 | Grid points vs Re | figN9_grid_points_re.py | none; writes check csv figN9_grid_points_check.csv |
| 2.13 | Finite volume discretisation | fig14_fvm_control_volume.py | none (diagram) |
| 2.14 | SIMPLE, PISO, PIMPLE | fig15_pressure_velocity_algorithms.py | none (diagram) |
| 2.15 | Numerical diffusion | fig19_numerical_diffusion.py | none (1D advection test) |
| 2.16 | Courant number and time step | fig20_cfl_timestep.py | none (formulas) |
| 2.17 | Richards and Hoxey profiles | fig21_richards_hoxey.py | none (formulas) |
| 2.18 | LES inflow methods | fig23_inflow_generation.py | none (diagram) |
| 2.19 | CWE domain and BCs | fig22_cwe_domain.py | none (diagram) |
| 2.20 | OpenFOAM case tree | fig24_openfoam_case_tree.py | none (diagram) |
| 2.21 | blockMesh/snappyHexMesh workflow | fig25_mesh_workflow.py | none (diagram) |
| 2.22 | Empty-domain ABL benchmark | fig26_empty_domain_benchmark.py | data: fig26_it8_fetch_stats.csv (fig26_data.py, your it8 run); Zenodo IncidentFlow/statistics.csv; LES-DT1 inflow_stats_DTv2_hyb_zm_s20_D23_it8.csv |

Table 2.x (Kolmogorov scales): tab_kolmogorov_scales.py -> data/tab_kolmogorov_scales.csv.
Working copies stay in book/figures/scripts; this folder is a snapshot for v0.5.
