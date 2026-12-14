#!/bin/sh
# Rebuild every result from refs/ and the cached public inputs. Python: .venv (numpy scipy pillow rasterio shapely pyproj).
set -e
cd "$(dirname "$0")/.."
PY=".venv/bin/python -I"
$PY src/build_grid.py          # GA 5 m tiles (z12) + outlines + 200 m bathy -> work/grid.npz
$PY src/wreck_base_rate.py     # independent loss-base-rate denominator -> refs/wreck_base_rate.json, work/base_rate_draws.npz
$PY src/pod46.py               # Q46 -> results/pod46.json
$PY src/frag.py                # Q16 + C3 -> results/frag.json
$PY src/c2_planted.py          # C2, C4 (z14 tiles)
$PY src/combine.py --draws 4000 --tag main   # ranking + C1 + C5
for a in "--sd 15 --tag sd15" "--sd 40 --tag sd40" "--arc-shift -8 --tag arc_m8" "--arc-shift 8 --tag arc_p8" "--h-fixed 0.99 --tag h099" "--h-fixed 0.5 --tag h050"; do
  $PY src/combine.py --draws 2000 --no-controls $a
done
