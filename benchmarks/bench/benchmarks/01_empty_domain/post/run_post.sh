#!/bin/bash
# Post-processing of a finished case-01 run (light, serial; a few minutes on the login node).
#   ./post/run_post.sh <run_dir> <name>
# Writes into <run_dir>/post_<name>/ :
#   1. dt2_post.py (inflow-v2.0): incident U, TI, Lux, spectra at x = 1.0 m against the CWT target
#   2. Fig 26 of the book: Iu along the fetch at 80 and 300 mm, t = 2-12 s
set -e
HERE=$(cd "$(dirname "$0")/.." && pwd)
RUN=${1:?usage: run_post.sh <run_dir> <name>}
NAME=${2:?usage: run_post.sh <run_dir> <name>}
REL=$HERE/inflow/LES-DTv2_inflow-v2.0
OUT=$RUN/post_$NAME
module load python/3.13 scipy-stack
mkdir -p "$OUT"
python "$REL/scripts/dt2_post.py" --case "$RUN" --label "$NAME" --delta 0.023 --tstart 2.0 --out "$OUT"
PP=$RUN/postProcessing OUT=$OUT/fig26_stats_$NAME.csv python "$HERE/validation/book/fig26_data.py"
STATS=$OUT/fig26_stats_$NAME.csv TGT=$HERE/reference/cwt_incident_statistics.csv FIGOUT=$OUT \
    python "$HERE/validation/book/fig26_empty_domain_benchmark.py"
echo "post-processing in $OUT"
