# LES-DT v2: wind tunnel inflow for LES in OpenFOAM

LES-DT v2 generates a time-varying inlet velocity for an OpenFOAM LES of an
atmospheric boundary layer wind tunnel, so that the incident flow at the model
location reproduces a target exposure: mean velocity U(z), turbulence intensity
TI(z), integral length scale Lux(z) and the u-spectra.

Potsis Lab, Concordia University (Prof. Theodore Potsis).

## Releases

| tag | exposure | config | status |
|---|---|---|---|
| `inflow-v2.0` | Montreal CWT incident flow (LES-DT v2 iteration it8) | `configs/cwt_montreal_it8/` | released; regenerates the it8 boundaryData exactly |
| `inflow-v2.1` | TPU suburban, alpha = 1/4, 1:400 | `configs/tpu_suburban/` | in preparation (itTPU1) |

Cite the tag in every case and report that uses an inflow from this repository.

## Method in short

1. **Records.** 22 wind tunnel hot-wire records (3 to 450 mm, 1000 Hz) give u, v, w.
2. **Enrichment** (`method: hybrid`). Each record is played `time_stretch` times
   slower and resampled to `f_in` = 5000 Hz. Above a crossover frequency f_x the
   spectrum is extended by spectral representation (SRM), conditioned on the record,
   so the inlet carries energy up to the grid cutoff.
3. **Step 3 multipliers.** Mean and r.m.s. at each height are rescaled to an
   inflow profile (`modification`) chosen so that the incident flow at x = 1.0 m,
   after the decay along the empty fetch, matches the target. For it8:
   sigma_in = sigma_in(it7) * clip((TI_tgt / TI_inc(it7))^2.5, 0.9, 1.4).
4. **Writing.** The series are written as `constant/boundaryData/<patch>` at the 22
   heights on two lateral lines y = -1.9 and +1.9 m.
   `timeVaryingMappedFixedValue` with `planarInterpolation` maps them to the faces.

## Layout

```
lesdt2/     library: WT records, enrichment (inflow.py), SRM (synthetic.py), spectra, OpenFOAM I/O, data paths
scripts/    dt2_inflow.py (generate), dt2_setup_case.py (case + job), dt2_post.py (incident statistics),
            dt2_step3.py (multipliers), comparison and figure scripts
tools/      compare_boundarydata.py (regeneration check), plot_inflow_spectra_monitor.py
templates/  fvSchemes, fvSolution, transport/turbulence properties, probesIncident (x = 1.0 m, y = 0, 22 heights)
mesh/       blockMesh generator and spacing check for the empty-domain meshes
configs/    one folder per released inflow: run config (json) + step-3 table (csv)
docs/       validation figures
```

## Requirements

- Python 3.13 with numpy, scipy, matplotlib (on Alliance clusters:
  `module load python/3.13 scipy-stack`).
- OpenFOAM v2012 (`module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3 openfoam/v2012`).
- Data, not in this repository:
  - wind tunnel records: the config's `wt_dir` (one `<z_mm>.txt` per height, columns u v w);
  - Montreal CWT target, folder `IncidentFlow` of the dataset (`statistics.csv` and the
    900 mm time series). Set `LESDT2_CWT_DIR` if it is not at the default in `lesdt2/paths.py`.

Paths in a config may be relative to the config file and may use `~` and `$VARS`.

## Use

### 1. Check the inflow (report only, nothing written)

```sh
python scripts/dt2_inflow.py configs/cwt_montreal_it8/cwt_montreal_it8.json --case <case>
```

This writes `<case>/inflow_report_<name>/` with `inflow_profiles_<name>.png`,
`inflow_spectra_<name>.png` and `inflow_stats_<name>.csv`. Look at them first.

### 2. Set up a case whose job generates the inflow at run time (recommended)

```sh
python scripts/dt2_setup_case.py --case <case> --mesh <meshCase> --name <run> \
    --endTime 12 --nprocs 192 --hours 30 \
    --inflow-config configs/cwt_montreal_it8/cwt_montreal_it8.json \
    --init <case>/inflow_report_<name>/inflow_stats_<name>.csv
sbatch <case>/run_v2_<run>.sh
```

The job writes the inflow (60000 steps x 2 = 120 000 time folders, about 240 000
files) to node-local `$SLURM_TMPDIR`, links `constant/boundaryData` to it, then runs
pimpleFoam. Nothing is written to the shared file system, so the file-count quota is
not used. Generation takes about 6 min. The seed is in the config, so a restart
regenerates the identical inflow. The run must fit on one node (192 cores on
Rorqual), because `$SLURM_TMPDIR` is local to the node.

Tested: the release regenerates all 120 000 it8 time folders into `$SLURM_TMPDIR`
with the same names and values as the original it8 boundaryData (every 600th folder
compared, max |dU| = 0). A serial pimpleFoam v2012 case reading `boundaryData` through the link gives
U fields byte-identical to the same case with `boundaryData` copied in.

### 3. Or write boundaryData into the case

```sh
python scripts/dt2_inflow.py <config> --case <case> --write
```

### 4. Incident flow statistics

```sh
python scripts/dt2_post.py --case <case> --label <run> --delta 0.023
```

reads `postProcessing/probesIncident` and writes U, TI, Lux and spectra against the target.

## inflow-v2.0: Montreal CWT (it8)

Mesh D23 (`MeshBirthNewEmpty_Uniform/D23mm`), 12 s, 192 cores, about 22 to 25 h on Rorqual.
Incident flow at x = 1.0 m, y = 0, t = 2 to 12 s, 8 to 450 mm:

| quantity | result |
|---|---|
| U | mean abs. error 2.1 %, max 5.7 % (40 to 60 mm) |
| TI | mean abs. error 2.6 % |
| Lux | median ratio to target 0.94 |

![Incident TI and Lux, it8 vs CWT](docs/figures/incident_ti_lux_DTv2_hyb_zm_s20_D23_it8.png)
![Imposed inflow profiles, it8](docs/figures/inflow_profiles_DTv2_hyb_zm_s20_D23_it8.png)
![Imposed inflow u-spectra, it8](docs/figures/inflow_spectra_monitor_DTv2_hyb_zm_s20_D23_it8.png)

Spectra: bin-averaged to 1000 Hz, Welch with 4096 points, 50 % overlap, Hann window,
no smoothing.

## Licence

To be chosen before publication (see `LICENSE`).
