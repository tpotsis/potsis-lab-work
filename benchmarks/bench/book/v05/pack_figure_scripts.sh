#!/bin/bash
# Copy the scripts behind every figure of book draft v0.5 into shared/book/v05_figure_scripts
set -e
B=/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks
D=$B/shared/book/v05_figure_scripts
mkdir -p $D/scripts $D/data
cd $B/book/figures/scripts
cp bookstyle.py fig01_global_circulation.py fig02_abl_structure_v4.py fig03_abl_wind_characteristics_v2.py \
   fig04_power_spectral_density_v2.py fig05_bluff_body_flow.py fig06_davenport_chain.py fig07_cp_distribution.py \
   fig07_data.py fig08_vortex_shedding.py fig08_data.py fig09_fullscale_comparison.py fig09_data.py \
   fig10_wind_tunnel_v3.py fig12_synoptic_nonsynoptic.py figN1_turbulent_interface.py figN2_cylinder_regimes.py \
   figN5_energy_cascade.py figN7_law_of_wall.py fig16_stagnation_anomaly.py fig13_spectrum_decomposition_v2.py \
   figN8_filter_kernels.py figN10_anisotropic_filter.py figN9_grid_points_re.py fig14_fvm_control_volume.py \
   fig15_pressure_velocity_algorithms.py fig19_numerical_diffusion.py fig20_cfl_timestep.py fig21_richards_hoxey.py \
   fig23_inflow_generation.py fig22_cwe_domain.py fig24_openfoam_case_tree.py fig25_mesh_workflow.py \
   fig26_empty_domain_benchmark.py fig26_data.py tab_kolmogorov_scales.py $D/scripts/
cp ../data/*.csv $D/data/
ls $D/scripts | wc -l
ls $D/data
du -sh $D
grep -n "def save" -A4 bookstyle.py
