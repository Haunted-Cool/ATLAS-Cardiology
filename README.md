# ATLAS Cardiology

[When tract centers miss longer trips to a listed cardiology office](manuscript.md) · v0.6

This study compares modeled distances from 57,466 populated census blocks and 984 tract centers to listed cardiology offices in nine California counties. It tests how changing the address list affects the results in San Joaquin County.

Independent, AI-assisted research by Manoj Pamidighantam. 26 December 2026. Research draft. The project is independent of UCI CardioStart. The manuscript and calculations have not undergone peer review.

## Reproduce the tables

Clone this repository or download and extract its ZIP. Run `python3 reproduce.py` from the project root using Python 3.9 or newer. No packages or network access are required. Use a writable copy because the script replaces the derived CSVs in results. It checks the SHA-256 of each input before starting. The saved run.txt records the author-review run. To regenerate that log use `python3 reproduce.py > results/run.txt`. An exception or assertion failure means the reproduction did not finish.

The script recalculates the block and tract comparisons from stored route distances. It checks the 8,600 San Joaquin origins across archives, including all baseline distances to within 0.000001 mile. It computes the county scenarios by finding origins within the cutoff of any included address on each network and comparing the complements to the stored table. All 18 aggregate fields for every scenario and cutoff must match. The manuscript map is reproduced from v0.5. This archive does not geocode addresses, construct road networks, regenerate the map, test actual travel or verify patient eligibility. Counts of input addresses and clinician IDs reflect the original run.

## Contents and interpretation

- manuscript.md and original-map.png form an editable manuscript. references.json contains linked references.
- inputs/blocks.csv.gz and centers.csv.gz are the saved distance tables from ATLAS-Cardiology-Validation-Code.zip. Use GEOID20 and tract as text to preserve leading zeros. POP20 is the 2020 block population. The block counts sum to pop20 in each tract. The household restriction subtracts group_quarters. The fields first and osm measure TIGER and OpenStreetMap miles. The respective origin links are snap and osm_snap, and the corresponding destination links are tiger_end and osm_end. Use tiger_omit635 and omit635 for the separate Coalinga test at both scales. Other exploratory columns are unused.
- inputs/sj_distances.csv.gz and scenarios.csv are from ATLAS-Cardiology-Scenarios.zip. In the first file, t and o identify networks, base is the original nearest distance, fixed is the minimum for the 472 unchanged keys, and the remaining suffixes identify variable addresses. Tract centers have zero weight to avoid double counting. The scenario field in the second file is eight characters of text.
- inputs/Oakdale-Cardiology-Verification-2026-12-26.csv records a public-source review. Its outreach column describes that public review alone. Separate December 22 outreach produced two nonresponses and one failed delivery by December 26. The public review did not change the original model. Its proposed inclusion labels describe hypothetical rosters. No email simulation enters the calculations. Directory entries can change over time.
- results/counties.csv and regional.csv give Tables 1 and 3. The field conflict counts residents in blocks classified differently by the two networks, regardless of their tract. Regional counts are population sums rather than averages of county rates. results/oakdale.csv gives Table 2. results/restrictions.csv and coalinga.csv give the additional analyses on page 6.
- provenance includes historical source metadata, the original source checksum list, links and run logs from the earlier work. The original raw roads, clinician files and geocoder output are not included. Historical checksums there refer to original files. The separate inputs.sha256 covers the supplied files.

## Address keys, in order

A 1 retains the address. A 0 omits it. The original list was 00001110. The county and regional sensitivity analyses are separate.

| Position | Key | Address |
| --- | --- | --- |
| 1 | A | 840 S Fairmont Ave, Lodi |
| 2 | B | 704 Mountain Ranch Rd, San Andreas |
| 3 | C | 999 S Fairmont Ave, Lodi |
| 4 | D | 7373 West Lane, Stockton |
| 5 | 198 | 1300 W Lodi Ave, Lodi |
| 6 | 209 | 1335 S Fairmont Ave, Lodi |
| 7 | 886 | 350 S Oak Ave, Oakdale |
| 8 | H | 1425 W H St, Oakdale |

The two Oakdale practice names at West H Street share one geographic key. In the four-row Oakdale comparison the first six bits stay on. The original 475 keys include the hospital. A figure of 2,666 is therefore a listing-based baseline. It does not assume that every site provides scheduled appointments. All scenario ranges describe selected inputs. No probability or clinical standard is implied.

## Data attribution

US Census Bureau, 2020 Census blocks, group quarters and tract population centers, and 2025 TIGER/Line roads. CMS Doctors and Clinicians national file, release recorded December 17, 2026. California OEHHA CalEnviroScreen 5.0. California road extract via Geofabrik, December 19, 2026. Road-derived databases include © OpenStreetMap contributors and are made available under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). See [OpenStreetMap attribution](https://www.openstreetmap.org/copyright).
