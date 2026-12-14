# Crash set A: debris fields from official reports (Q16 inputs)

Extracted 2026-12-14 by a fact-extraction worker. Machine-readable copy: `refs/crash_set_A.json`.
Downloads: `refs/raw/crash_A/` (PDFs + text dumps). Derived parses: `work/crash_A/`.
Status: VERIFIED = read in the primary source (page given). DERIVED = our arithmetic on verified inputs.
SECONDARY / UNVERIFIED = not read in a primary source; not for headlines.
Page numbers are PDF page numbers unless "printed" is stated.

## Key numbers

| id | type | mass at impact (t) | impact speed / VS | in-flight breakup | depth (m) | field L x W (m) | fields | pieces mapped | largest piece (m) | found by |
|---|---|---|---|---|---|---|---|---|---|---|
| AF447 | A330-203 | 205.5 V | GS 107 kt, VS -10,912 fpm V; ~152 kt total D | no V | 3,900 V | 600 x 200 V (+7 m panel 2 km SW) | 1 (+2 outliers) | n/s (floating DB ~1,000 is surface debris) | fuselage panel ~7 V | AUV SSS REMUS 6000, 120 kHz, 700 m range V |
| FSH604 | B737-300 | 51.65 takeoff V (~51.5 at impact) | 416 kt CAS, pitch -25.4°, bank 19.3° R V; VS n/s | no | ~1,000 V | 440 x 275 V | 1 | ~347 surveyed D | 4.95 (HS centre-section rear beam) V; skins 4 x 3 V | ULB + GIB buoys, ROV visual grid V |
| MS804 | A320-232 | 55.5 (end of FDR) V | n/s (radar only) | unknown (disputed) | ~3,000 V | 1,200 x 525 priority rectangle V | 1 | >= 224 (IDs) D | n/s | hydrophone + towed SSS 30 kHz then 100 kHz V |
| IY626 | A310-324 | 119.2 V | stalled at low height; numbers n/s | no | ~1,200 V | 670 x 420 V | 1 | n/s | n/s (fin, gears raised) | ULB hydrophone + USBL + ROV visual V |
| SA295 | B747-244B Combi | 242.9 V(t) | n/s (no DFDR) | uncertain | 4,400 V(t) | NE area 900 x 450 V(t); 2 areas | 2 (+light debris 2.4 km NW) | n/s; 25 recovered | n/s | towed SSS (Jan 1988) after failed pinger search V(t) |
| AI182 | B747-237B | n/s | n/s | yes (bomb) | ~2,040 (6,700 ft) V(img) | scatter ~12 km (6.5 NM) W-E V(img) | 3 areas | >= 362 (target nos.) D | ~11.7 (fuselage BS 1000-1460) D | towed SSS (Gardline Locator, LE Aoife), SCARAB II CTFM sonar + video V(img) |

V = VERIFIED; V(t) = verified via a faithful transcription of the primary; V(img) = read from page images of a scanned primary; D = DERIVED; n/s = not stated in what was read.

## Piece-size counts (for the Q16 power-law fit and C3)

Only Flash 604 gives a size distribution, and only as a lower bound:
- Underwater Surveyed Wreckage Database (Exhibit E Att. 5, PDF pp749-759): ~347 entries; 39 state a size.
  Pieces >= 1 m: 36; >= 2 m: 22; >= 3 m: 10; >= 4 m: 5 (largest stated sizes 4 x 3 m and 4 x 2 m skin sections, a 3 m spar).
  Engine cores, landing gears and a "large fuselage section, including belly skin" have no stated size, so the upper tail is under-counted.
  Script: `work/crash_A/surveyed_dims.py`.
- Recovered database (PDF pp744-748, 72 rows, 56 with L/W/H in inches): >= 1 m: 4; >= 2 m: 2; >= 3 m: 1 (HS centre-section rear beam 195 x 93 x 48 in = 4.95 x 2.36 x 1.22 m). Selected components, so biased toward small parts.
- Floating database (PDF pp741-743, 55 rows, 35 with dims): >= 1 m: 6; max 2.13 m (outboard aft flap). Surface debris.

AF447: no seabed count or size distribution. The reports state only the following. The wreckage was "highly fragmented with some large pieces" (final report PDF p79). Few large parts were found, over more than 10,000 m² (Sea Search Ops PDF p54). The largest dimensioned piece is the ~7 m window panel.
SA295, IY626, MS804: largest items are named (stabilizers, ~70% of aft fuselage, fin, gears, engines) with no dimensions.
AI182: fuselage section sizes come from body stations (DERIVED). The full target list is in Kirpal Appendix 1, which was not read.

**C3 implication:** of the high-energy cases (VS > 10,000 fpm or > 250 kt), only AF447 (by VS) and FSH604 (416 kt) qualify on stated numbers. Only FSH604 has a count of pieces >= 1 m. A leave-one-out over these leaves AF447 with no count. It could only be scored on its largest piece (~7 m outlier; main-field largest not dimensioned). MS804, SA295 and AI182 lack impact numbers, so they can't be classed high-energy from primary text.

## Detection notes (sensor, altitude, swath, terrain)

- AF447. Found 2 Apr 2011 on the 18th phase-4 REMUS 6000 mission. The sonar was an EdgeTech 120/410 kHz dual-frequency side-scan, with low frequency run at up to 700 m range, "In areas of rough terrain the range was often reduced to 400 to 500 meters in order to improve resolution" (Sea Search Ops PDF p38). The site was then mapped at 410 kHz (100 m and 50 m range) and photographed from ~10 m altitude (~85,000 photos). Phase 2 used IFREMER TAS, 180 kHz, about 25 cm pixel, ~1,500 m swath (PDF p30); 1,230 km² searched there without success. Phase-4 coverage was about 1,250 km². Wreckage was about 6.5 NM on radial 019 from the last position, inside the 40 NM circle. Terrain: abyssal plain ~15 km wide with clay sediment, surrounded by rugged terrain (700-4,300 m depths). Steep higher terrain was ~27% of the surveyed zone (PDF p32). ORION deep-tow (57 kHz: 3,000 m swath; 240 kHz: 900 m swath) was put on sedimentary plains; the AUVs went on rough seabed (PDF p40). The TPL passed "not far from the debris field" twice in 2009 without detecting the beacons (final report PDF p85).
- FSH604. No side-scan. The ULB was fixed to about ±10 m by GIB buoys, then the ROV searched 20 x 20 m squares visually. The FDR was found ~12 m from the computed position (PDF p739). Two engine cores lay ~24 m apart with the main gears between them (PDF p730).
- MS804. A 30 kHz side-scan ("low accuracy") found candidate areas, and 100 kHz validated them (PDF p181). No altitude, swath or resolution is stated.
- IY626. Slope reaches 30% (~17°) at ~1,200 m, ~6 km off Grande Comore (PDF p41). The field was found acoustically and by ROV, not by imaging sonar. This is the only case here with a stated steep-slope site.
- SA295. The search began with a sonar seabed survey and mapping (Dec 1987), with TV-camera sightings of light debris. Pinger search failed. The field was found by side-scan from a hired vessel 3 days into that search (Part 1, sec 1.12.1). The two oblong areas run along the ~320° current: high-density items to the SE, low-sink-rate items spread downstream.
- AI182. The seabed "appeared to be a flat sea bed, without any valleys or hills" (printed p71). Side-scan from Gardline Locator and LE Aoife gave "a rough idea about the sizes of the parts" (printed p71). SCARAB II used CTFM sonar on parallel lines 1,200 ft (366 m) apart (printed p79). Light items drifted east; the dense scatter "may not have been mapped" fully (printed p80).

## Sources (sha256 prefix of the downloaded file)

| doc | URL | file | sha256[:16] |
|---|---|---|---|
| BEA final report AF447 (EN, 2012; FAA copy) | https://www.faa.gov/sites/faa.gov/files/f-cp090601.en_.pdf | af447_final_en_faa.pdf | 81837d18d1ea504e |
| BEA Sea Search Operations AF447 (2012) | https://bea.aero/fileadmin/uploads/tx_elyextendttnews/sea.search.ops.af447.05.11.2012.en_03.pdf | af447_seasearch.pdf | cb8d38d83ff7ad8c |
| Egyptian MCA final report Flash 604 (FSF archive copy) | https://fss.aero/accident-reports/dvdfiles/EG/2004-01-03-EG.pdf | flash604_final.pdf | 7b1cd8190d4b8846 |
| Egyptian AAID final report MS804 EGAI2016-01 (BEA-hosted) | https://bea.aero/fileadmin/user_upload/SU-GCC.pdf | ms804_final.pdf | 86e53028e81d9cfb |
| Comoros final report 7O-ADJ (FR, BEA-hosted) | https://bea.aero/fileadmin/uploads/tx_elydbrapports/7O-ADJ.pdf | yemenia_final.pdf | 1baad331d05c6cac |
| 7O-ADJ annexes 8-9 (graphics only, no text) | https://www.bea.aero/fileadmin/documents/docspa/2009/7o-j090629/pdf/7o-j090629.annexes.8.et.9.pdf | yemenia_bea_comments_annex89.pdf | 294f4c0c492d374f |
| Margo Board of Inquiry, Part 1 (Wikisource transcription) | https://en.wikisource.org/wiki/Report_of_the_Board_of_Inquiry_into_the_Helderberg_air_disaster/Part_1 | saa295_margo_part1.html | dab709a47575599b |
| Kirpal Court of Inquiry report AI182 (scan, McMaster) | https://airindiaflight182.humanities.mcmaster.ca/wp-content/uploads/2022/09/Air-India-Offical-Investigation-.pdf | ai182_official.pdf | f76da94800449b94 |

## Gaps and caveats

- Impact speed and VS are missing for MS804, IY626, SA295 and AI182. The A320 and A310 reports give none. No SA295 DFDR was recovered. AI182 broke up in flight, so impact speed isn't a single number.
- Sensor resolution is not stated for any sensor that actually found a field. The only resolution figure is the AF447 phase-2 TAS (about 25 cm px), which did not cover the site.
- The Flash 604 piece counts come from the printed database, not the Excel CD (that is held by Egypt's MCA). They are lower bounds.
- MS804 "1.2 km x 525 m" is a recovery priority rectangle, not a measured field outline. Parts lay outside it.
- SA295 transcription not cross-checked against the Commons scan. The AI182 scan has no text layer, so it was read from page images. AI182 mass and breakup altitude were not read in the primary.
- None of the reports gives a terrain-vs-detection statement except AF447: AUV range was reduced on rough terrain, and ORION worked plains while the AUVs took rough ground.
