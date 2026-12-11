# Fish Passage Barriers on State Highways: King and Pierce Counties

![Map of uncorrected WSDOT fish passage barriers](fish_passage_map.png)

Culverts that carry streams under highways can block salmon from reaching spawning and rearing habitat. Washington is under a federal court injunction to correct state highway culverts that block salmon, and WSDOT's Environmental Services Office tracks and prioritizes them. This project pulls WSDOT's live barrier data, locates every barrier on the state highway **Linear Referencing System (LRS)**, checks the records, and identifies the highest-priority barriers in King and Pierce counties.

## Key findings

- **363 uncorrected WSDOT barriers** (274 in King County, 89 in Pierce County). **192 (53%) are total barriers**, 0% passable.
- **Up to about 282 miles of potential habitat upstream**, measured at 269 sites. This total overcounts, because WSDOT measures each barrier's gain to the natural end of habitat, so stretches above two barriers on the same stream are counted twice.
- **39 barriers are on streams used by chinook salmon**, which are listed as threatened in Puget Sound.
- **The top priorities cluster in the lowland valleys, especially SR 167.** Four of the top 10 are on SR 167, including three on the Milwaukee Canal.

### Top 10 barriers by WDFW Priority Index

| Rank | Highway | Milepost | Stream | % passable | Habitat gain (miles) | Chinook |
|---|---|---|---|---|---|---|
| 1 | SR 167 | 10.65 | Milwaukee Canal | 33 | 10.16 | Yes |
| 2 | SR 167 | 8.05 | Milwaukee Canal | 67 | 14.99 | Yes |
| 3 | SR 167 | 16.12 | Mill Creek | 67 | 15.75 | Yes |
| 4 | SR 509 | 2.97 | Wapato Creek | Unknown | 11.50 | Yes |
| 5 | I-90 | 22.37 | East Fork Issaquah Creek | 33 | 2.38 | Yes |
| 6 | SR 509* | 24.42 | Miller Creek | 33 | 3.59 | No |
| 7 | I-90 | 13.83 | Lewis Creek | 0 | 2.70 | Yes |
| 8 | SR 161 | 35.01 | East Fork Hylebos Creek | 0 | 3.31 | No |
| 9 | SR 16 | 0.19 | McCormick Creek | 33 | 3.24 | Yes |
| 10 | SR 167 | 10.00 | Milwaukee Canal | 67 | 11.16 | No |

\*Miller Creek had no highway recorded in the source data. I identified SR 509 through linear referencing (106 feet from the highway).

## Linear referencing and QA/QC

WSDOT locates highway features by **route and milepost**. I downloaded the state route LRS with its measure (M) values, placed each barrier on its highway, and calculated its measure by interpolating along the route, the same logic as ArcGIS's Locate Features Along Routes.

- **Nearest-highway matching alone mislabeled culverts at interchanges** (for example, I-5 and I-405 in Tukwila, I-90 and SR 900 in Issaquah). Constraining each match to the barrier's recorded highway fixed all of them.
- **Result: 361 of 363 barriers placed, and 354 of 356 barriers with a recorded highway match WSDOT's record (99.4%).**
- **Filled missing highway names** for barriers recorded without one, including Miller Creek and Lost Fork Hamm Creek (both SR 509).
- **Found a consistent milepost equation on SR 509:** sign mileposts (SRMP) run about 4.8 miles behind the true distance along the route (ARM) for barriers in the Burien area, a sign of past realignment.
- **Flagged 2 records for the data steward:** both on North Fork Hamm Creek, 1,287 and 2,463 feet from their recorded highways, suggesting coordinate errors.


## Injunction status and remaining habitat

I joined WSDOT's **injunction barrier list** and **delivery plan** layers by site number to see which barriers the 2013 federal court injunction requires WSDOT to fix by 2030, and which are already in progress.

- **199 of the 363 uncorrected barriers are on the injunction list**; 164 are not legally required by 2030.
- Of those 199, **62 are in design and 20 are under construction contract**; 117 are not in either current delivery plan layer.
- **Habitat behind injunction barriers: 153.9 miles** using WSDOT's incremental (no-overlap) gain, versus 237.7 miles if each barrier's full upstream gain is summed. The simple sum overcounts by about 54%.
- **48.7 miles (about a third) sit behind injunction barriers not yet in design or construction.** The largest are Mill Creek (6.46 miles) and the Milwaukee Canal (4.50 miles) under SR 167, both chinook streams and both top-ranked by WDFW's Priority Index.

"Not yet scheduled" means not in the current delivery plan layers; it does not mean WSDOT has no plans for those sites.

## Data

- **WSDOT Uncorrected Fish Passage Barriers Statewide**, from WDFW's Fish Passage and Diversion Screening Inventory, pulled live from WSDOT's ArcGIS REST service on December 5, 2026. The dataset is updated quarterly.
- **WSDOT State Route Linear Referencing System (LRS)**, mainline routes with measures.
- Units confirmed in WSDOT metadata: habitat gain in meters (converted to miles here); Priority Index is WDFW's combined score.

## Tools

Python (GeoPandas, pandas, NumPy, Shapely, requests) · ArcGIS REST API · linear referencing · matplotlib · Git/GitHub

## Next steps

- Rebuild the workflow in ArcGIS Pro as a ModelBuilder model and ArcPy script tool
- Add the barriers to my [Puget Sound Hazards Web Map](https://shaerlimtiaco.github.io/puget-sound-web-map/)

## ArcGIS Pro version

I rebuilt this project in ArcGIS Pro to show the same analysis in an Esri workflow, with a geodatabase designed so bad values can't get in.

![Barriers by priority](arcgis-pro/map_priority.png)

**Geodatabase design** ([schema](arcgis-pro/barriers_schema.xml))
- Five coded value domains (correction status, passability, county, yes/no, yes/no/unknown), so fields only accept valid values
- A feature type subtype: culvert, dam, natural barrier or other
- Editor tracking and GlobalIDs, so every edit records who made it and when

![Correction status domain](arcgis-pro/domains.png)

**Data cleanup**, done with an ArcPy script ([notebook](arcgis-pro/))
- Converted review dates from text to real dates
- Converted injunction and chinook flags from -1/0 text to Yes/No
- Flagged 5 records with invalid passability values ("N/A" or blank) in a QA field instead of guessing

**Priority** calculated with Arcade: 117 barriers are **High** (on the court injunction but not yet scheduled), 82 are Medium and 164 are Standard. That matches the Python version of this project exactly.

**Script tool:** a Barrier Priority Report ([script](arcgis-pro/barrier_priority_report.py)) that lets anyone pick a county and export the top barriers to a CSV, with no code.

![Script tool](arcgis-pro/script_tool.png)

**ModelBuilder:** a model that selects High priority barriers and sums habitat gain by stream, so the analysis reruns with one click when the data changes. Mill Creek tops the named streams. "Unnamed" ranks first only because it groups many separate unnamed tributaries, so I treat it as a caveat, not a finding.

![ModelBuilder model](arcgis-pro/model.png)

**[Live ArcGIS Online dashboard](https://www.arcgis.com/apps/dashboards/105ff450d7454e05908d9d14a31361b2)** · *Built with ArcGIS Pro (Basic license level).*