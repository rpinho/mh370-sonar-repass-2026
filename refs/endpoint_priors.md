# End-point priors along the 7th arc (worker extraction, 2026-12-14)

Machine-readable: `refs/endpoint_priors.json`. DSTG curve: `refs/dstg_fig10_3_digitised.json`, made by
`src/digitise_dstg_fig103.py`. Lat: negative = South. I did not read anything under agy_swarm_1213/.
`refs/raw/priors/` is empty. The ATSB/CSIRO sites returned 403 or timed out, so I used the ATSB copies
already cached in `refs/raw/search_facts/` and the CSIRO 2016 drift report cached in the debris lane.

## P_DSTG: Davey et al. 2016 (VERIFIED)
- Source: *Bayesian Methods in the Search for MH370*, Ch. 10, Fig. 10.3 lower panel ("BFO measurements"), book p. 90.
  The text has **no tables**. The figure is a MATLAB vector plot, so I read the curve straight from the PDF path
  vertices with exact axis calibration (not pixel digitising). The curve has area 1.017 per degree, so it is a
  density per degree of latitude. It is renormalised to 1 in the JSON.
- What it is: the pdf of aircraft latitude at 00:19 on the arc, before the descent kernel and before any search
  results. ATSB Fig. 55 (Nov 2015) shows the same 1-D pdf. Caveat from the book: latitude is a nonlinear
  parameter of position on the arc, so the pdf is "distorted slightly".
- Mode is **37.74 S** (about 88.95 E on the arc). A second, lower hump sits near 36.25 S. Median is **37.41 S**.
- Percentiles: 2.5% 39.40 S, 5% 39.04 S, 10% 38.77 S, 25% 38.18 S, 50% 37.41 S, 75% 36.30 S, 90% 35.41 S,
  95% 34.94 S, 97.5% 34.53 S.
- Mass per 1° band:

| Band | Mass |
|---|---|
| 40–39 S | 0.051 |
| 39–38 S | 0.250 |
| 38–37 S | 0.309 |
| 37–36 S | 0.196 |
| 36–35 S | 0.143 |
| 35–34 S | 0.042 |
| 34–33 S | 0.003 |
| Outside 33–40 S | under 0.005 |

- The book gives no numbers for the 90/95/99% regions. Fig. 10.10 is only an image.
- Descent kernel in the book: uniform disc of 15 NM, then a Gaussian with sd 30 NM (Sec. 10.5). The FPR in 2016
  cut the width to about ±25 NM, with 99% of DSTG results inside 25 NM (FPR p. 23).
- The ATSB 90% priority band from this pdf: **36.0–39.3 S** (FPR p. 7; Dec 2015 update p. 4, 11, 23). The green
  90% outline exists only as a figure.

## ATSB First Principles Review, 20 Dec 2016 (VERIFIED)
- The text gives two slightly different bounds:
  - p. 3: "close to the 7th arc (within ~25 NM) and bounded by latitudes of approximately 33°S to 36°S".
  - p. 23, Conclusion 3: residual high-probability area "between latitudes 32.5°S and 36°S".
- Area is about **25,000 km²**. Searching it "would exhaust all prospective areas".
- Basis: the DSTG pdf reweighted toward the CMH/LNAV autopilot modes (flight-crew advice, p. 15-16), with the
  area searched to >95% confidence masked out, then combined with CSIRO drift.
- The shape is not numeric. The residual heatmaps (FPR Fig. 13-14; opsearch Fig. 57-58, PDF p. 89-90) are
  images only. Code it as uniform 32.5–36 S.
- I found no separate numeric DSTG posterior from 2017. The Oct 2017 operational search report shows only
  the Fig. 57/58 images.

## CSIRO drift (Griffin et al.) (VERIFIED)
- **Dec 2016** (EP167888, p. 25): prospective band 36–32 S, most likely "near 35°S". "Near" means ±0.5°
  (FPR footnote 4, p. 18). The report also rules out 32–25 S (surface search), south of 39 S, and north of 25 S.
- **Apr 2017, Part II** (real flaperon tests): reconfirms the area near 35 S.
- **Aug 2017, Part III** (Pleiades objects, conditional on them being MH370 debris): most likely **35.6 S,
  92.8 E**. Lower-likelihood locations lie "within about 50 km and parallel to the east of the 7th arc".
- Source for Parts II and III: opsearch PDF p. 122-123 (printed p. 113-114). The 35.6 S point lies about 36 km
  off the fallback arc.
- Alternative points of 34.7 S 92.6 E and 35.3 S 91.8 E appeared only in a search-engine summary. UNVERIFIED.

## P_IG: Independent Group (SECONDARY)
- The only end point issued under the IG name is the statement of 10 Sep 2014: "Our 'most probable' end point is
  located at **37.71°S 88.75°E**". It gives no uncertainty.
- Sources: verbatim quote in Malaysiakini, 30 Sep 2014; Jeff Wise, 11 Sep 2014, dates the report. I did not
  retrieve the original IG PDF.
- After 2015, members published under their own names:
  - Iannello (Jun 2016): near 31.5 S.
  - Godfrey (Jul 2016): 31.5–34.9 S, recommended ±10 NM.
  - Iannello/Ulich/Godfrey/Banks (UGIB 2020): see below.
- I found no 2017 or 2018 statement carrying the IG name.
- Decision for lead: if P_IG should mean the members' latest consensus, use **P_UGIB_2020**. That makes P_IG
  equal P_Iann, so the mixture loses a distinct component. The JSON default stays the 2014 IG point with the
  frozen sd of 50 km.

## P_Iann: Victor Iannello (VERIFIED)
- **1 Feb 2020** (UGIB, radiantphysics): LEP **34.2342 S, 93.7875 E** at 00:19:29. This is the 7th arc crossed
  with a due-south path along E93.7875.
  - Published spread: "1-σ uncertainty along the 7th arc is 19.2 NM [35.6 km], and 16.3 NM normal". The 98%
    area is ±2.3σ.
  - Search areas: A1 is 91 × 74 NM (6,719 NM²); A2 is a ±33 NM due-south glide band (22,000 km²); A3 is a
    140 NM circle (about 166,000 km²).
- **11 Feb 2023**: restates the LEP and flags about 30.5 km² of unscanned seabed around **34.53 S, 93.84 E**.
  This is a target patch, not a new LEP.
- **25 Jun 2016**: a path crossing the arc "near 31.5S".
- I found no 2017-2019 point near 34.2–34.3 S before the 2020 paper.
- The frozen P_Iann uses sd 50 km. The published sd is 35.6 km. Both are in the JSON.

## Context only
- **Godfrey WSPR, 2021-22: 33.177 S, 95.300 E** (AirlineRatings). SECONDARY. The ATSB/GA 2022 data review
  re-checked sonar within 40 NM of this point and found nothing likely missed. I did not fetch that review.
- **Ocean Infinity 2025-26** (SECONDARY for size and dates; location UNVERIFIED):
  - Contract signed 25 Mar 2025: a "new 15,000 sq km area".
  - Coordinates are not officially published.
  - AAIB, Mar 2026: about 7,571 km² surveyed over 28 days (25-28 Mar 2025 and 31 Dec 2025 to 23 Jan 2026),
    nothing found.
  - Resumed 6 Dec 2026 with Armada 86-05, for 55-60 days.
  - The only location evidence is fan AIS tracking (mh370-caption.net) and an unsourced "35.7S 93E" centre.

## Arc geometry note
- Longitudes on the arc come from `src/arc.py` (fallback R = 43.96°). With that radius the published points sit
  off the arc by these amounts:

| Point | Offset from fallback arc |
|---|---|
| IG 2014 | −14 km |
| UGIB | −11 km |
| WSPR | +8 km |
| CSIRO 2017 | +36 km |

- Along-arc distance is about 162 km per degree of latitude at 35 S and 190 km at 38 S.
