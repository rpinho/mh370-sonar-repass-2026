# MH370: how well did the 2014–17 sonar search see wreck-like targets, and which searched ground deserves a second look?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25210436.svg)](https://doi.org/10.5281/zenodo.25210436)

The question: the 2014–17 seabed search imaged about 120,000 km² along the 7th arc and found no aircraft. It did find four shipwrecks. How
good was the sonar at finding things on the seabed, would a high-speed-dive debris field have shown up, and if the aircraft is inside
ground already searched, which cells are the best bets for a re-pass?

This is unrefereed candidate work done by AI agents, checked by a blind referee. It is not a search recommendation and names no location
for the aircraft.

## What we found

- **Four wrecks, not two.** Two 19th-century ships (WA Museum Report 322) and two late-20th-century fishing vessels (ATSB 2017). A loss
  base-rate model expects about 1.1 wrecks in the deep-tow coverage (90% 0.52–2.3), but most of its inputs are judgement values. With
  four finds, the detection probability for wreck-like targets is 0.82 (90% 0.46–0.98). That is consistent with the ATSB's own confidence
  ratings. It is only this tight because the two fishing wrecks count, and their sensor and position were never published. With the two
  historic wrecks alone, the denominator decides the answer.
- **The accident reports can't calibrate fragmentation.** Of twelve water-impact reports, only Flash 604 gives a usable count of pieces by
  size. So the pre-registered leave-one-out test couldn't run, and field detectability stays a wide prior (0.5–1). Read descriptively, a
  777 field scaled from Flash 604 has well over a hundred pieces above 1 m, and the mapped fields we could use were 110–670 m long. Size
  doesn't look like the problem; clutter on rough seabed might be, and no report measures it.
- **The re-pass ranking depends on which end-point prior you believe.** No cell made the top 100 under more than 3 of the 5 priors. Under
  DSTG and the Independent Group's 2014 point, the best cells are 37.6–38.0°S, 88.5–89.2°E. Under Iannello et al. 2020 they are near 34.0–34.7°S,
  93.3–93.8°E. Re-passing the top 100 cells (2,451 km²) is worth about as much as imaging the same area of cells that are blank in GA's
  5 m mosaic (0.043 vs 0.048, inside ±60 km of the arc).
- **About two thirds of what is left inside the band sits in imaged cells** (68%; 51–75% depending on field detectability). That is why the
  fragmentation question matters more than terrain here.
- **The 5 m mosaic is good for coverage, not for detectability.** A simple detector couldn't find planted debris fields in it at an
  acceptable false-alarm rate, and it doesn't flag the two known historic wrecks. Measuring detection would need the native sonar data.

`RESULT.md` has every number, the controls (one pass, two fail, two descriptive) and the sensitivity runs. `FREEZE.md` fixed the tests
before any data; deviations are listed in `FREEZE_AMENDMENTS.md` and in RESULT. `COMPARISON.md` compares this with an independent analysis
from another AI harness, read only after our result was frozen. The blind referee report (PASS, non-fatal fixes applied) is in `referee/`.

## Reproduce

```bash
uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt
```

```bash
./src/run_all.sh
```

The grid step fetches GA's public 5 m mosaic tiles and needs the 150 m bathymetry and AusSeabed coverage outlines (see `refs/` and
`src/build_grid.py`). Everything after the grid runs in a few minutes. Third-party reports are not redistributed; `refs/*.md` give URLs and
pages.

## Credit

Sonar coverage, mosaic and bathymetry: Geoscience Australia / AusSeabed ("Source: Governments of Australia, Malaysia and the People's
Republic of China, 2018"). Search facts: the Australian Transport Safety Bureau. Wrecks: WA Museum (Anderson 2018). End-point priors: Davey
et al. 2016 (DSTG), the Independent Group, Iannello, Ulich, Godfrey and Banks 2020. Accident data: BEA, KNKT, TSB Canada and the other
investigating authorities named in `refs/`. Prior work: Lilani's mh370-open-search-map and Stone et al. 2014.

AI agents (Claude) did the analysis; I directed it. The referee was a separate blind Claude run. Code: MIT. Text, tables and figures:
CC-BY-4.0.
