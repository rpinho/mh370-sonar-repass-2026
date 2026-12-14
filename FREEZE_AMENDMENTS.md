# FREEZE amendments (mh370_repass_1214)

## A1 (pre-outcome, 2026-12-14, before any ranking, C1-C5 or POD number was computed)
Prompted by the orchestrator's re-review note (GA 5 m tiles appear to lack part of Fugro Equator's 2016-17 AUV data; ATSB 2017 Fig 65 draws
Equator AUV tracks over tile-blank ground, e.g. the SW end of the S34_35 lane) and by the workers' extractions.
1. Cells blank in the mosaic (c < 0.5) are labelled "blank in GA 5 m mosaic; AUV imaging possible (ATSB Fig 65), OI 2018/2025-26 unknown",
   never "never imaged". They stay out of the re-pass list (as frozen) and are listed separately.
2. Arc sensitivity: besides the frozen arc (small circle about 0N 64.5E, radius fitted to ATSB 7th-arc points, else 43.96 deg), re-run the
   ranking with the arc shifted -8 and +8 km across-arc (GA-published vs Ashton-calibrated arcs differ by 4.4-8 km). Report top-100 Jaccard.
3. C2 planting contrast, fixed in src/c2_planted.py before C2 was run: each piece raises its pixel toward the tile's P99.9 intensity by
   its plan-area fill factor (0.3 s^2 / px^2), with a half-strength shadow pixel; detector constants as in that file's docstring.
4. Priors: P_IG = the only point issued under the Independent Group's name (10 Sep 2014, 37.71S 88.75E, SECONDARY), sd 50 km as frozen.
   P_Iann = 34.2342S 93.7875E (Iannello et al. Feb 2020), sd 50 km as frozen (the paper's own 35.6 km is a sensitivity only).
   P_DSTG = Davey et al. 2016 Fig 10.3, digitised from the PDF's vector paths (refs/dstg_fig10_3_digitised.json).

## A2 (pre-outcome, 2026-12-14, before any POD number was computed)
The recount (refs/search_facts.md, VERIFIED: ATSB Operational Search report exec summary and p.90; WAM 322 p.7) is **4 wrecks**: IOS-001,
IOS-002 (historic) plus a recent steel fishing vessel (Mar 2016) and a small wooden fishing vessel (Oct 2016), positions unpublished.
lead46's denominator counts historic losses only; the new one (refs/wreck_base_rate.*) counts all eras incl. fishing.
- Primary Q46: n = 4 against the new all-era denominator (lognormal fit replaced by its own Monte Carlo draws, work/base_rate_draws.npz).
- Secondary: n = 2 historic against (a) the new denominator's pre-1946 part, (b) lead46's Lambda, (c) both pooled (90% intervals overlap).
- Also reported: n = 2 modern against the new denominator's modern part (expected to be badly under-predicted; the base-rate worker marked
  the fishing inputs UNVERIFIED).
The frozen decision rules apply to the primary.

## A3 (pre-outcome for h, 2026-12-14; set before frag.py was first run with sensor values)
ATSB publishes no deep-tow pixel resolution (refs/search_facts.md). Its acceptance spec, "2 m^3 object reliably to 1000 m range", is used:
the spec object's linear size 2^(1/3) = 1.26 m is taken as 3d, so d = 0.42 m for deep-tow and for the AUVs (same 75 kHz EdgeTech sonar);
SAS d = 0.1 m (ProSAS, OPS p.59). High-energy classification uses numeric vs_fpm / impact_speed_kt only; reports giving bounds as text
(e.g. JT610 "> 10,000 fpm") are not counted, which can only shrink the C3 set.

Note added after referee R1 (2026-12-14): when A2 was written, the base-rate worker had already reported Lambda (refs/wreck_base_rate.md,
committed in 10f44f0) and the recount of 4. No POD number had been computed. A3 was committed in the same commit as results/frag.json, so
its pre-outcome timing cannot be verified from git; JT610 has no fittable size data, so A3 cannot change h.
