# FREEZE: mh370_repass_1214 (LEADS #46 + #16)

Frozen 2026-12-14, before any new data are fetched or any new number is computed in this lane.
Author: Claude (lane session), for Ricardo Pinho. SOCIAL EMBARGO (MH370): no X or social, ever, without Ricardo's green light.

## 0. What is already known (disclosed so the freeze is honest)
Read before freezing: `../mh370_search_theory_1213/REPORT.md`, `lead46_detection/RESULT.md`, `gapcheck/GAPCHECK.md`, and the side-lane note on
S34_35. So I already know: 2 historic wrecks reported (IOS-001 37°40'18"S 89°23'05"E; IOS-002 37°53'28"S 88°59'14"E; WAM Report 322);
lead46's route-loss Lambda 0.53 (90% 0.26-1.08) and POD median 0.76 (0.32-0.98); the 38.4-38.9S "gap" is imaged in GA's 5 m mosaic;
a ~432 km² lane at 34.6S 92.98E is blank in that mosaic (OI 2018 coverage there unknown). Released end point (Zenodo 25199355): latitude
median -36.75, widened 95% [-40.97, -29.42].
NOT read, and not to be read until RESULT.md is frozen (commit hash recorded): Antigravity's `mh370_sas_swath_pod_map`,
`mh370_armada_residual_map`, `mh370_sonar_fragmentation_pod`, and the analysis outputs (src/, results/, *.md) of `agy_swarm_1213/mh370_sonar_audit`
(its `data/raw/` files are used as inputs).

## 1. Questions
- Q46: what detection probability q did the 2014-17 sonar search achieve for wreck-like targets, judged by the wrecks it found vs the
  number expected in its coverage? New over lead46: an independent loss-base-rate denominator (sources and era coverage chosen by a
  worker blind to lead46's numbers, including 20th-century steel losses), and an exact recount of reported finds and man-made contacts.
- Q16: does a high-speed-dive debris field stay detectable at deep-tow SSS / SAS / AUV resolution and swath geometry, and how much does
  steep or rough seabed lower that?
- Q-rank: which already-searched 0.05° cells along the 7th arc most deserve a re-pass, by expected yield per km²?

## 2. Data (all public; no sign-in, no terms accepted)
- Coverage: GA phase-2 5 m mosaic tiles (mh370-tiles.ausseabed.gov.au, the no-terms story-map layer); imaged fraction per cell from zoom-12
  tiles (alpha > 0). Sensor label per cell from the served outlines (`phase2_sss_deeptow`, `phase2_sas_dhj`, `phase2_sas_gophoenix`):
  deep-tow if deep-tow outline covers >= 50% of the cell; else SAS if inside a SAS hull; else "other/AUV" if imaged; else unimaged.
- Terrain: the cached 150 m bathymetry tiles (`agy_swarm_1213/mh370_sonar_audit/data/raw/bathy_S*.tif`): per cell, median slope (deg,
  from 150 m gradients), P90 slope, and roughness (std of depth residual after a 3x3 plane fit, m).
- Clutter: mosaic texture from zoom-14 tiles (C2 below) for a sample of cells and every cell in the final top-100.
- Wreck facts, man-made contacts, sonar specs, accident reports, end-point priors: extracted by workers from primary sources where
  reachable (ATSB 2017 Operational Search report, DSTG Davey et al. 2016, WAM 322, BEA/KNKT/ECAA/BCEA/NTSC/AAIB final reports), each
  number with a page or URL in `refs/SOURCES.md`. A number with no reachable source is marked UNVERIFIED and is not used for a headline.

## 3. Model (frozen form; parameters from the workers' extractions)
Grid 0.05°, 32-40S, 84-97E, cells within 60 km of the 7th arc (small circle about 0N 64.5E, radius fitted to the ATSB 7th-arc points the
worker extracts; lead46's 43.96° is the fallback).
Per cell i: POD_i = c_i * q_s(i) * g(terrain_i) * h_s(i), where
- c_i: imaged fraction (mosaic).
- q_s: wreck-calibrated sensor detection (Q46 posterior for deep-tow SSS; SAS and AUV = deep-tow posterior times a frozen ratio prior
  U(1.0, 1.15), since no wreck calibrates them).
- g: terrain factor, logistic in median slope: g = 1 / (1 + exp((slope - s50)/w)), priors s50 ~ U(10, 25) deg, w ~ U(2, 6) deg; if C2
  passes, g is replaced by the empirical planted-target recovery ratio vs terrain class (normalised to 1 on slope < 5 deg).
- h_s: probability that a high-speed-dive 777 field presents a detectable signature at sensor s's far-range resolution (Q16 model).
Q16 model: from each accident report take field extent, piece count and the largest-piece dimensions. A field is "resolvable" at
resolution d (m, far-range along-track for the sensor) if it contains >= 3 pieces with max dimension >= 3d, or one piece >= 10d.
Piece-size tails are fit as a power law N(>= s) = A s^-b per accident; A scaled to MH370 by aircraft mass (777-200ER at end of fuel,
~ 175 t, vs the accident aircraft's mass); b drawn from the fitted high-energy cases (vertical speed > 10,000 fpm or impact > 250 kt).
h_s = fraction of Monte Carlo draws (over b, A, d) that are resolvable.
Prior on the end point: mixture of five frozen components with equal weight, each also used alone for sensitivity:
P_DSTG (Davey et al. 2016 posterior along the arc as extracted), P_IG (Independent Group published point, along-arc sd 50 km),
P_Iann (Iannello published point, sd 50 km), P_ours (25199355 primary: along-arc latitude Gaussian, median -36.75, sigma = (40.97-29.42)/3.92),
P_flat (uniform along the arc 32-40S). Across-arc: Gaussian, sd 25 km about the arc (sensitivity 15 and 40 km).
Residual after search: r_i = p_i (1 - POD_i) / (1 - sum_j p_j POD_j), over the gridded domain (cells beyond the domain are not modelled;
stated as a limit).
Re-pass yield per km²: Y_i = r_i * POD_rp(i) / A_i, with POD_rp = modern AUV SAS re-pass: q_rp = 0.95 * g(terrain_i) * h_SAS.
Ranked list = searched cells (c_i >= 0.5) by Y_i. Unimaged cells (c_i < 0.5) inside the outlines are listed separately as "first pass,
not re-pass", and the OI 2018/2025-26 coverage unknown is flagged on each.
Uncertainty: 4,000 Monte Carlo draws over q, g, h, ratio, prior component; report each cell's median Y, 90% interval, and P(top-100).

## 4. Controls (run and reported before the MH370 ranking is read)
- C1 pipeline calibration: 2,000 synthetic worlds; true cell drawn from the prior, search outcome drawn from POD_i, keep only "not found"
  worlds; check that the predicted top-k residual mass equals the empirical rate of the truth falling in the top-k, k in {50, 200}.
  PASS if the empirical rate lies inside the 90% binomial interval of the prediction for both k.
- C2 planted targets in the mosaic: in zoom-14 tiles (~7.6 m px) from 300 random searched cells, plant synthetic fields (bright returns
  with down-range shadow, extent 100-800 m, density from the Q16 model degraded to the mosaic pixel), run one fixed anomaly detector
  (threshold set on unplanted tiles at 0.05 false alarms per km²). PASS if recovery >= 0.80 on slope < 5 deg. If PASS, recovery by
  terrain class sets g; if FAIL, the slope prior above is kept and the mosaic is not used for g.
- C3 leave-one-out on accident reports: refit b without each high-energy case and predict its count of pieces >= 1 m (or its largest
  piece if counts are missing). PASS if >= 70% of held-out cases are within a factor 3. If FAIL, Q16 is reported as "not calibrated" and
  h is a wide prior U(0.5, 1.0).
- C4 real-wreck positive check (descriptive): does the C2 detector flag the IOS-001 / IOS-002 positions in the zoom-14 mosaic?
- C5 terrain shuffle (descriptive): permute terrain among cells; report top-50 Jaccard with the real ranking (expected low if terrain matters).

## 5. Decision rules (frozen)
- Q46: as lead46: "official POD (0.9) contradicted" if P(n_found <= observed | q = 0.9) < 0.05; "denominator-limited" if the 90% CrI
  width > 0.6. If the new and old denominators' 90% intervals do not overlap, report both and do not combine.
- Q16: "stays detectable at deep-tow resolution" if median h_deeptow >= 0.8 on slope < 5 deg and C3 PASS; "terrain-limited" if the
  modelled POD on slope >= 10 deg is below 0.5 of the flat value; else "not settled".
- Q-rank: a cell is a "robust re-pass candidate" if P(top-100) >= 0.8 across all draws and is in the top 100 under at least 4 of the 5
  prior components alone. If fewer than 10 robust cells, the verdict is "re-pass ranking is prior-dependent" and the list is given with that
  label. The headline also reports the total residual mass captured by re-passing the top 100 cells vs the same area of best unimaged cells.
- No location for the aircraft is claimed. Not a search recommendation to any authority; nobody is contacted.

## 6. Process
Workers (Claude subagents) extract facts into `refs/`; one builds the grids. Release only after a blind clean-room Claude referee PASS,
egress-gate PASS, GitHub (rpinho) + Zenodo (CC-BY-4.0, creator "Pinho, Ricardo"), LAUNCH_FACTS.md with the embargo line. Any change after
this commit goes in FREEZE_AMENDMENTS.md, labelled pre- or post-outcome.
