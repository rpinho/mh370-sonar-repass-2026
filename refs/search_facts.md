# MH370 search facts (worker extraction for mh370_repass_1214)

Extracted 2026-12-14 by a fact-extraction worker. FREEZE.md was read, not edited. Blindness rule kept: nothing under the
Antigravity `mh370_sas_swath_pod_map`, `mh370_armada_residual_map`, `mh370_sonar_fragmentation_pod`, or `mh370_sonar_audit`
src/results was read.

**Status labels.** VERIFIED means read in the primary source by this worker, with the page given. SECONDARY means news, a company
page or another secondary site. UNVERIFIED means a search snippet only, or not found. DERIVED means arithmetic on VERIFIED numbers,
done here.

**Page convention for OPS.** "p. N (pdf M)": N is the printed page and M is the PDF page. In the main body, pdf = printed + 9.
Appendix D (Fugro Vol. 7) and Appendix E (Phoenix) are cited by PDF page.

## Sources (raw copies in `refs/raw/search_facts/`, untrusted, gitignored by the lane)

| Key | Document | URL (atsb.gov.au refuses direct fetches; copies came through the Wayback Machine `id_` capture shown) | SHA-256 (first 16) |
|---|---|---|---|
| OPS | ATSB, *The Operational Search for MH370*, AE-2014-054, 3 Oct 2017 (440 pp; App. D = Fugro Vol. 7 Summary Report; App. E = Phoenix End of Contract Report) | https://www.atsb.gov.au/media/5773565/operational-search-for-mh370_final_3oct2017.pdf (capture 20190202225508) | bb6ccea27d83d42c |
| FPR | ATSB, *MH370 – First Principles Review*, 20 Dec 2016 | https://www.atsb.gov.au/media/5772107/ae2014054_final-first-principles-report.pdf (20170309025408) | 7962523cac4c06b4 |
| FS15 | ATSB fact sheet *MH370: Sonar Contacts*, 24 Jul 2015 | https://www.atsb.gov.au/media/5318162/MH370_SonarContact_FactSheet_july.pdf (20170309025355) | 55e8f5978f16dc1f |
| SA14 | ATSB, *MH370 – Definition of Underwater Search Areas*, 18 Aug 2014 | https://www.atsb.gov.au/media/5243942/ae-2014-054_mh370_-_definition_of_underwater_search_areas_18aug2014.pdf | e54d7c62f8ffb250 |
| SA15 | ATSB, *Definition of Underwater Search Areas* update, 3 Dec 2015 | https://atsb.gov.au/media/5733650/AE-2014-054_MH370-Definition%20of%20Underwater%20Search%20Areas_3Dec2015.pdf (20151203125654) | 66093d3466ed2d9a |
| SDU16 | ATSB, *MH370 – Search and debris examination update*, 2 Nov 2016 | https://www.atsb.gov.au/media/5771939/ae-2014-054_mh370-search-and-debris-update_2nov-2016_v2.pdf | c64712ed922c9dfa |
| WAM322 | Anderson R. (2018) WA Museum Report No. 322 (local copy `../mh370_search_theory_1213/lead46_detection/raw/wam322.txt`) | https://safety4sea.com/wp-content/uploads/2018/05/Western-Australia-Museum-Maritime-archaeological-analysis-of-two-historic-shipwrecks-located-during-the-MH370-aircraft-search-2018_05.pdf | (see lead46 results/raw_sha256.txt) |
| DSTG | Davey et al. (2016) *Bayesian Methods in the Search for MH370*, Springer (local `bayes_book.txt`) | https://library.oapen.org/handle/20.500.12657/27976 | (lead46) |
| ARC | ATSB 7th-arc GIS layer "7thArc_SingleLine" (copyrightText "ATSB. Satellite and aircraft specialists") | https://services1.arcgis.com/wfNKYeHsOyaFyPw3/ArcGIS/rest/services/7thArc_SingleLine/FeatureServer/0 | 5932f92aa73d53a8 (geojson) |
| Weekly updates | ATSB Operational Search Updates (12 of 113 retrieved; Wayback throttled the rest) | `refs/raw/search_facts/updates/` | per file |

---

## 1. Wrecks, man-made objects, contacts

### 1a. How many shipwrecks? Answer: **four**, of which **two are historic** (that resolves the lead's "4")

| Fact | Value | Source | Status |
|---|---|---|---|
| Shipwrecks found by the 2014-17 search | **4** ("Four shipwrecks were identified in the area searched") | OPS Executive summary, pdf 4; OPS p. 90 (pdf 99): "In total, four shipwrecks were found" | VERIFIED |
| Same count, with dates | 4 sonar contacts identified as shipwrecks: IOS-001 (May 2015), IOS-002 (Dec 2015), and two more found in **March 2016** and **October 2016** | WAM322 p. 7 | VERIFIED |
| Wrecks #3 and #4 | Late-20th-century motorised fishing trawlers, excluded from WAM 322 | WAM322 p. 7 | VERIFIED |
| Wreck #3 | "recent steel fishing vessel, found upright, intact and complete with nets" | OPS App. D (Fugro Vol7 §4.3.3, p. 30 of 52), pdf 241 | VERIFIED |
| Wreck #4 | "small wooden fishing vessel with substantial damage to the bow" | OPS App. D §4.3.4, pdf 242 | VERIFIED |
| Positions and depths of wrecks #3 and #4 | Not published in any document read | OPS, WAM322, FPR | UNVERIFIED (not found) |

So "2" (WAM 322's historic wrecks) and "4" (ATSB's total) are both correct. They count different things.

### 1b. Per-wreck table

| ID | Name / type | Position | Depth | Found by (sensor) | Date | Signature / size | Follow-up | Status and source |
|---|---|---|---|---|---|---|---|---|
| Shipwreck #1 = **IOS-001** | Wooden (iron-fastened) sailing ship carrying coal, mid-to-late 19th C | **37°40'18"S 89°23'05"E**, "12 nautical miles east of the 7th arc" | **3900 m** (Fugro Vol7: "3800 m of water") | Fugro Equator, **deep-tow 75 kHz SSS** | WAM: "On 19 May 2015" (detection). The ATSB announced it publicly on 13 May 2015 (SECONDARY), so the 19 May date may be a Fugro press-release date | Deep tow saw "a cluster of small sonar targets". Site scattered over ~**460 x 630 m**; main concentration ~**350 x 250 m**; coal over **340 x 270 m**; largest item a 6 m rectangular metal object (water tank). OPS p. 89: debris field "300 m by 250 m", objects mostly "less than 25 cm high", "a few pieces of debris near 1 m" | AUV (Fugro Supporter, Echo Surveyor VII) 410 kHz SSS at 100 m range, then a ~10 m-altitude photo mission (~12,000 photos over ~30,000 m²). ProSAS (DHJ101) re-imaged it on 19 Mar 2016 at 1300 m range | VERIFIED: WAM322 pp. 8-9, 21-24 (coal, tank), 27 (site extent); OPS pp. 89, 91-93 (pdf 98, 100-102); Fugro Vol7 pdf 236-239; Phoenix App. E pdf 282. 13 May date: gCaptain 2015-05-13, SECONDARY |
| Shipwreck #2 = **IOS-002** (ATSB contacts **HH0009** + **HH0009A**) | Iron two-decked sailing ship of 1860-1890s, 1000-1500 tons; LOA incl. bowsprit **75 m**, deck length 67-68 m | **37°53'28"S 88°59'14"E**, 36 km SSW of IOS-001 | **3732 m** | Fugro Vol7: "Deep Tow" (original detection, "bright patch ... with shadows"). Re-imaged by the deep tow at ~35 m altitude and by the Havila Harmony AUV at 30 m altitude | Located **19 Dec 2015**; the ATSB update of 13 Jan 2016 announced it | Upright intact hull. HH0009A (700 m SE) holds a coal field of ~**700 x 350 m**, a deck ventilator and a 1.22 m iron tank | ROV (Remora III, DHJ101) on **19 Nov 2016**: video plus coal samples | VERIFIED: WAM322 pp. 33-37; Fugro Vol7 pdf 239-240 |
| Shipwreck #3 | Recent steel fishing vessel, intact, with nets | not published | not published | Shown on a "sidescan sonar image" (sensor unnamed); photographed | Mar 2016 (WAM) | Fig 4.14 scale bar 25 m | Camera images exist (Fig 4.15) | VERIFIED: Fugro Vol7 pdf 241; WAM322 p. 7 |
| Shipwreck #4 | Small wooden fishing vessel, bow damage | not published | not published | not stated (photos of port and starboard bow) | Oct 2016 (WAM) | n/a | Imaged, likely by ROV (Oct 2016 was the DHJ101 ROV campaign: inference, not stated) | VERIFIED type/date; sensor UNVERIFIED |

### 1c. Other man-made objects reported

| Object | Detail | Source | Status |
|---|---|---|---|
| 200 L (44 gal) steel drum | Deep-tow SSS detected it at **690 m** range and on the adjacent line at **1100 m** range, on a smooth seabed. ROV photo taken | OPS App. D §4.3.5, pdf 243-244 | VERIFIED |
| ROV findings in general | Targets were "a combination of seafloor geology and manmade objects", including shipwrecks, "a pile of wire rope", and "a 55 gallon drum" | OPS App. E (Phoenix), pdf 287 | VERIFIED |
| ROV image set | "Figure 72: ROV images of man-made findings" (a selection, items not listed in text) | OPS p. 93-94 (pdf 102-103) | VERIFIED (figure only) |
| Anchors, capstan, chain, chest, water tank | All on Shipwreck #1, not separate contacts | Fugro Vol7 pdf 237-239; WAM322 | VERIFIED |

### 1d. Sonar contacts: totals, classification, re-inspection

| Quantity | Value | Source | Status |
|---|---|---|---|
| Classification scheme | Level/Class 1: high interest, investigate now. 2: "only possibly" related. 3: marked but unlikely | OPS p. 90 (pdf 99); Fugro Vol7 pdf 231 | VERIFIED |
| Final counts (Oct 2017) | **618 level-3, 41 level-2, 2 level-1 = 661** ("661 areas of interest") | OPS p. 90 (pdf 99); Executive summary pdf 4 | VERIFIED |
| The two level-1 contacts | (i) iron and coal remains of a wooden shipwreck (IOS-001); (ii) a scattered rock field | OPS p. 90; FS15 p. 4 | VERIFIED |
| Investigated and eliminated | **82** contacts, by AUV, ROV or deep tow, using high-frequency sonar or optical camera | OPS p. 90 (pdf 99) | VERIFIED |
| Split of the 82 | **43 AUV investigations (2 with towfish) + 39 ROV investigations** (Fig 66 legend) | OPS p. 91 (pdf 100) Figure 66 | VERIFIED (read from figure legend) |
| ROV | "In total 39 discrete areas were investigated" by ROV. Phoenix: Remora III made **33 dives** to depths of 4,800 m. OPS p. 128: "30 dives" during the Oct-Dec 2016 period | OPS p. 93 (pdf 102); App. E pdf 287; OPS p. 128 | VERIFIED (dive and area counts differ; one dive could cover several contacts) |
| Named ROV targets (2016) | GP-001, GP-038, GP-042, FS0052A, FE0151, FE0152, FD0268, FD0292, FE0150, FE0162, FE0164, FD0319, RMSFD002, HH0009A, FE0154A, FE0154B, HH0029 (partial list). Prefixes: GP = Go Phoenix, FS = Fugro Supporter, FE = Fugro Equator, FD = Fugro Discovery, HH = Havila Harmony (inference) | OPS App. E pdf 286-287 | VERIFIED (IDs); prefix mapping is inference |
| Dec 2016 interim counts | 605 level-3, 39 level-2, 2 level-1; 74 investigated | FPR p. 11 | VERIFIED |
| Jul 2015 interim counts | >400 cat-3, >20 cat-2, 2 cat-1 | FS15 pp. 1, 3, 4 | VERIFIED |
| Cat-1 follow-up protocol | High-res sonar at "between 35 metres and 50 metres" altitude, then a photo mission at 8-10 m | FS15 p. 4 | VERIFIED |
| Fugro contact picks, per phase (Fig 4.4): SSS contacts picked / reports forwarded to ATSB / picked by both primary reviewers | Discovery DT 1405/326/135; Equator DT 817/180/60; Supporter AUV 145/54/15; Harmony AUV 155/27/9; Equator AUV 104/28/6. **Totals 2626 / 615 / 225** (Fugro vessels only; excludes ProSAS) | OPS App. D Fig 4.4, pdf 235 (read from rendered chart labels) | VERIFIED (chart labels); totals DERIVED |
| Automatic target recognition re-analysis | "No new contacts have been identified to date" with ATR software | OPS p. 83 (pdf 92) | VERIFIED |
| Bathymetry backscatter "areas of interest" (GA, ship MBES) | 53 navigation features, 42 response-uncertainty areas, **608 potential targets**. One discounted nadir target later coincided with a shipwreck | OPS p. 52 (pdf 61) Table 20 | VERIFIED |

### 1e. Ocean Infinity 2018 and 2025-26: wrecks or man-made objects

| Item | Value | Source | Status |
|---|---|---|---|
| OI 2018: wrecks or objects reported | None reported in OI's conclusion statement or the press read | oceaninfinity.com/conclusion-of-current-search-for-malaysian-airlines-flight-mh370/ | SECONDARY (absence of evidence) |
| OI 2025-26: wrecks or objects reported | None. The AAIB said the search had not "yielded any findings" confirming the wreck location | Malay Mail 2026-03-08 (AAIB/MOT statement) | SECONDARY |

---

## 2. Sonar systems by area

| System | Vessel(s) | Key specs | Area covered | Source | Status |
|---|---|---|---|---|---|
| **Deep-tow SSS**: EdgeTech DT-1 "Dragon" / DT-2 "Intrepid" (Discovery), "Spero" (Equator); WAM calls it an EdgeTech 2400-series deep tow | Fugro Discovery (DT from 22 Oct 2014 to 11 Aug 2016); Fugro Equator (DT 5/15 Jan 2015 to 15 Oct 2016) | EdgeTech chirp SSS at **75 kHz** for search and **410 kHz** for high frequency; 6000 m rated. Search frequency **75 kHz**; speed 2.5-3 kn; validated swath **2,000 m** (1,000 m per side); data collected over 2,200 m (outer 100 m used only for overlap); line spacing mostly **1,700 m** (≈300 m overlap; early lines 2,000 m at 1,250 m range, then 1,800 m at 1,110 m; 1,600 m if USBL dropped). Nadir filled by **EM2040 MBES (200 kHz)**. Coverage >200 km²/operational day. Terrain-avoidance holiday flagged where altitude was **>300 m**. The nadir test passed at altitudes **125-200 m**; altitude was "mostly" <200 m. A **nominal tow altitude is not stated** | **103,211.5 km²** DT (Equator 51,389.6; Discovery 51,821.9). "Virgin" SSS coverage by Equator (DT and AUV) plus Discovery: 104,033 km² | OPS pp. 58-59 (pdf 67-68), p. 89 (pdf 98), p. 86 (pdf 95); App. D pdf 214, 224-225, 227, 248-249; WAM322 p. 7 | VERIFIED |
| Deep-tow SSS resolution (along-track / across-track, near and far) | **Not published by ATSB.** The performance spec is detecting a **2 m³** object (test targets 1.3 m to 2 m cubes, crosses, cylinder at 650 m depth) reliably out to 1,000 m range at 3 kn | OPS p. 54 (pdf 63), pp. 60-62 (pdf 69-71) | VERIFIED (spec). Pixel resolution UNVERIFIED. The EdgeTech 2400 brochure snippet gives 0.75°-1.3° horizontal beam widths across 75/120/410 kHz (UNVERIFIED snippet). That implies roughly 13-23 m along-track at 1 km for the widest beams (DERIVED from an unverified input; do not use for headlines) |
| WAM's description of the deep tow | MBES 200-400 kHz; SSS 75/410 kHz; "maximum 2500m swathe width" | WAM322 p. 7 | VERIFIED (WAM wording; ATSB's validated swath is 2,000 m) |
| **SAS: ProSAS SLH PS-60** (Hydrospheric Solutions / Phoenix International) on **Go Phoenix** | Go Phoenix, 6 Oct 2014 to 19 Jun 2015 (8 swings), Malaysian-funded | **60 kHz** SAS, 6,000 m rated. "consistent resolution of 10 cm over the entire swath width". Speed ~1.8 kn; swath **2,000 m**. MBES for nadir; INS, DVL, USBL | **Underwater Search Area 1, 32.8°S-35°S along the 7th arc, ≈14,000 km²** (FPR p. 7 says Go Phoenix was tasked 32.8°S-34.5°S). FPR: searched widths north of 36°S ~12-17 NM east and ~10-21 NM west of the arc | OPS p. 59 (pdf 68), pp. 64-66, 71 (pdf 73-75, 80), App. A pdf ~7154-7163 lines; FPR pp. 7, 14 | VERIFIED |
| ProSAS on **Dong Hai Jiu 101** | DHJ101; SAS operations from 25 Feb 2016; towfish lost 21 Mar 2016, recovered by ROV 15-18 Apr 2016; operations suspended Aug 2016 after "two swings with minimal underwater search time" | **Upgraded with an added (4th) array panel**. Run at **1,100 m range scale** (per side), keeping ≥200 m overlap (>500 m achieved). Imaged Shipwreck #1 at a **1,300 m** range scale on 19 Mar 2016; LPD test line on 20 Mar 2016 | Lines DT13A-21A_19SE to _25SE, KP170-KP355, east of the 7th arc (no km² given) | OPS p. 74 fn 26 (pdf 83), p. 128; App. E pdf 279, 281-282 | VERIFIED |
| **SAS total area** | ≈ **16,769 km²** = 121,502 − 104,033 − 700 (total SSS coverage minus Fugro DT minus Supporter/Harmony AUV) | OPS App. D pdf 225 | DERIVED |
| SAS effect on LPD | SAS's higher resolution "decreased the number of LPD areas substantially" | OPS p. 87 (pdf 96) | VERIFIED |
| **AUV: Kongsberg HUGIN 1000 "Echo Surveyor VII" (ES7)**, Fugro | Fugro Supporter (Jan-May 2015, 3 swings); Havila Harmony (23 Nov 2015 to 26 Mar 2016); Fugro Equator (22 Oct 2016 to 23 Jan 2017) | Rated to **4,500 m**. SSS **EdgeTech 2400 75/410 kHz chirp** (same transducers as the deep tow); EM2040 200 kHz MBES; EdgeTech 2200-DW 2-16 kHz SBP; Kongsberg NEO 11 MP monochrome camera. Speed **up to 3.6 kn**; validated to **2,000 m** swath but run at "generally lower range scales" for infill. Contact-investigation passes: 410 kHz at **100 m** range; high-res sonar at **35-50 m** altitude (IOS-002 at 30 m); photos at **8-10 m**. Mission <26 h. A wide-area infill altitude is not stated | Supporter + Harmony **700 km²** (virgin plus infill as stated). Infill (Table 4.2): Supporter 368.95 km² filled (85.37%); Harmony 423.98 (73.49%); Equator AUV 266.94 (74.85%). Equator AUV Dec 2016-Jan 2017 also searched within 25 NM west of the arc, **34.7°S-36.1°S** | OPS pp. 56-59 (pdf 65-68), 77 (pdf 86), 88 (pdf 97); App. D pdf 212, 214-215, 225, 234, 249; FS15 p. 4; WAM322 pp. 9, 33 | VERIFIED |
| Line-km by phase | Equator DT 29,635; Discovery DT 29,884; Supporter AUV 5,491; Harmony AUV 7,431; Equator AUV 5,234; total incl. MBES 126,025 | OPS App. D Table 3.6, pdf 225 | VERIFIED |
| ROV: Phoenix **Remora III** | DHJ101, Apr 2016 (ProSAS recovery); Oct-Dec 2016 contact investigation | 6,000 m rated; video, scanning sonar, USBL; 5-6 h per dive cycle; worked to 4,800 m | OPS p. 57 (pdf 66); App. E pdf 286-287 | VERIFIED |
| 2014 phase-1 AUV (Ocean Shield, Phoenix "Artemis" Bluefin-21) | 120 kHz SSS at 400 m range, **45 m altitude**; 860 km² around the TPL detections, finished 28 May 2014 | OPS p. 42 (pdf 51) | VERIFIED |
| **Ocean Infinity 2018** | Seabed Constructor, up to **8 HUGIN** AUVs (6,000 m rated, ~48 h endurance) carrying SSS, **SAS**, MBES, SBP, HD camera, magnetometer | >**112,000 km²** in "a little over 3 months" of operational days (initial target 25,000 km²) | Kongsberg 2018 story; OI conclusion page | SECONDARY. The SAS/SSS model, frequency, resolution, swath and altitude were **not found** (UNVERIFIED). A search snippet says Kraken had a contract to supply SAS (UNVERIFIED) |
| **Ocean Infinity 2025-26** | Vessel and AUV specs not stated in the statements read | Target "new 15,000 sq km area". Phase 1 **25-28 Mar 2025**; Phase 2 **31 Dec 2025 to 23 Jan 2026**; **28 operational days**; ≈**7,571 km²** surveyed. OI's cumulative figure since 2018 is ">140,000 km²" over 151 days at sea | Malay Mail 2026-03-08 (AAIB statement); Malay Mail / The Star 2026-03-09 | SECONDARY |

---

## 3. Detection probability, data quality, detectability of a debris field

| Statement | Value | Source | Status |
|---|---|---|---|
| Confidence-of-detection ratings by data class (quantitative POD scheme) | Shadow, off-track, equipment-failure and **terrain-avoidance gaps: 0%**. **LPD: 50-90%, nominal 70%**. Good coverage: **>95%** | OPS p. 95 (pdf 104) | VERIFIED |
| LPD definition | Valid sonar data but detection confidence "less than nominal": complex geology, rock fields, environment or data quality | OPS p. 87 (pdf 96) | VERIFIED |
| LPD share | "about two per cent" of the deep-tow area; ~**48%** of LPD searched at least twice (FPR Dec 2016: ~35%) | OPS pp. 87-88, 95; FPR p. 13 | VERIFIED |
| Single-pass deep-tow coverage | ~**98%**; the remaining 2% had effectively no data (FPR Dec 2016 said 97%/3%) | OPS p. 86 (pdf 95); FPR p. 12 | VERIFIED |
| Holiday definitions | Terrain avoidance (altitude >300 m); shadow (terrain masks or steep down-slope gives no return); off-track (gap beyond 1,000 m valid range); equipment failure | OPS pp. 86-87; App. D pdf 214 | VERIFIED |
| Remaining holidays at the end, all vessels incl. Go Phoenix and DJ101 (Table 4.1): polygons / km² | Equipment failure 88 / 17.1; off-tracks 8 / 19.2; **shadow zones 5,026 / 312.94**; **terrain avoidance 146 / 218.79**; **LPD 7,440 / 2,510.09**. Fugro share: 40 / 3.49; 2 / 0.07; 4,521 / 264.09; 120 / 116.34; 7,285 / 2,379.72 | OPS App. D Table 4.1, pdf 233 | VERIFIED. Sum of remaining gaps = 568.0 km² (DERIVED) |
| AUV re-survey outcome of holidays | Equator AUV 266.94 km² filled (74.85%); 70.59 km² (19.79%) became LPD. Supporter 11.58% became LPD; Harmony 24.05%. LPD re-surveys "generally confirmed ... complex geology and/or a dynamic sea floor" | OPS App. D Table 4.2, pdf 234 | VERIFIED |
| Re-survey rule | Gaps >200 x 200 m (not LPD) were scheduled for re-survey, prioritised by size and closeness to the arc. LPD was "typically not resurveyed except in specific cases" (Geelvinck Fracture Zone, covered by multiple AUV and DT passes) | FPR p. 13; OPS p. 88 (pdf 97) | VERIFIED |
| Coverage statistics by area (Fig 73, 100 m x 100 m gap metric): high confidence (>95%) / lower confidence (~70%) / data gaps (0%) | **Red** = Indicative Search Area (to 27.5 NM NW, 25 NM SE; DT SSS + SAS + AUV): 98.7 / 1.1 / 0.2%. **Orange** = north of ISA (23 NM NW, 17 NM SE; DT SSS + AUV): **91.5 / 7.8 / 0.7%**. **Yellow** = furthest north (10 NM NW, 13 NM SE; mainly SAS + AUV): 97.8 / 1.1 / 1.1%. **Purple** = outside 27.5-36 NM NW and 25-41 NM SE (mainly DT SSS): 97.9 / 1.5 / 0.6%. **Combined: 97.4 / 2.1 / 0.5%** | OPS pp. 95-96 (pdf 104-105), Figure 73 | VERIFIED (figure labels matched to box colours by this worker) |
| Overall-POD implied by the ATSB scheme | ≥ 0.974 × 0.95 + 0.021 × 0.70 ≈ **0.94** (with >95% read as 0.95) | from Fig 73 | DERIVED |
| FPR headline | Nearly 120,000 km², covering >85% of the highest-probability paths, searched "to a level of confidence greater than 95 per cent". Indicative area 36-39.3°S: LPD 606.7 km² (0.98%), gaps 119.29 km² (0.19%) | OPS p. 80 (pdf 89); FPR pp. 13, 23 | VERIFIED |
| Debris-field size assumption | Historical study: a B777 field at these depths would be "at least 100 m x 100 m", "very likely" >200 x 200 m. Gaps <200 x 200 m can be discounted "with a moderate to high degree of confidence", but ATSB kept the 100 m metric (it changes coverage only 0.1-0.2%) | OPS p. 83 (pdf 92), pp. 96-97 (pdf 105-106) | VERIFIED |
| Gap and LPD size distribution | Filtering out items <200 x 200 m cuts the gap count by 78% and the LPD count by 60%, but the area by only 24% and 7% | OPS p. 96 (pdf 105) | VERIFIED |
| Field test of detectability (Shipwreck #1 site) | 4 deep-tow lines at 125, 130, 165 and 200 m altitude: a "200 m by 200 m low lying debris field" was detected in the SSS nadir up to 200 m altitude "with a high degree of confidence over a fairly benign seafloor". Used to discount thin MBES-dropout nadir gaps (100-150 m wide) | OPS p. 89 (pdf 98) | VERIFIED |
| AF447 reference | Field ~600 x 200 m at 3,980 m; engine cores ~2 m³ drove the detection spec | OPS pp. 53-54 (pdf 62-63) | VERIFIED |
| DSTG POD | AF447 analysis modelled SSS POD as **0.9**. For MH370: "highly unlikely" the search would miss the aircraft if the right location was searched; terrain masking leaves "small pockets" | DSTG ch. 11, p. 102 | VERIFIED |
| Terrain | Seafloor "challenging"; Geelvinck Fracture Zone up to 800 m deep and crossing the search area; holidays come mostly from shadow and terrain avoidance (shadow = 68.8% of remaining Fugro holiday area) | OPS pp. 4, 88; App. D pdf 233, 246 | VERIFIED |
| SSS nadir | Backscatter ±~10° of nadir was not used for the GA "potential targets" analysis; one discounted nadir target turned out to be a wreck | OPS p. 52 (pdf 61) | VERIFIED |
| Total area searched | "more than 120,000 square kilometres" (OPS); total SSS+SAS coverage **121,502 km²** (Fugro Vol7); DT 103,211.5 km²; Fugro DT+AUV virgin 104,033 km²; Supporter/Harmony AUV 700 km²; SAS ≈16,769 km² (DERIVED). Interim: ≈38,000 km² (16 Apr 2015), ≈56,750 (17 Jul 2015), ≈75,850 (30 Nov 2015), ≈113,400 (22 Jul 2016), ≈115,640 (31 Aug 2016) | OPS pp. 4, 63, 65, 70-74, 76; App. D pdf 225, 227 | VERIFIED |
| Reconnaissance bathymetry | 278,650 km² (OPS) / 277,082 km² (Fugro); all MBES incl. transits 728,243 km² | OPS p. 45 (pdf 54); App. D pdf 250 | VERIFIED |
| 2016 FPR recommendation | A further ~**25,000 km²** between ~**32.5°S and 36°S** (within ~25 NM of the arc) | FPR pp. 3, 23 | VERIFIED |

---

## 4. 7th arc points and search-area boundaries

### 4a. ATSB 7th arc points (40,000 ft reference arc)

The ATSB reports (OPS, SA14, SA15, SDU16, FPR) **tabulate no arc coordinates**. They show the arc only in figures. The points below are
vertices of the ATSB's published GIS layer "7thArc_SingleLine". The service copyright is "ATSB. Satellite and aircraft
specialists". The caption says "The arc shown as a reference is positioned 40,000 feet above sea level." The layer has 200 vertices
from 45.0°N to 43.9°S. The ArcGIS organisation id was not independently tied to ATSB, so provenance is VERIFIED-by-attribution.
OPS p. 65 fn 25 confirms ATSB quotes latitudes "at the crossing of the ATSB reference 7th arc (40,000 ft)".

| lat | lon | great-circle angle from (0°N, 64.5°E), deg (DERIVED) |
|---|---|---|
| -32.1637 | 96.2629 | 43.966 |
| -33.1046 | 95.2607 | 43.960 |
| -34.0174 | 94.2124 | 43.954 |
| -34.9005 | 93.1172 | 43.949 |
| -35.7524 | 91.9750 | 43.944 |
| -36.5714 | 90.7854 | 43.940 |
| -37.3558 | 89.5484 | 43.935 |
| -38.1041 | 88.2644 | 43.931 |
| -38.8144 | 86.9337 | 43.928 |
| -39.4851 | 85.5572 | 43.925 |
| -40.1145 | 84.1358 | 43.922 |

All 26 vertices between 31°S and 41°S are in `search_facts.json`. The angle about (0°N, 64.5°E) drifts by ~0.04° across 32-40°S
(43.966 to 43.922), and the whole layer is not a circle about that point (the angle runs 43.91-44.98 over all vertices). This is
consistent with the arc being computed for the satellite's real (inclined) position. lead46's 43.96° fallback agrees to within 0.04°
in the 32-40°S band.

### 4b. Search-area definitions and boundaries

| Area | Definition | Source | Status |
|---|---|---|---|
| Aug 2014 priority area (RFT) | 60,450 km², arc latitudes −32.1 to −27.4, +30 NM / −20 NM across the arc, 650 km along the arc, 93 km wide | SA14 Table 2, p. 41 (pdf 46) | VERIFIED |
| Aug 2014 medium / wide | 240,000 km², −34.7 to −24.4, +60/−30 NM / 1,120,000 km², −39 to −16.4, ±100 NM | SA14 Table 2 | VERIFIED |
| Underwater Search Area 1 (Go Phoenix) | 32.8°S-35°S; −10 NM / +13 NM across the arc (bathymetry, Table 21); ≈14,000 km² | OPS pp. 63, 66 | VERIFIED |
| Underwater Search Area 2 (Fugro) | 35°S-38.7°S, extended to 38.9°S; ≈46,000 km²; −20 NM / +30 NM | OPS pp. 64, 67 | VERIFIED |
| 60,000 km² priority (Oct 2014) | 80% of the highest-probability paths: 33.5°S-38.3°S along the arc | OPS p. 65 | VERIFIED |
| **120,000 km² area** (agreed 16 Apr 2015) | Indicative area **32.5°S-39.1°S**, −20 NM / +30 NM; extended to **39.5°S** on 17 Jul 2015 (DST Group). Dec 2015 refinement to **36.1°S-39.5°S**, ±40 NM, covering 85-90% of the DSTG PDF. Aug 2016 onward: **±25 NM** of the arc across the whole area | OPS pp. 69-77 (pdf 78-86), Tables 23-26 | VERIFIED |
| Fig 73 area definitions | Red ISA to 27.5 NM NW and 25 NM SE; orange 23 NM NW and 17 NM SE; yellow 10 NM NW and 13 NM SE; purple 27.5-36 NM NW and 25-41 NM SE | OPS p. 95 | VERIFIED |
| FPR description | Indicative area 36°S-39.3°S searched to ~41 NM E and ~38 NM W; north of 36°S, widths ~12-17 NM E and ~10-21 NM W | FPR p. 14 | VERIFIED |
| CSIRO-preferred impact location | "around 35.6°S, 92.8°E"; lower-likelihood options near 35.2°S 91.9°E | OPS p. 113 (pdf 122), Debris drift section | VERIFIED (statement in OPS) |
| AUV west-of-arc extension | Within 25 NM west of the arc, 34.7°S-36.1°S (Dec 2016-Jan 2017) | OPS p. 77 | VERIFIED |

---

## 5. Discrepancies worth knowing

1. **Wreck count 2 vs 4**: four shipwrecks in total (OPS, Fugro, WAM). Two are 19th-century (IOS-001, IOS-002) and two are 20th-century fishing vessels (Mar and Oct 2016), with no published positions.
2. **IOS-001 date**: WAM says detected "On 19 May 2015", but ATSB and press reported it on 13 May 2015 (SECONDARY). The 19 May date is probably the Fugro press release that WAM cites.
3. **IOS-001 depth**: 3900 m (WAM) vs 3800 m (Fugro Vol7). **Extent**: 300 x 250 m (OPS p. 89), 350 x 250 m main concentration, 460 x 630 m overall (WAM).
4. **Classification of IOS-001**: ATSB lists it as a level-1 contact (OPS p. 90). A May 2015 press quote of P. Foley called it class 2 (SECONDARY, search snippet only).
5. **Go Phoenix area**: 32.8°S-35°S (OPS) vs 32.8°S-34.5°S (FPR p. 7).
6. **Coverage**: 98% single pass (OPS 2017) vs 97% (FPR 2016). LPD searched twice: 48% (OPS) vs 35% (FPR).
7. **ROV**: 39 areas (OPS) vs 33 dives (Phoenix) vs 30 dives (OPS p. 128, at an earlier point in time).
8. **OI 2025-26 area**: 7,571 km² surveyed (AAIB) is not the same as OI's cumulative ">140,000 km²" since 2018. The two figures count different things.

## 6. Not found / UNVERIFIED

- Positions and depths of shipwrecks #3 and #4.
- Pixel resolution (along-track and across-track, near and far range) of the Fugro 75 kHz deep-tow SSS and the AUV SSS. ATSB gives only the 2 m³ detection spec.
- Nominal deep-tow altitude (only "mostly <200 m", tests at 125-200 m, and holidays above 300 m are stated). Nominal ProSAS altitude.
- OI 2018 sensor specs (SAS model, frequency, resolution, swath, altitude) and OI 2018 coverage polygons.
- ATSB weekly updates after Aug 2016 and most 2015-16 weekly PDFs (Wayback throttled; 12 of 113 retrieved).

## Added by the lane lead after referee R1 (prior work and secondary pointers)
- ATSB 2017 Operational Search Fig 65 ("outline of all data collected by the AUV"): cited from the sibling lane
  mh370_search_theory_1213/s34_35_coverage/RESULT.md (not re-read here). SECONDARY for this lane.
- Lilani, mh370-open-search-map (CC BY 4.0, 30 Nov-4 Dec 2026): ATSB 2014-17 gap layer, AUV trace and all-coverage layer, sonar-inventory.md,
  terrain.md (Fugro Table 4.1: 568 km² of gaps after AUV infill). Cited per the orchestrator's prior-art review
  (mh370_rereview_1214/prior_art/novelty_claude_mh370.md); not re-read here. SECONDARY.
- Stone, L. D. et al. 2014, "Search for the wreckage of Air France Flight AF 447", Statistical Science 29(1), arXiv:1405.4720. Cited as
  search-theory prior work; not used numerically.
