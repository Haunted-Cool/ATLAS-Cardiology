# When tract centers miss longer trips to a listed cardiology office

A comparison of two road networks across nine counties in and around the San Joaquin Valley

Manoj Pamidighantam • ATLAS Research • 26 December 2026 • v0.6

### Abstract

**Question.** How often does a census tract’s population center fall within 15 modeled miles of a cardiology listing when some populated blocks in that tract lie farther away?

**Methods.** This exploratory analysis compared 57,466 populated blocks with 984 tract centers using Census TIGER/Line and OpenStreetMap roads. A block counted as missed when both networks placed it at least 15 miles from the nearest listing and both placed its tract center below 15 miles. The analysis also tested 256 address lists in San Joaquin County.

**Results.** Of 4,330,191 residents counted in 2020, 317,182 lived in blocks at or beyond 15 miles on both networks. Tract centers missed 20,968 of those residents (6.6%) in 922 blocks. The reverse pattern applied to 17,589 residents. Together, these groups contained 38,557 residents, even though their counts differed by only 3,379.

In San Joaquin County, all 174 tract centers fell below 15 miles on both networks. Across every address list tested, the same 107 blocks containing 2,666 residents remained at or beyond the cutoff. Up to 10 additional blocks crossed the cutoff as the list changed.

**Interpretation**

A tract center can hide longer modeled trips within its boundaries. Block-level comparisons help identify where to review local listings. Appointment availability, patient need and actual travel remain unknown.

Independent, AI-assisted manuscript for author review. No peer review or institutional sponsorship. UCI CardioStart was separate coursework.

## How the two geographic scales were compared

### Why examine blocks within a tract?

National research has compared counties with and without practicing cardiologists [1]. Within a county, the point chosen to represent residents can affect estimated distance, as can the quality of physician addresses [2, 3]. This analysis held the list of destinations fixed while changing the origin, then varied selected destinations in separate tests.

### Population and destinations

Each populated 2020 Census block contributed its resident count, including people in group quarters. The model assigned each resident first to the block’s internal point and then to the Census population center of the same tract [4]. These are two representations of the same population. The study used no individual patient records.

The December 17, 2026 CMS Doctors and Clinicians file supplied California listings with a primary specialty of cardiology, interventional cardiology, or advanced heart failure and transplant cardiology [5]. The study grouped records by first address line, city, state and five-digit ZIP. The original analysis reported that the Census geocoder matched 1,342 of 1,453 statewide keys. The model retained 475 keys covering 903 clinician identifiers inside the road window and within one mile of a connected TIGER road vertex. Routes could cross county lines.

### Road networks and assignment

The TIGER/Line model treated selected 2025 road segments as two-way links. The December 19, 2026 OpenStreetMap model used shared nodes, selected vehicle restrictions and one-way rules [4, 6]. Shortest paths ran from each origin toward the nearest listing, including straight connections at both ends. The two models share coordinates and may share road data.

| Classification | Block on both maps | Tract center on both maps |
| --- | --- | --- |
| Missed by center | ≥15 miles | <15 miles |
| Reverse | <15 miles | ≥15 miles |
| Far at both scales | ≥15 miles | ≥15 miles |

The rule uses unrounded distances. A disagreement between networks at either scale excludes the block from both discrepancy counts. The count of distant blocks alone uses only the block distances.

The 15-mile threshold came from an earlier environmental screening pilot [7]. The comparison of geographic scales was exploratory. The cutoff has no clinical or regulatory meaning.

## Where tract centers miss longer distances

Both networks placed 7.3% of residents at least 15 miles from the nearest listing. Each county had a population-weighted mean below 15 miles on both networks, yet all nine counties contained blocks that the tract-center measure missed.

**Table 1    /    Residents by county and direction of discrepancy at 15 miles**

| County | Population | Block far | Missed | Reverse | Tracts |
| --- | --- | --- | --- | --- | --- |
| Fresno | 1008654 | 73681 | 4041 | 8431 | 6 |
| Kern | 909235 | 132461 | 2142 | 4096 | 12 |
| Kings | 152486 | 30999 | 969 | 1397 | 4 |
| Madera | 156255 | 43410 | 1221 | 805 | 2 |
| Mariposa | 17131 | 6098 | 1948 | 0 | 4 |
| Merced | 281202 | 11101 | 1800 | 1396 | 6 |
| San Joaquin | 779233 | 2666 | 2666 | 0 | 6 |
| Stanislaus | 552878 | 1133 | 1133 | 0 | 6 |
| Tulare | 473117 | 15633 | 5048 | 1464 | 11 |
| Region | 4330191 | 317182 | 20968 | 17589 | 57 |

Block far counts residents in blocks at least 15 miles away on both networks. Missed is the subset whose tract center fell below the cutoff on both. Reverse counts residents with the opposite pattern. Tracts counts distinct tracts containing at least one missed block.

### Why the direction matters

Tulare County had the largest missed population (5,048). In Fresno County, the reverse pattern was more common. The tract center placed 8,431 residents beyond the cutoff even though their block fell below it on both networks. The opposite happened for 4,041 residents.

**38,557 residents fell into the two discrepancy groups**

Subtracting the reverse group from the missed group leaves a difference of 3,379. That difference hides how many residents were in either group. The two networks also disagreed on the block classification for 9,947 residents, excluded from both groups.

## A closer look at two tracts near Linden

The population-weighted distance to a listing averaged 3.02 miles on TIGER and 3.03 miles on OpenStreetMap. All 174 tract centers fell below 15 miles on both networks. Yet 107 of the county’s 8,426 populated blocks reached that cutoff on both.

![San Joaquin County blocks by modeled distance](original-map.png)

Each point represents a populated census block. Green dots reach 15 miles on both maps, orange triangles on one, and gray dots on neither. The shading marks tracts 47.04 and 48.00.

**1,582 of 2,666 residents** in the county’s flagged blocks lived in those two tracts. Together, the tracts accounted for 59.3% of the flagged population.

The two tracts contained 10,522 residents overall. Both maps placed 67 blocks at or beyond 15 miles. The tracts extend past Linden, so these figures cover parts of the surrounding area.

### Testing the address list

The county analysis held 472 listings fixed. It tested every combination of three original addresses and five additional candidates at four distance cutoffs. The eight addresses came from a targeted review of the original list and public records. Each combination is a scenario with no assigned probability.

Adding all five candidates shortened the distance by at least one mile on both networks for 5,592 residents. The same 107 blocks still crossed the 15-mile cutoff. A shorter modeled trip can leave a block on the same side of a threshold.

Map reproduced from the original ATLAS analysis. Sources include the 2020 Census, CMS listings, TIGER/Line and © OpenStreetMap contributors [4–6]. Points have equal visual weight regardless of population.

## What depends on the two Oakdale addresses?

The original list included Oak Valley Hospital at 350 S Oak Avenue. The expanded list added 1425 W H Street. Two practice names at West H Street represent a single modeled destination. Table 2 holds the other six variable addresses in the model to isolate the Oakdale comparison.

**Table 2    /    San Joaquin County at or beyond 15 miles on both networks**

| Oakdale sites included | Residents | Blocks | Two tracts¹ | Blocks¹ |
| --- | --- | --- | --- | --- |
| Both | 2666 | 107 | 1582 | 67 |
| Hospital only | 2666 | 107 | 1582 | 67 |
| West H Street only | 2666 | 107 | 1582 | 67 |
| Neither | 2849 | 114 | 1707 | 72 |

¹ Residents and populated blocks in tracts 47.04 and 48.00 combined. The same 174 tract centers fell below 15 miles on both networks in all four cases.

Omitting both addresses added 183 residents across seven blocks. Five of those blocks, containing 125 residents, were in tract 48.00. Either Oakdale address alone kept the county total at 2,666.

### What the public records establish

**1425 W H Street.** The Health Partners directory reviewed on December 26 lists Stanislaus Cardiology at this address [8]. Valley Heart Associates lists Modesto and Turlock on its own website [9]. The West H Street listing remains plausible for Stanislaus. Neither practice’s current in-person schedule in Oakdale was verified.

**350 S Oak Avenue.** Hospital materials discuss cardiology coverage [10]. They do not establish where a new adult referral would go for a scheduled, in-person consultation. At the review cutoff, no office had confirmed new referral intake at either address. Of three December 22 emails, one bounced and two received no reply by December 26. All three referral statuses remain unknown.

**Across all 256 lists**

The county total took four values. Starting at 2,666, omitting 1300 W Lodi Avenue added 72 residents, omitting both Oakdale addresses added 183, and combining both changes raised the total to 2,921. These counts describe the tested lists only.

## How much depends on the assumptions?

**Table 3    /    Regional residents by distance cutoff, original address list**

| Cutoff | Block far | Missed | Reverse | Maps disagree¹ |
| --- | --- | --- | --- | --- |
| 10 miles | 600428 | 41988 | 26359 | 10387 |
| 15 miles | 317182 | 20968 | 17589 | 9947 |
| 20 miles | 179637 | 18249 | 6272 | 5346 |
| 30 miles | 63494 | 8416 | 11754 | 26604 |

¹ Residents whose block reached the cutoff on one network only. Each row uses the full regional population of 4,330,191. The discrepancy columns require agreement on both scales.

At 30 miles, the reverse group was larger than the missed group. The direction and size of the difference therefore depend on the threshold. A single cutoff cannot summarize the full distance distribution.

### Population and road connections

Excluding residents of group quarters left 20,487 missed residents among 4,225,268 people in households. A separate test kept only blocks for which every straight connection to a road, at both ends of both routes and on both networks, was at most half a mile. This left 15,737 missed residents among 4,247,144. That restriction may exclude remote communities.

### A separate test in Coalinga

The original list included a state hospital at 24511 W Jayne Avenue. Its secure setting raises uncertainty about routine public referrals [11]. Omitting this listing at both geographic scales increased the regional population at or beyond 15 miles from 317,182 to 351,449. The missed group fell from 20,968 to 19,863. A block can leave the missed group if its tract center also crosses the threshold.

**What the analysis can support**

Block-level screening identified distance differences within tracts under multiple address assumptions. The model joins 2020 populations to later roads and listings. Block points can be far from homes, and straight connections can cross barriers. Missing offices, road coverage, eligibility, capacity, transit and scheduling all limit what distance alone can say about care.

## Sources and reproducibility

The accompanying archive recalculates the tables from saved distances. It checks all 57,466 block records against their tract totals and compares 18 measures in each of 1,024 scenario rows. These checks do not rerun address matching or rebuild the road networks. The map is retained from the original analysis.

### Research disclosure

This independent ATLAS study used ChatGPT to generate analysis code, exhibits and manuscript text. The results have not undergone peer review. No university oversight or endorsement is implied. The December 26 review used public records. Simulated responses contributed no evidence, and nonresponse did not determine which addresses entered the original analysis.

**Linked references    /    Select a title or dataset**

1. Kim et al. (2024) • JACC — [Geographic Disparities in Access to Cardiologists in the United States](https://doi.org/10.1016/j.jacc.2024.04.054)

2. Apparicio et al. (2017) • International Journal of Health Geographics — [Measuring spatial access to urban health services, distance types and aggregation error](https://doi.org/10.1186/s12942-017-0105-9)

3. McLafferty et al. (2012) • Spatial and Spatio-temporal Epidemiology — [Geocoding error in physician location data and its implications for spatial analysis](https://doi.org/10.1016/j.sste.2012.02.004)

4. US Census Bureau — [2020 blocks](https://www.census.gov/geographies/mapping-files/2020/geo/tiger-line-file.html) · [Tract population centers](https://www.census.gov/geographies/reference-files/2020/geo/2020-centers-population.html) · [2025 roads](https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.2025.html) · [Group quarters, table P5](https://data.census.gov/table/DECENNIALPL2020.P5)

5. Centers for Medicare & Medicaid Services — [Doctors and Clinicians national file, December 17, 2026 snapshot](https://data.cms.gov/provider-data/dataset/mj5m-pzi6)

6. OpenStreetMap contributors via Geofabrik — [California extract, December 19, 2026](https://download.geofabrik.de/north-america/us/california/) · [Attribution](https://www.openstreetmap.org/copyright) · [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/)

7. California Office of Environmental Health Hazard Assessment — [CalEnviroScreen 5.0, earlier pilot and tract selection](https://oehha.ca.gov/calenviroscreen/report/calenviroscreen-50)

8. Health Partners of Northern California — [Provider directory, Oakdale cardiology, p. 83 in the December 26 review](https://healthpartnersnca.org/wp-content/uploads/2026/03/SCPH-Network-Directory.pdf#page=83)

9. Valley Heart Associates Medical Group — [Published office locations](https://vhamg.com/locations/)

10. Oak Valley Hospital District — [March 5, 2026 board packet, February meeting minutes, p. 11](https://oakvalleyhospital.com/wp-content/uploads/2026/03/03.05.2026-District-Board-Packet.pdf#page=11)

11. California Department of State Hospitals — [Coalinga facility profile](https://www.dsh.ca.gov/coalinga/) · [Contact and location](https://www.dsh.ca.gov/Coalinga/Contact_Info.html)

Links to live directories and data portals may change. The archive records the input versions and the eight addresses varied in the county analysis.

© OpenStreetMap contributors. Road-derived data are available under ODbL 1.0.
