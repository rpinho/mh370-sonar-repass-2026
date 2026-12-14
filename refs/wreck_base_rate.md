# Independent shipwreck base rate for the MH370 phase-2 sonar footprint

Worker: independent estimator (Claude subagent), 2026-12-14. Blind to `../mh370_search_theory_1213/` and to all
`agy_swarm_1213` analysis outputs: none were opened. FREEZE.md §0 discloses one earlier number (lead46 Lambda); it was not
used to set any input here. The 2 reported historic wrecks are used only in the consistency check at the end.

Script: `src/wreck_base_rate.py` (numpy only, seed 20261214, 200,000 draws; run with `.venv/bin/python -I src/wreck_base_rate.py`).
Output: `refs/wreck_base_rate.json`. `refs/raw/base_rate/` exists and is empty: no files were downloaded. All sources were
read as web pages, URLs below.

## Headline

Expected number of wrecks (all eras, 1600-2014) on the seabed inside the imaged footprint (~104,000 km²):

| | p5 | p50 | p95 | mean |
|---|---|---|---|---|
| Expected count λ, imaged ~104,000 km² | **0.52** | **1.07** | **2.30** | 1.20 |
| Expected count λ, full ~120,000 km² search area | 0.60 | 1.23 | 2.65 | 1.38 |
| Iron/steel fraction (strong sonar targets) | 0.33 | 0.50 | 0.68 | 0.50 |
| Expected iron/steel wrecks, imaged | 0.25 | 0.53 | 1.14 | 0.59 |
| Expected wooden wrecks, imaged | 0.21 | 0.53 | 1.29 | 0.61 |

Number actually present (Poisson mixed over λ), imaged footprint: P(0) = 0.34, P(≥1) = 0.66, P(≥2) = 0.33, P(≥3) = 0.14;
5/50/95 = 0 / 1 / 4.

## Method

Route-flux model. For each route family and era k:

E_k = N_voyages,k × f_cross,k × p_leg,k × (L_in / L_leg,k),  L_in = W / sin θ

- N_voyages: voyages in the era on that route family.
- f_cross: share of that family's tracks that cross the searched arc segment (39.3S 86.6E to 32.8S 96.3E).
- p_leg: probability a voyage is lost in open water (foundered, burned, or posted missing) on the open-ocean leg that
  contains the crossing. Coastal wrecks are excluded by construction.
- L_leg: length of that leg; losses are assumed uniform in distance along it (a limitation: the westerlies stretch is
  probably more lethal than the tropical stretch, which would raise the count a little).
- W: imaged strip width, U(95, 115) km (104,000 km² / ~1,000 km); θ: crossing angle between track and arc. The arc runs
  about N50E; eastbound tracks cross at ~40°, tracks turning NNE for Sunda Strait cross at ~20-25°.

Presence-based components (fishing, whaling): E = mean vessels present inside the strip × loss rate per vessel-year ×
fraction sinking where lost × years. WWII: an area density from sinkings with published positions in a surrounding box.
Two shared multipliers act on every component except WWII, so the eras are correlated rather than averaging out:
route-model completeness U(1.0, 1.5) (traffic in no listed family) and a shared loss-rate bias LU(0.5, 2) (all p_leg values
rest on the same thin sources). U = uniform, LU = log-uniform.

Route geometry check (great circles computed in a scratch run, same numpy code style):
- Durban → Fremantle GC: 38.6S at 87.4E, 38.2S at 90.8E. It **crosses the SW end** of the segment (near 38.7S 87.5E).
- Cape → Fremantle GC: 42.3S at 88E, 40.5S at 95E. It passes **south** of the segment; a 40S composite also just misses.
- Cape → Albany, Cape → Cape Leeuwin, Cape → Melbourne GCs pass at 42-58S: **miss**.
- Mauritius → Fremantle GC: 31.2S at 96.3E. It passes ~1.6° **north** of the NE end: **miss**.
- Cape → Sunda Strait GC (steam): 14-19S at 84-95E: **miss**. Only sail routes that ran their easting in the westerlies
  (Brouwer-type route, via Amsterdam/St Paul at 37.8-38.7S) and then turned NNE cross the segment, and they do so at a
  shallow angle (long track inside the strip).

So the footprint sits on the old sail route to Java and China and on the Durban/Cape-to-WA steam line, and largely off the
modern Cape-to-Australia and Mauritius-to-Australia lanes. This is why 19th-century sail dominates.

## Inputs

V = verified in the cited source. UNVERIFIED = judgment value, no source found that states it.

| # | Component | Input | Value / prior | Status, source |
|---|---|---|---|---|
| 1 | VOC outward, Cape → Batavia, 1616-1795 | outward voyages | 4,722 (1595-1795) | V: Huygens DAS intro, https://resources.huygens.knaw.nl/das/EnglishIntro ("4722 outward and 3359 homeward") |
| | | share post-1616 via Brouwer route | U(0.75, 0.90) | UNVERIFIED. Route compulsory from 1617: V, https://en.wikipedia.org/wiki/Brouwer_Route |
| | | f_cross | U(0.25, 0.65) | UNVERIFIED. Context V: westerlies met ~36S, 1617 instructions "35, 36, 40 to 44" S, route via Amsterdam/St Paul (Wikipedia Brouwer Route; https://mass.cultureelerfgoed.nl/routes/brouwer-route) |
| | | p_leg | LU(0.0005, 0.003) | UNVERIFIED. Anchor: VOC ships lost without trace between Cape and Batavia include Ridderschap van Holland (1694), Fortuyn (1724), Aagtekerke (1726) (V: https://visit.museum.wa.gov.au/ridderschap-van-holland-1694 ; https://en.wikipedia.com/wiki/Fortuyn_(ship) , wreckage reported near Cocos). ~3/3,900 ≈ 0.0008 |
| | | L_leg, θ | U(8,000, 11,000) km; U(20°, 45°) | UNVERIFIED (geometry) |
| 2 | Other East Indiamen / sail to Java-China by the eastern passage, 1700-1849 | voyages/yr × 150 yr | U(10, 60)/yr | UNVERIFIED |
| | | f_cross, p_leg | U(0.20, 0.60); LU(0.0005, 0.004) | UNVERIFIED |
| 3 | Sail via Cape to Sunda Strait / Far East (coal, general), 1850-1879 | voyages/yr × 30 yr | U(150, 600)/yr | UNVERIFIED (no annual count of ships passing Anjer found) |
| | | f_cross | U(0.20, 0.60) | UNVERIFIED |
| | | p_leg | LU(0.0006, 0.004) | UNVERIFIED. Anchors: 79 British vessels reported missing in one year (V: HC Deb 10 Mar 1892, https://api.parliament.uk/historic-hansard/commons/1892/mar/10/missing-vessels); UK-registered trading vessels, 12-23 missing and 25-38 foundered per year 1902-1911 (V: HC Deb 4 Nov 1912 written answer, https://api.parliament.uk/historic-hansard/written-answers/1912/nov/04/vessels-lost); coal-laden ships lost far more than any other cargo in the late 19th c. (V, qualitative: https://heritage.lrfoundation.org.uk/stories/coal-at-sea-the-hazards-of-overheating-fire-and-explosion ). Per-leg value from ~0.3-1%/ship-yr open-water loss × ~1/8 yr leg, widened |
| | | iron/steel share | U(0.05, 0.30) | UNVERIFIED |
| 4 | Same, 1880-1914 | voyages/yr × 35 yr | U(100, 500)/yr | UNVERIFIED |
| | | f_cross, p_leg | as #3 | UNVERIFIED |
| | | iron/steel share | U(0.50, 0.90) | UNVERIFIED |
| 5 | Sail to WA/SA clipping the SW end, 1830-1914 | voyages/yr × 85 yr | U(20, 150)/yr | UNVERIFIED |
| | | f_cross, θ, L_leg | U(0.05, 0.30); U(30°, 60°); U(9,000, 12,000) km | UNVERIFIED |
| | | iron/steel share | U(0.20, 0.60) | UNVERIFIED |
| 6 | Steam, Durban/Cape/Mauritius ↔ Australia etc., 1870-1938 | voyages/yr × 69 yr | U(200, 1,000)/yr | UNVERIFIED |
| | | f_cross | U(0.05, 0.35) | UNVERIFIED, bounded by the GC geometry above |
| | | p_leg | LU(0.0001, 0.0008) | UNVERIFIED |
| 7 | WWII, 1939-1945 | sinkings with published position in box 24-40S, 70-105E (≈ 5.9 M km²) | 9; none inside the strip | V, list below |
| | | posterior on box rate | Gamma(9.5, 1) | method |
| | | spatial weight (strip at low-traffic S edge of box) | U(0.3, 1.2) | UNVERIFIED |
| | | losses without published position | ×U(1.0, 1.6) | UNVERIFIED |
| 8 | Modern merchant, 1946-2014 | transits/yr × 69 yr | U(500, 3,000)/yr | UNVERIFIED |
| | | f_cross | U(0.05, 0.30) | UNVERIFIED (main Cape-Australia GC lanes miss) |
| | | total-loss rate per ship-yr | LU(0.001, 0.005) | Partly V: vessels >100 GT, 132 losses in 2009, 46 in 2018, avg 111/yr 2016-20, fleet ~130,000 (https://www.allianz.com/en/mediacenter/news/studies/220510_Allianz-AGCS-PressRelease-Safety-Shipping-Review-2022.html ; https://commercial.allianz.com/news-and-insights/reports/safetyshipping.html ) → ~0.1%/yr recently; higher bound for 1950s-80s UNVERIFIED |
| | | share sinking in deep open water; leg days | U(0.10, 0.30); U(12, 20) d | UNVERIFIED |
| 9 | Distant-water fishing (tuna longline), 1955-2014 | mean vessels inside strip | U(0.05, 1.0) | UNVERIFIED |
| | | loss rate/vessel-yr; share sinking on site | LU(0.002, 0.01); U(0.5, 1.0) | UNVERIFIED |
| | | steel share | U(0.8, 1.0) | UNVERIFIED |
| 10 | Whalers on offshore grounds, 1790-1880 | mean vessels inside strip | U(0.02, 0.4) | UNVERIFIED |
| | | loss rate/vessel-yr | LU(0.002, 0.01) | UNVERIFIED |
| all | Shared multipliers (not WWII) | completeness; loss-rate bias | U(1.0, 1.5); LU(0.5, 2) | UNVERIFIED |
| all | Footprint | width W; areas | U(95, 115) km; 104,000 / 120,000 km² | from the task brief |

WWII sinkings used for the box density (all positions V):
- Pinguin, 1940: Nowshera 30S 90E; Maimoa 31°50'S 100°21'E; Port Brisbane 29°22'S 96°36'E; Port Wellington 32°10'S 75E.
  https://en.wikipedia.org/wiki/German_auxiliary_cruiser_Pinguin
- Thor, 1942: Olivia 26S 77E; Indus ~26°44'S 82°50'E (the page prints "E" for the latitude, an evident typo). Nankin
  (26°43'S 89°56'E) and Madrono were captured, not sunk, so they are excluded. https://en.wikipedia.org/wiki/German_auxiliary_cruiser_Thor
- Michel, 1943: Høegh Silverdawn 25°40'S 92°00'E (https://minnehallen.no/skip/ms-hoegh-silverdawn/?lang=en); Ferncastle ~25S 97E
  (https://minnehallen.no/skip/mt-ferncastle/?lang=en).
- U-862, 1945: Peter Silvester 34°19'S 99°37'E (https://www.uboat.net/allies/merchants/3436.html). This is the closest known
  WWII loss to the footprint, ~300 km east of its NE end.

## Results by era (imaged footprint, expected count)

| Era | p5 | p50 | p95 | mean | share of mean |
|---|---|---|---|---|---|
| 1616-1849 sail: VOC, other Indiamen, whalers (wood) | 0.09 | 0.25 | 0.69 | 0.30 | 25% |
| 1830/1850-1914 sail (Far East and WA/SA) | 0.13 | 0.41 | 1.22 | 0.51 | 42% |
| 1870-1938 steam | 0.006 | 0.035 | 0.18 | 0.06 | 5% |
| 1939-1945 WWII | 0.06 | 0.15 | 0.33 | 0.17 | 14% |
| 1946-2014 merchant + fishing | 0.02 | 0.12 | 0.47 | 0.17 | 14% |

By component (p50; share of mean): VOC 0.055 (6%); other Indiamen 0.068 (9%); sail East 1850-79 0.165 (20%); sail East
1880-1914 0.152 (19%); sail to WA/SA 0.029 (4%); steam 0.035 (5%); WWII 0.149 (14%); modern merchant 0.006 (1%); fishing
0.114 (13%); whaling 0.093 (11%).

By hull: wood 0.53 (0.21-1.29), iron/steel 0.53 (0.25-1.14); iron/steel fraction median 0.50 (90%: 0.33-0.68). Wood comes
from VOC, Indiamen, whalers and most 1850-79 sail; iron/steel from 1880-1914 sail, steam, WWII, modern merchant and fishing.

Sensitivity (rank correlation of each component with the total): sail East 1850-1879 and 1880-1914 (0.61-0.63), fishing
(0.53), whaling and VOC (~0.5). The shared loss-rate bias LU(0.5, 2) is the largest single source of spread. The p95/p5
ratio (~4.4) is set by that shared factor. Without it the interval would be 0.67-1.82; that is narrower, but only because
independent era errors average out, and I do not believe they are independent.

## Consistency check (not an input)

The search reported 2 historic wrecks near 37.7-37.9S 89.0-89.4E: a wooden coal ship and an iron sailing ship, both
1860s-1890s in style.
- Both fall in the component this model ranks largest (1850-1914 sail on the Cape → Sunda/Far East route). Their position
  near 89E, 37.8S is where an easting run at ~38S (via Amsterdam/St Paul) meets the arc. Their mix, one wood and one iron,
  matches the 1850-79 → 1880-1914 hull transition. This supports the structure of the model.
- Count: with every wreck detected, P(≥2 present) = 0.33 overall, but only 0.10 from 1850-1914 sail alone. Two finds of
  that type at detection q < 1 sit in the upper part of this distribution. That suggests p_leg or the traffic volume for
  coal-era sail to the East is at the high end of my ranges, or that 1850-1914 sail traffic crossed the strip more often
  than f_cross ≤ 0.6 allows. It is not a contradiction at the 5% level: the 1850-1914 p95 is 1.2 and the total p95 is 2.3.
- Implication for Q46: with this denominator alone, 2 finds do **not** argue for low q. The expected total is ~1.1 and the
  2 finds already exceed the median. The denominator is wide; per FREEZE §5 this would read as "denominator-limited".

## Limitations and the cheapest upgrade

- Most traffic volumes and loss rates are UNVERIFIED judgment values. The verified anchors are thin: VOC voyage totals and
  missing ships, British missing counts per year, Allianz modern loss counts, and WWII positions.
- Uniform-in-distance losses ignore the extra danger of the westerlies; coal-cargo fires cluster in the long hot run; and
  "missing" ships may have been lost on coasts (the WA coast VOC wrecks show this). The first two raise the count, the
  third lowers it.
- Best single upgrade: CLIWOC logbook positions 1750-1854 (figshare "CLIWOC Slim and Routes",
  https://figshare.com/articles/CLIWOC_Slim_and_Routes/11941224 ) would give an empirical f_cross for the sail eras. It was
  not downloaded: it is a bulk data download outside this run's no-confirmation scope. 19th-century Anjer passing-ship
  counts (Lloyd's List) would pin N_voyages for components #3-#4.
