# RESULT: mh370_repass_1214 (LEADS #46 + #16): how well the 2014-17 sonar search detected wreck-like targets, and which searched cells deserve a re-pass

FREEZE 8148fd3; amendments A1-A3 in FREEZE_AMENDMENTS.md (all pre-outcome). Every number below comes from a file in `results/` written by
`src/` (`src/run_all.sh`), or from `refs/` where marked (accident and search facts). No location for the aircraft is claimed. This is not a search recommendation to any authority. SOCIAL EMBARGO.

## Headline
1. **Q46, detection from real targets.** The 2014-17 search found **4 wrecks**, not 2. Two are 19th-century (IOS-001 and IOS-002, WA Museum
   Report 322) and two are late-20th-century fishing vessels (ATSB, *The Operational Search for MH370*, 2017, exec. summary and p.90).
   An independent loss-base-rate model expects 1.07 wrecks (90% 0.52-2.30); its traffic volumes and loss rates are mostly UNVERIFIED
   judgement values (refs/wreck_base_rate.md), in the ~104,000 km² of deep-tow coverage, all eras.
   With n = 4, the detection probability for wreck-like targets as found (sonar plus human review of contacts; not an aircraft field,
   which h covers) is **q = 0.82 (90% 0.46-0.98)**. P(q < 0.3) = 0.008. With q = 0.9, P(n <= 4) = 0.987, so the
   ATSB's own >95%/70% confidence ratings are **not contradicted**. By the frozen rule this is not "denominator-limited" (CrI width 0.52), **but only because both fishing wrecks are counted**.
   Their sensor and position are unpublished (one was found in Mar 2016, after DHJ101's SAS began work), so they may not belong to a
   deep-tow q. With n = 3 the width is 0.598; with n = 2 (historic only) every variant is denominator-limited (width 0.66-0.69).
   That rule flatters the result, though: even at q = 1 the model gives P(n >= 4) = 0.052, and the two modern wrecks alone sit at P = 0.019
   against the modern part of the denominator. **Four finds is more than the documented losses predict.** The likely reason is a
   denominator that is too low (fishing losses, unlisted losses), not detection near 1. If the denominator is too low, q is overestimated.
   Historic only (n = 2): q = 0.73 (0.29-0.98) against the new pre-1946 denominator, 0.76 (0.32-0.98) against lead46's, 0.74 (0.30-0.98) pooled
   (`results/pod46.json`).
2. **Q16, fragmentation: not settled.** Twelve water-impact reports were read (refs/crash_set_A.md, crash_set_B.md). Only Flash 604 gives a usable size
   distribution (Swissair 111 gives one partial count, >= 16 wing pieces over ~1.2 m): of 39 sized pieces, 36 are >= 1 m, 22 >= 2 m, 10 >= 3 m and 5 >= 4 m, and these are lower bounds. No other high-energy case
   gives a size distribution, so the frozen leave-one-out (C3) could not run. By the freeze, the field-detectability factor h is a wide prior
   U(0.5, 1.0), labelled "not calibrated".
   - Read descriptively, the frozen model scaled from Flash 604 to a 175 t 777 predicts ~166 pieces >= 1 m. Every sensor would resolve that
     (h about 1.00), on the ATSB spec of a 2 m³ object to 1,000 m range.
   - The ATSB's own test over shipwreck #1 found a 200 x 200 m low-lying field detectable at nadir up to 200 m altitude on flat seabed
     (OPS p.89-90).
   - Excluding cases with an in-flight or disputed breakup (SilkAir 185, EgyptAir 804, SAA 295) and recovery boxes, the mapped
     fields in these reports were 110-670 m long, at 16-2,000 m depth (MH370: ~4,000 m). In this sample, a high-speed dive does not shrink the field below swath
     scale; the open question is clutter, not size.
   - The only report that comments on sonar detectability (Swissair 111, TSB) says rock outcrops and cobble made debris blend in on
     conventional sonar.
   - **Terrain:** only 36 of 4,315 searched cells have median slope >= 10° (on 200 m bathymetry), and 25% of searched cells (about half
     south of 39S, the rest at the bathymetry-strip edges) have no terrain values; the median slope is used there (`results/terrain_summary.json`).
     Under the frozen slope prior, POD at 10° is 0.88 of flat (90% 0.60-0.99) and at 15° 0.66, so the frozen "terrain-limited" test is
     **not met**; "stays detectable" is not met either (C3 failed), so the frozen outcome is **not settled**. The terrain factor is a prior,
     not data, and finer bathymetry would likely raise the terrain effect.
3. **Re-pass ranking: prior-dependent (frozen verdict).** **No cell** meets the frozen "robust" bar (P(top-100) >= 0.8 and top-100 under >= 4
   of 5 priors). No cell is in the top 100 under more than 3 of the 5 priors. Top-100 Jaccard between each single prior and the mixture: DSTG 0.55,
   IG (a SECONDARY source: the group's 2014 point, from a newspaper quote) 0.85, Iannello 0.03, ours (25199355) 0.005, flat 0.07.
   The re-pass list (`results/main/repass_ranked.csv`) is therefore a list per prior, not one answer:
   - Under DSTG the top 100 cells span 37.4-38.2S; under IG 37.6-38.0S. The mixture's top 100 are 94 cells at **37.6-38.0S,
     88.5-89.2E**, inside deep-tow coverage on slopes of 1-9° (the same ground where IOS-002 was found), plus 6 cells at 34.0-34.3S,
     93.6-93.9E.
   - Under Iannello's 2020 point, the top cells are **34.0-34.7S, 93.3-93.8E**, at the SAS-era coverage edge.
   - Under our own 25199355 prior, they run 34.3-37.1S, flat and spread out.
4. **Re-pass vs first pass.** Re-passing the mixture's top 100 cells (2,451 km²) would find the aircraft with probability **0.043** (inside
   the modelled ±60 km band). The same area of the best cells that are blank in GA's 5 m mosaic gives **0.048**. A re-pass of searched ground
   is roughly as good per km² as imaging the blanks, and 68% of the residual probability inside the band sits in imaged cells. That share is
   0.51 if h = 0.99 and 0.75 if h = 0.5, which is why Q16 matters. The best blanks cluster at 34.0-34.3S, 93.5-93.9E, inside the SAS hull
   but blank in the mosaic. AUV tracks drawn in ATSB Fig 65 (per the sibling lane mh370_search_theory_1213/s34_35_coverage) and Ocean Infinity 2018 may have
   covered them. That is unknown, not "never imaged".

## Controls
| Control | Result | Verdict |
|---|---|---|
| C1 pipeline calibration, 2,000 failed-search synthetic worlds, parameters drawn from their priors | top-50: predicted 0.035, observed 0.037 (90% 0.029-0.042); top-200: 0.121 vs 0.124 (0.110-0.134) | PASS |
| C2 planted fields in zoom-14 mosaic tiles (300 random searched cells, 1,200 plants) | the fixed detector could not reach 0.05 false alarms/km² (0.36 at its highest threshold); recovery 0.05 on slope < 5° | **FAIL**: mosaic not used for g; frozen slope prior kept |
| C3 leave-one-out on accident reports | 1 high-energy case with a fit (Flash 604); not runnable | **FAIL (not runnable)**: h = U(0.5, 1) |
| C4 real wrecks in the 5 m mosaic (descriptive) | neither IOS-001 nor IOS-002 is flagged within 500 m (max score 0.05 and 0.33 vs threshold 0.6). The IOS-002 tile shows a separate smooth high-resolution patch (investigation data) | the 5 m visualisation mosaic does not show the wrecks to this detector |
| C5 terrain shuffle (descriptive) | top-50 Jaccard with the real ranking 0.92 | terrain barely moves the ranking, on 200 m cell-median slopes with the frozen slope prior; the prior and coverage drive it |

What C2 and C4 mean: GA's 5 m tiles are a colour-mapped visualisation product, not the native 75 kHz/410 kHz data. They are good for
coverage (validated: the 38.4-38.9S box reads 1.000, a box outside the search reads 0) but not for measuring target detectability. A real
detectability map needs the native-resolution data.

## Sensitivity (A1 and post-outcome, labelled)
| Run | top-100 Jaccard vs main | residual share in imaged cells | top-100 find prob. | same-area blanks | top cell |
|---|---|---|---|---|---|
| across-arc sd 15 km | 0.59 | 0.80 | 0.073 | 0.037 | 37.78S 88.83E |
| across-arc sd 40 km | 0.69 | 0.60 | 0.030 | 0.047 | 34.28S 93.63E |
| arc shifted -8 km (A1) | 0.53 | 0.66 | 0.043 | 0.059 | 34.28S 93.63E |
| arc shifted +8 km (A1) | 0.54 | 0.67 | 0.043 | 0.049 | 37.83S 88.93E |
| h fixed 0.99 (post-outcome) | 0.67 | 0.51 | 0.048 | 0.097 | 34.28S 93.63E |
| h fixed 0.5 (post-outcome) | 0.90 | 0.75 | 0.033 | 0.025 | 37.78S 88.88E |
The top cell flips between the 37.8S/88.8E and 34.3S/93.6E clusters with the across-arc width, the arc used and h. The arc is a small circle
about 0N 64.5E with radius 43.941°, fitted to 26 ATSB 7th-arc GIS points (sd 0.016°, worst point 3.5 km off).

## What this could and could not see
- **Could:** check whether the wreck record fits the ATSB's confidence ratings (it does); show that the published accident reports do not
  calibrate a fragmentation-to-detection model (one usable case); show that a re-pass ranking from public data is set by the choice of
  end-point prior, not by terrain or sensor (on 200 m slopes with the frozen terrain prior).
- **Could not:**
  - the native sonar data, or ATSB's 2,510 km² of "lower-probability" polygons (not public as polygons). These would be the obvious re-pass
    layer, and the ATSB rated them at 50-90%.
  - the AUV footprint as its own layer (in GA's 5.7 GB phase-2 bundle; not downloaded);
  - Ocean Infinity 2018 and 2025-26 coverage;
  - positions of wrecks #3 and #4;
  - terrain south of 39S and at the band edges (25% of searched cells; median slope used there, flagged `terrain_missing` in the CSV);
  - anything outside ±60 km of the arc (glide scenarios).
- The SAS outlines are hulls; cells are gated on mosaic imaged fraction (c >= 0.5), not on the hull.

## Deviations from the freeze (from referee R1)
- FREEZE §2 named one `refs/SOURCES.md`; sources are spread over `refs/*.md` instead.
- FREEZE §3 listed the prior component among the Monte Carlo inputs; `combine.py` uses the equal-weight mixture in every draw, and each
  component separately for the robustness rule. The verdict does not depend on this (no cell is in the top 100 under more than 3 priors).
- A2 was written after the base-rate worker had reported Lambda (1.07) and the recount (4), though before any POD number. A3 was committed
  together with frag.json, so its pre-outcome timing can't be checked from git; it does not matter (h falls back to U(0.5, 1) either way).

## Prior work this builds on
ATSB 2017 *The Operational Search for MH370* (confidence ratings p.95, the shipwreck #1 detection test pp.89-90, four shipwrecks p.90). WA
Museum Report 322. Davey et al. 2016 (DSTG). Iannello, Ulich, Godfrey and Banks 2020. Our lead46 (mh370_search_theory_1213, unreleased) and its
gapcheck. Lilani's mh370-open-search-map (CC BY 4.0, Dec 2026): gap, AUV and terrain layers. Stone et al. 2014 (AF447 search theory).
Antigravity's mh370_sonar_fragmentation_pod, mh370_sas_swath_pod_map and mh370_armada_residual_map were not read before this file was
committed; the comparison is in COMPARISON.md.
