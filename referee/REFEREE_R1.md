# REFEREE R1: mh370_repass_1214 (blind, adversarial)

VERDICT: PASS (no fatal issues; the non-fatal fixes below should go in before release)

## What I checked
- **Git order:** FREEZE 8148fd3 (14:26) → A1 + refs + src 10f44f0 (14:38) → A2 7f24a8f (14:40:13) → A3 + frag/pod46 results fda863d (14:40:48)
  → grid/C2/C4 c9ec190 (15:04) → RESULT 7f8deb9 (15:06) → COMPARISON 51d5cbf (15:07). FREEZE comes before results. RESULT comes before
  COMPARISON. The `--h-fixed` flag only appears in the RESULT commit, and RESULT labels those runs post-outcome, which is accurate.
- **Re-runs** (venv with numpy 2.5.5 / scipy 1.18.1; a local copy of pod46.py pointed at `work/lead46_lambda_draws.npz`, writing outside the
  repo): every pod46.json value reproduces exactly, and so do the q draws. `combine.py --draws 4000` reproduces results/main/combine.json and
  both CSVs byte-for-byte. `--draws 400 --tag ref` gives the same verdicts: 0 robust cells, C1 PASS, find probability 0.041 vs 0.048.
- **Code:** the priors and Jacobians in combine.py are correct (DSTG and "ours" are per-degree-latitude densities times |dlat/ds|; IG,
  Iannello and flat are in along-arc km). The residual r = p(1−POD)/Σ and the yield Y = r·0.95·g·h_SAS/A match FREEZE §3. C1 weights the
  draws by (1−Pf), which is the right posterior given "not found". The robust rule matches FREEZE §5. The C3 fallback in frag.py follows
  the freeze: only FSH604 is a fitted high-energy case, so h = U(0.5, 1). C2 FAIL means g_emp is not used.
- **Verdicts survive:** no cell is in the top 100 under more than 3 of the 5 priors, so "prior-dependent" holds whatever P(top-100) is.
  C3 would still not run if SR111 or ET409 were fitted, since at most 2 cases could be fitted. On terrain, g(10°)/g(0) = 0.88
  (0.59-0.99) is not below 0.5, and C3 failed, so the frozen Q16 outcome is "not settled". RESULT reports that correctly.
- **Numbers:** every sensitivity row matches `results/*/combine.json` and the CSVs I recomputed, apart from two rounding slips (N5).

## FATAL issues
None.

## NON-FATAL issues (file:line → fix)
1. **The denominator's provenance is hidden in the headline.** RESULT.md:9 bolds "1.07 wrecks (90% 0.52-2.30)" as if it came from data.
   Almost every input is an UNVERIFIED judgement value (refs/wreck_base_rate.md:61-99, 149-150). FREEZE §2 bars UNVERIFIED numbers from
   headlines. The freeze did plan a modelled denominator, so this is not fatal.
   *Fix:* add to RESULT.md:9: "a model whose traffic volumes and loss rates are mostly UNVERIFIED judgement values
   (refs/wreck_base_rate.md)". Drop the bold on 1.07.
2. **The Q46 frozen verdict flips with the wreck count, and RESULT doesn't say so.** At n = 4 the 90% CrI width is 0.52 (not
   denominator-limited). At n = 3 it is 0.598. At n = 2 against the same denominator it is 0.69, and all three historic-only secondaries
   in pod46.json are 0.66-0.68, so each would read "denominator-limited". Wrecks #3 and #4 have no published position or sensor
   (refs/search_facts.md:42, 52-53). #3 was found in Mar 2016, after DHJ101's SAS began work on 25 Feb 2016. #4 may have been found by ROV.
   That means they may not belong to the deep-tow q at all. The denominator area does not matter: with 121.5k km², q = 0.82
   (0.45-0.98).
   *Fix:* in RESULT.md:10-15, state: "Not denominator-limited only because both fishing wrecks are counted. Their sensor and position are
   unpublished. With n = 2 (historic only) every variant is denominator-limited (width 0.66-0.69)." Also note in FREEZE_AMENDMENTS A2
   (line 16-24) that Λ was already known when A2 was written: the A1 commit contains wreck_base_rate.md.
3. **The C5 and terrain conclusion is close to built into the setup.** RESULT.md:52 says "terrain barely moves the ranking". RESULT.md:72
   says the ranking is "not by terrain or sensor". Only 36 of 4,315 searched cells reach a 10° median slope on ~200 m cells, and the prior
   g is ≥ 0.88 below 10°, so terrain could hardly move the ranking. COMPARISON.md:15-17 already admits the result is partly a resolution
   effect.
   *Fix:* add to RESULT.md:52 and :72: "on 200 m cell-median slopes with the frozen slope prior; finer bathymetry would likely raise the
   terrain effect".
4. **The Q16 terrain reasoning is misstated.** RESULT.md:30-31 says "terrain-limited" is not settled because it rests on the prior. By
   FREEZE §5, terrain-limited is simply *not met* (0.88 > 0.5, and 0.82 averaged over the ≥10° cells). The verdict is "not settled"
   because C3 failed.
   *Fix:* "Terrain-limited test not met under the frozen prior (0.88 of flat at 10°); stays-detectable not met (C3 failed) → not settled
   (frozen else-branch)."
5. **Two rounding slips.** RESULT.md:64 gives arc +8 km same-area blanks as 0.050, but the file has 0.04949, so it should read 0.049.
   RESULT.md:66 gives h = 0.5 as 0.026, but the file has 0.02549, so it should read 0.025.
6. **The field-length range contradicts its own qualifier.** RESULT.md:25 says "every mapped field from a single impact (not in-flight
   breakup) … 80-1,200 m". The 80 m case is MI185, a partial in-flight breakup in an 8 m-deep river. The 1,200 m case is MS804, where
   breakup is unsettled and the figure is a recovery-priority rectangle. With both excluded, the range is 110-670 m (SA295, at 900 m, is
   also breakup-disputed).
   *Fix:* state 110-670 m, or keep 80-1,200 m and drop the qualifier. Also add that most of these fields lay at 20-1,200 m depth, against
   ~4,000 m for MH370.
7. **"Only Flash 604 gives piece counts by size" is too strong** (RESULT.md:18). SR111 gives a partial count: ≥16 wing pieces ≥ 1.2 m
   (crash_set_B.json). frag.py also drops SR111's 2-million total because counts_by_size exists (src/frag.py:45). This does not change C3,
   which needs ≥ 3 cases.
   *Fix:* "Only Flash 604 gives a usable size distribution; SR111 gives one partial count".
8. **The mixture cluster is misdescribed.** RESULT.md:35 says the DSTG/IG/mixture top cells are "37.4-38.2S, 88.6-89.0E". The mixture's
   top 100 (repass_ranked.csv) spans 88.475-89.225E and includes 6 SAS cells at 34.0-34.3S, 93.6-93.9E. 37.4-38.2S is the DSTG latitude
   range.
   *Fix:* give the ranges per prior from combine.json, and note the 6 northern cells.
9. **"Every number below comes from a file in results/" (RESULT.md:3) is not true.** These are not written to results/: the g ratios
   0.88 and 0.66 (RESULT.md:30), the 36 cells ≥10° and the 25% with no terrain (RESULT.md:29), and the field lengths and Flash 604 counts
   (which come from refs/).
   *Fix:* write a small results/terrain_summary.json, or cite refs/ for those numbers.
10. **"Mostly south of 39S" is wrong** (RESULT.md:29). Only 51% of the searched cells with no terrain are south of 39S; the rest fall at
    the strip edges.
    *Fix:* "about half south of 39S, the rest at bathymetry-strip edges".
11. **Some uses of the refs go beyond their status.** The IG prior is SECONDARY (A1.4, endpoint_priors.md:60), but RESULT.md:35 uses it
    for headline 3 without flagging that. "ATSB Fig 65 AUV tracks" (RESULT.md:43; A1) does not appear anywhere in refs/. The prior-work
    citations (Lilani, Stone et al.) are not in refs/ either. FREEZE §2 requires `refs/SOURCES.md`, which does not exist; sources are
    spread across the refs/*.md files.
    *Fix:* mark IG as SECONDARY in RESULT.md:35. Add the Fig 65 page and the prior-work citations to refs/search_facts.md. Note the
    SOURCES.md deviation.
12. **The prior component is not sampled per draw.** FREEZE §3 says to draw MC "over … prior component". combine.py instead uses the
    fixed equal-weight mixture in every draw. The verdict is unaffected (see the "verdicts survive" check above).
    *Fix:* state the deviation in RESULT, or add it to amendments as post-outcome.
13. **The A3 timing cannot be checked.** A3 (FREEZE_AMENDMENTS.md:26) is committed in the same commit as frag.json, so its "pre-outcome"
    claim cannot be checked from git. It makes no difference: JT610 has no fittable size data, and h falls back to U(0.5, 1) anyway.
    *Fix:* say this in A3.
14. **Reproducibility.** pod46.py:30 reads draws from an unreleased sibling lane, and `work/` is gitignored, so the committed repo cannot
    reproduce pod46. run_all.sh also needs pillow, rasterio, shapely, pyproj and network access to tiles.
    *Fix:* track work/lead46_lambda_draws.npz and point pod46.py at it, or archive it with the Zenodo release.
15. **Missing caveat on what q measures.** q is calibrated on ship wrecks (two intact hulls, one coal and debris field, one 75 m iron hull)
    and folds in human review of contacts. RESULT.md:10 should say it applies to "wreck-like targets as found", not to aircraft fields,
    which is what h covers.

## Bottom line
The claims match the code, the results and the sources. The decision rules were applied as frozen. Every headline number reproduces. The
main weaknesses are disclosure, not error: the base-rate denominator rests on UNVERIFIED judgement values, and the "not
denominator-limited" verdict depends on counting two fishing wrecks that have no published sensor or position. Fix N1-N2 before release.
