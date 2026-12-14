# Crash set B: water-impact debris fields (accident reports)

Worker B, 2026-12-14, for FREEZE §3 (Q16 model) and control C3. Machine-readable copy: `refs/crash_set_B.json`, which holds the page refs and flags for every field.
Raw downloads: `refs/raw/crash_B/`. These are untrusted files; their text was read with pypdf under `python -I`.

Flags: **VERIFIED** means read in the primary report text. **DERIVED** means arithmetic on verified numbers, with the method given. **SECONDARY** means a press or agency statement that is not in the report. **UNVERIFIED** means no primary source was found.
Page refs: `p.N` is the printed page and `pdf N` is the PDF page index.

## Key numbers

| id | type | mass t | impact kt | V/S fpm | breakup in flight | depth m | field L x W m | fields | pieces | largest piece | recovered by wt | found by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JT610 | 737-8 MAX | ~63.5 D | >340 (overspeed clacker) D | >10,000 V | no | 30-35 S | 200 x 140 V | 1 | n/s | engines, both MLG, empennage parts (no dims) | n/s | ROV + SSS + ULB locators |
| ET409 | 737-800 | ~70.0 D | 407.5 V (last DFDR, 1,291 ft) | ~38,000 D | no | 45 V | 300 x 100 V | 1 | 97 floating V | tail + aft fuselage to door 2L, one piece (no dims) | ~8% (initial phase) V | ULB 37.5 kHz, then cameras and divers |
| KD574 | 737-400 | 52.1 V | >400 (490 kcas max) V | 20,070 avg, 53,760 max V | partial (structural failure at M0.926) | 1,900-2,000 V | 500 x 400 V (doubtful) | 1-2 | n/s, "highly fragmented" | elevator sections floated ashore | n/s (recorders only) | ULB (Mary Sears), 24 kHz sonar, multibeam, ROV |
| SJ182 | 737-500 | ~45.6 D | >340 (overspeed sound) D | ~28,000 D | no | 16 V | 110 x 80 V | 1 | n/s | n/s | n/s | multibeam (figure), ULBs |
| SR111 | MD-11 | ~228 D | 300 V | ~10,400 D | no (fire, intact at entry) | 55 V | 125 x 95 V | 1 | >2 million V | none described; large pieces >~1.2 m counted only for wing spars and ribs | 98% V | ULB (submarine), then SSS, LLS and multibeam |
| MI185 | 737-300 (river) | ~49.5 D | ~570-600 KEAS (model) U | n/s | partial (empennage) | 8 V | 80 x 60 V, plus land scatter | 2 | n/s | wing panel ~2 m V | 73% V | divers by touch, dredge, sonar picture |

V = VERIFIED, D = DERIVED, S = SECONDARY, U = UNVERIFIED, n/s = not stated in the report.

## By accident

### JT610 Lion Air (KNKT.18.10.35.04, 2019)
Source: mirror of the KNKT final report at https://www.baaa-acro.com/sites/default/files/2019-10/PK-LQP_0.pdf. The official knkt.go.id URL returned 404/403.
- Field: wreckage "scattered over an area about 200 by 140 meters", 370 m from the last ADS-B position (s.1.12, p.86). VERIFIED
- Search: the team used an ROV with an underwater camera, side scan sonar and 4 ULB locators (s.1.12, p.85). No frequency, altitude or resolution is given. The airframe 8.8 kHz LF ULB was not detected (s.1.15, p.87). VERIFIED
- Recovered: parts from both engines, both main gears, the empennage, doors, wings and a CB panel. The report calls it a high-energy impact (p.86). No counts or dimensions. VERIFIED
- Descent: "rate of descent was more than 10,000 feet/minute" at 23:31:46. Overspeed clacker at 23:31:51. DFDR end at 23:31:54 (s.1.1, p.27). VERIFIED
- Mass: actual TOW 63,974 kg (p.92), giving about 63.5 t at impact. DERIVED
- Depth: not in the report. Basarnas via the press gives 30-35 m. SECONDARY
- Terrain: not described.

### ET409 Ethiopian (Lebanon MPWT report, 2012, hosted by BEA)
Source: https://bea.aero/fileadmin/documents/docspa/2010/et-b100125.en/pdf/et-b100125.en_06.pdf
- Field: "about 300 meters long and 100 meters wide", heading 210 deg magnetic, depth about 45 m (s.1.12.1, p.37). VERIFIED
- Largest pieces: the tail section (horizontal and vertical stabilizer) and the aft fuselage forward to door 2L, found in the NE part of the field (p.37). The ROV video showed both stabilizer surfaces with about 1 m missing from each end, a flap portion, and cockpit frame portions (s.1.12.3, p.40). No dimensions are given. VERIFIED
- Pieces: 97 floating debris pieces recovered by 4 Feb 2010 (s.1.12.2, p.38). Some of these were not from the aircraft. Observation: "high degree of fragmentation". VERIFIED
- Recovered: "About 8%" during the initial recovery (p.37). VERIFIED
- Impact: last DFDR record was 407.5 kt, 1,291 ft, pitch 32.2 deg nose down, left bank 61.5 deg (s.1.1, p.25). Maximum nose-down pitch was 63.1 deg (p.17). VERIFIED
- V/S: 5,110 ft to 1,291 ft in 6 s gives about 38,000 fpm. DERIVED
- Mass: TOW 70,443 kg (s.1.6.3, p.31). DERIVED
- Detection: the site was found by ULB (37.5 kHz) after a false lead. A signal was reported 14 km W at 1,400 m depth, and sonar there showed "shapes that are not consistent with the geology" (s.1.18.1, p.54; chronology p.113-114). The report also notes a lack of precise seabed data in Lebanese waters. VERIFIED

### KD574 Adam Air (NTSC KNKT/07.01/08.01.36, 2008)
Source: mirror at https://asn.flightsafety.org/reports/2007/20070101_B734_PK-KKW.pdf. The ATSB copy timed out.
- Field: "highly fragmented" wreckage over an area of seabed "about 400 meters by 500 meters, between the two ULBs" (s.1.12, p.29). VERIFIED
  - Caveat: the ULBs were at 2,000 m and 1,900 m depth and 1.4 km apart (s.1.11, p.19), and recovery began in "the south debris or wreckage field" (p.33). So the extent and the number of fields are uncertain (1-2).
- Fragmentation: the field was small "due to the steep impact angle". The report says a pressure wave burst the fuselage (p.29).
- Pieces: only the recorders and significant items were recovered. The ROV arms could lift 25 kg and objects of about 30 x 40 cm (p.32). Floating parts that came ashore: the outboard right elevator, left elevator, tabs, a spoiler panel and composite panels (p.31). VERIFIED
- Sensors (p.29-32):
  - Mary Sears had to pass within 500 m of a beacon to detect it.
  - Baruna Jaya IV colour sonar: 24 kHz, rated to 4,000 m.
  - Multibeam: rated to 1,000 m, with about 1 m resolution at 100 m depth.
  - ROV Remora 6000: sonar range about 100 m horizontal, beam about 50 m wide at 100 m, camera range about 10 m.
  - VERIFIED
- Dynamics: average descent was 20,070 fpm from 35,008 ft to 9,920 ft in 75 s. Maximum descent was 53,760 fpm. Airspeed reached about 490 kcas, above Vd 400. Mach 0.926. A structural failure occurred at the +3.5 g to -2.8 g load reversal (s.1.11.1, p.22-23). VERIFIED
- Mass: 52,118 kg from the DFDR (s.1.6.4). VERIFIED
- Terrain: not described.

### SJ182 Sriwijaya (KNKT.21.01.01.04, 2022)
Source: https://knkt.go.id/Repo/Files/Laporan/Penerbangan/2021/KNKT.21.01.01.04-Final-Report.pdf (official).
- Field: "about 80 by 110 meters on the seabed at a depth of approximately 16 meters", about 80 m SE of the last ADS-B position (s.1.12, p.40). VERIFIED
- Survey: Figure 18 is titled "Scanning result from multibeam echosounder" (p.41). No specifications are given. The FDR ULB was 35 m from the CSMU. VERIFIED
- Pieces and sizes: not stated.
- Dynamics: from the top at 10,700 ft at 07:40:05 to FDR end at 07:40:28 near the site (s.1.1, p.3), which gives about 28,000 fpm. DERIVED
  - Pitch was more than 10 deg nose down at 07:40:10. VERIFIED
  - An overspeed-like sound was heard at 07:40:20 (CVR, pdf 56).
- Mass: TOW 101,088 lb, giving about 45.6 t at impact. DERIVED

### SR111 Swissair (TSB A98H0003, 2003), the fragmentation anchor
Sources:
- Report: https://www.sust.admin.ch/inhalte/AV-berichte/1762_en.pdf (the STSB-hosted copy; the TSB PDF returned 403).
- TSB STI pages dit-sti-42, 43 and 47.
- TSB chronology on bst.gc.ca.

Details:
- Field: "approximately 125 by 95 m", water depth about 55 m. It was a single, irregularly shaped field with no major piece outside it (s.1.12.1.1, p.77). STI 47 gives the main field as 125 m E-W by 50 m N-S. The chronology's early figure was about 70 x 30 m. VERIFIED
- Pieces: "more than 2 million pieces" (STI 43), and dredging added an estimated 1 million (chronology). VERIFIED
- Recovered: 126,554 kg, about 98% of structural weight (p.77). By method (p.78-79):
  - heavy lift: about 68,040 kg
  - scallop dragger: about 34,020 kg (1,839 tows)
  - suction dredge: about 12,701 kg
  - ROV: about 2,268 kg
  - initial recovery: 6.8-9.1 t
  - VERIFIED
- Size information:
  - The wing layout used only pieces "greater than approximately four feet" (about 1.2 m). Of those, the rear spar gave 4 left and 7 right pieces, and ribs and bulkheads gave 1 left and 4 right. No large front-spar pieces were recovered, and no large vertical-stabilizer pieces (STI 42).
  - Wires broke into 10-100 cm segments (p.80).
  - The final ROV phase retrieved only debris larger than 30 cm.
  - No largest-piece dimensions are stated anywhere. VERIFIED
- Impact: 300 kt from the ASI dial marks. Attitude about 20 deg nose down, with bank above 60 deg (structure) or 110 deg (SAI). Longitudinal impact forces were at least 350 g (s.1.12.6, 1.12.12, 1.13.3; p.97, 103-104). VERIFIED
- V/S: about 10,400 fpm. DERIVED
- Mass: about 228 t at impact, derived from "230 tonnes" (the aircraft weight reported at 01:21:20). DERIVED
- How it was found: the submarine HMCS Okanagan homed in on the ULBs (p.77).
- Survey (STI 47):
  - Canadian Seabed Research ran a laser line scan and side-scan survey over about 1 nm².
  - Survey lines were 10 m apart, and the SSS ran at 50 m range per side for 100% coverage.
  - Dynamically focused multibeam SSS was also run at high tow speed, along with high-resolution multibeam bathymetry.
  - Swell above about 2 m upset the tow altitude, and turbidity cut resolution.
  - VERIFIED
- Terrain and detection difficulty: irregular topography, rock outcrops and cobble "caused aircraft debris to blend into its surroundings" on conventional sonar. The seabed is loose glacial silt, sand and gravel over clay, with bedrock to the east (STI 47). VERIFIED

### MI185 SilkAir (NTSC, Dec 2000); river, fragmentation datum only
Source: mirror at https://asn.flightsafety.org/reports/1997/19971219_B733_9V-TRF.pdf
- Field: most wreckage lay in about 60 x 80 m of the Musi River, which is about 700 m wide and about 8 m deep there (s.1.12, p.7). Empennage parts lay on land 0.7-4 km east (p.8). The wreckage was buried in mud and dredged to 5 m below the clay (p.7). VERIFIED
- Largest river piece: "a wing panel approximately two metres long" (s.1.12.1.1, p.9). VERIFIED
- Recovered: about 73% of empty weight (Appendix D boxes total 22,150 kg). About 85% of engine weight was recovered (p.8, 13). VERIFIED
- Detection: a sonar picture documented the buried debris (s.2.2, p.28-29). Divers searched by touch. VERIFIED
- Impact: the flutter study puts the aircraft at about 570 KEAS at 5,000 ft and about 600 KEAS at 3,000 ft (s.1.16.5). This is a model estimate, not a measured speed. UNVERIFIED as an impact speed.
- Mass: TOW 51,856 kg, giving about 49.5 t at impact. DERIVED

## Notes for the Q16 / C3 fit
- High-energy cases (V/S > 10,000 fpm or impact > 250 kt): JT610, ET409, KD574, SJ182 and SR111 all qualify. MI185 qualifies too, but it is a river burial.
- Piece-size tails: no report gives a size distribution or counts by size class. The only quantitative size data are:
  - SR111: more than 2 million pieces in total, 98% recovered by weight, a partial count of at least 16 wing pieces of about 1.2 m or more, and wires 0.1-1 m.
  - MI185: largest river piece about 2 m.
  - ET409: one large intact tail and aft-fuselage piece at 407 kt and 32 deg nose down. This is an important counter-example to "everything small".
- C3 therefore has to use "largest piece" targets for most cases, and several are qualitative ("no dims"). Expect C3 to be weakly constrained.
- Detection notes:
  - Every field was first found by ULB, by floating debris, or by a dense search near the last radar or ADS-B point. None was found by blind wide-area imaging.
  - SR111 is the only report that comments on sonar detectability (rock and cobble clutter).
  - ET409 records a false sonar contact.
- Not covered: Germanwings and other land impacts (excluded by the task).
