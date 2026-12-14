# Comparison with Antigravity's related lanes (read after RESULT.md was committed at 7f8deb9)

Read on 2026-12-14: `agy_swarm_1213/mh370_sas_swath_pod_map/RESULTS.md`, `mh370_armada_residual_map/STATUS.md`,
`mh370_sonar_fragmentation_pod/STATUS.md`. Nothing in RESULT.md was changed after reading them.

- **mh370_sonar_fragmentation_pod (LEADS #16 claim):** only a pre-registration (FREEZE, ASSUMPTIONS, 8 crash benchmarks), with no results as
  of 2026-12-13 20:55Z, so there is nothing to compare. Its benchmark list overlaps ours (AF447, Swissair 111, Flash 604, EgyptAir 804, Lion
  Air 610, Sriwijaya 182, plus QZ8501 and TWA 800). Our finding that the reports give piece-size counts for only one high-energy case (Flash
  604) is relevant to any estimator it runs.
- **mh370_sas_swath_pod_map:**
  - Coverage: it used the native per-layer 5 m COGs (5.5 GiB, including the Fugro AUV SSS layer that our tile-based coverage cannot
    separate). That gives a 4-layer union of 120,537 km², 819 km² of it AUV-only infill. Our mosaic imaged area inside ±60 km of the arc is
    107,051 km². Our SAS-hull finding agrees: its GoPhoenix hull overstates real SAS pixels 5.7x and DHJ 14.8x; we see 1,008 SAS-labelled
    cells with c < 0.5.
  - Terrain: it used GMRT bathymetry at higher resolution than our 200 m grid and finds 3.15% of the corridor above 10°; we find 36 of 4,315
    searched cells (0.8%) with a median slope >= 10°. Cell medians on coarser data hide steep ground, so our C5 result (terrain barely moves the
    ranking) is partly a resolution effect, and our terrain factor is optimistic.
  - POD: its terrain-degraded mean POD is 0.71 (Model B) and 0.78 (Model C) on the imaged area. Our wreck-based q is 0.82 (0.46-0.98) for
    deep-tow, with the denominator caveat. Same range, different methods; neither calibrates terrain on real aircraft targets.
- **mh370_armada_residual_map:**
  - The searched share agrees: 68% (Model B) and 65% (Model C) of residual probability sits in already-searched cells, against our 68% (51-75%
    across h). Both lanes reach it through a sub-unity effective POD: terrain there, uncalibrated fragmentation (h) here.
  - Its top searched pocket is the "Southern Broken Ridge / Diamantina Escarpment", 37.0-38.4S 87.7-89.4E, 100% covered, slope P90
    17-21°. Our DSTG/IG/mixture re-pass cluster is 37.4-38.2S 88.6-89.0E, inside it. **The same ground ranks first for two different
    reasons:** steep terrain there, prior mass (DSTG and IG modes) here. Because our C5 shows terrain hardly moves our ranking, the agreement
    is partly coincidence of the prior mode sitting on rough ground. It is not independent confirmation.
  - Its top pocket overall (35.4-36.0S 91.9-93.2E, 44.6 km east of the arc, Pleiades SE flank) uses a Pleiades-conditioned prior we did not
    use. Its unsearched west-flank corridors lie mostly outside our ±60 km domain or in our blank list.
- **What we would take from theirs:** per-layer native COGs for coverage (would turn our "AUV imaging possible" blanks into facts) and GMRT
  terrain. **What theirs could take from ours:** the wreck recount (4, not 2), the all-era wreck denominator, the empty C3, and the C2/C4 finding
  that the 5 m product does not show the two historic wrecks to a simple detector. Information only.
