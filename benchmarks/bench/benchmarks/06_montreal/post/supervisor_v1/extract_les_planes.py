#!/usr/bin/env python
"""Extract UMean / UPrime2Mean on the seven measurement planes (no full volume)."""
import gc
from pathlib import Path

import pyvista as pv

OUT_DIR = Path("/home/potsis/links/scratch/TS/zenodo_montreal_les_wt")
HEIGHTS_M = [0.004, 0.020, 0.050, 0.080, 0.100, 0.200, 0.300]
KEEP = {"UMean", "UPrime2Mean"}
SOURCES = {
    "SW": Path("/home/potsis/links/scratch/DGXA/TS/5x5_Anisotropy_Production_foam/"
               "montreal_0deg_anisotropy_production.vtu"),
    "NE": Path("/home/potsis/links/scratch/DGXA/TS/90_5x5x_Anisotropy_Production_foam/"
               "montreal_90deg_anisotropy_production.vtu"),
}


def process(dkey, src):
    print(f"\n=== {dkey}: reading {src.name} ===", flush=True)
    mesh = pv.read(str(src))
    print(f"  cells={mesh.n_cells:,}", flush=True)
    for coll in (mesh.point_data, mesh.cell_data):
        for name in list(coll.keys()):
            if name not in KEEP:
                del coll[name]
    dest = OUT_DIR / "LES-DT" / dkey / "fields"
    dest.mkdir(parents=True, exist_ok=True)
    for z in HEIGHTS_M:
        slc = mesh.slice(normal="z", origin=(0.0, 0.0, z))
        ug = slc.cast_to_unstructured_grid()
        fn = dest / f"les_field_{dkey}_z{int(z*1000):03d}mm.vtu"
        ug.save(str(fn))
        print(f"  z={z:.3f} m  cells={slc.n_cells:,}  {fn.name}  "
              f"{fn.stat().st_size/1e6:.1f} MB", flush=True)
        del slc
    del mesh
    gc.collect()


def main():
    for dkey, src in SOURCES.items():
        process(dkey, src)
    print("\nplane VTUs done.", flush=True)


if __name__ == "__main__":
    main()
