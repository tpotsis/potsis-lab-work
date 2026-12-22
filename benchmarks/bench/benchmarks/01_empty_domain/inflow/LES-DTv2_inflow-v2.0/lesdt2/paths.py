"""Data locations used by LES-DT v2. Code only; no data is shipped with the repository.

Override with environment variables when the data live elsewhere:
    LESDT2_CWT_DIR   folder IncidentFlow of the Montreal CWT dataset
                     (statistics.csv and Model_A_emptyWT_900mm_from_centre_txt/)
"""
import os

CWT_DIR = os.environ.get(
    "LESDT2_CWT_DIR", "/home/potsis/links/scratch/TS1/zenodo_montreal_les_wt/IncidentFlow")
TARGET_CSV = os.path.join(CWT_DIR, "statistics.csv")


def resolve(path, base):
    """Expand ~ and $VARS; a relative path is taken relative to `base` (the config's folder)."""
    if path is None:
        return None
    p = os.path.expandvars(os.path.expanduser(path))
    return p if os.path.isabs(p) else os.path.normpath(os.path.join(base, p))
