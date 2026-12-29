# NCZ EITS Monitoring

A dashboard of the vulture cluster follow-ups in the NCZ EarthRanger: what ground and air teams found when they
visited the clusters flagged by tracked vultures. It shows six headline cards with a monthly trendline and a
breakdown, a findings map beside the findings ranked by count, a trend chart you switch between measures (monthly or
cumulative), follow-ups per month by finding, a hotspot map, findings by partner, cause of death, species, a summary
of each report type, a data quality check, the latest reports, and the reports as a CSV download.

It replicates the Eye in the Sky (EITS) dashboard for NCZ's data, built only from ecoscope-platform (core) and
ecoscope-workflows-ext-custom tasks, so it runs in Ecoscope Desktop.

![Headline cards, findings map and what the teams found (made-up data)](resources/thumbnail.png)

*Made-up follow-up reports from the `mock` test case, not NCZ data: NCZ is a client site, so its outputs (exact
carcass, poisoning and nest locations) are not used for catalog images or screenshots.*

## What it does

1. **Fetches the follow-up reports** for the time range: the nine event types in the *Vulture Cluster Followup*
   category (carcass, vulture mortality, human activity, nest, roost, water-bathing point, feeding site,
   investigation and nothing found), with their details mapped to the form's readable titles.
2. **Classifies each report** into one *finding* (the map colours and chart categories):

   | Finding | Reports | Colour |
   |---|---|---|
   | Carcass | *Carcass (Found from Vulture Cluster)* | blue |
   | Poisoning | a carcass with *Signs of Poisoning = Yes*, a vulture mortality with *Cause of Death = Poisoning* or *Poisoned Bait Source Found = Yes*, or human activity with *Poisons found = Yes* | red |
   | Vulture mortality | *Mortality of Vulture* (not poisoning) | violet |
   | Human activity | *Vulture Human Activity Found* | yellow |
   | Vulture site | nest, roost, water-bathing point, supplementary feeding site | teal |
   | Investigation | *Vulture Cluster Investigation* | orange |
   | Nothing found | *Nothing Found* | grey |

   It also takes the **partner** from the report title's prefix (`GK-Carcass…` → `GK`; titles with no prefix are
   `Other`), the carcass **species**, the **cause of death**, the **number of vulture deaths** (*How many Vulture
   Deaths*, at least 1 per mortality report), the status and the notes.
3. **Builds the dashboard** (one view per group if *Group Data* is set).

Reports with no location count in every number but are left off the maps (the *Reports by type* table shows how
many).

## Outputs

One dashboard with 18 widgets, and a Files section:

| Widget | What it shows |
|---|---|
| At a glance | Latest report date, number of reports, still open, without a location, partners. |
| Cluster follow-ups, Carcasses found, Vulture deaths, Poisoning incidents, Human activity sites, Snares | Headline cards: the number for the period, a line of figures under it (e.g. *5 poisoned · 12 snared*), the change in the last full month, and a monthly trendline. *Vulture deaths* counts birds, not reports. |
| Findings map | Every located report, coloured by finding, on a light grey base map; hover a point for its details. |
| What the teams found | The findings ranked by number of reports, largest first, each in its map colour. |
| Trend | One measure at a time (all records, snares, carcasses, vulture deaths, poisoning), per month or as a running total. Carcasses split into poisoned, snared and other; vulture deaths into poisoned and other causes. |
| Over time | Follow-ups per month, stacked by finding. |
| Follow-up hotspots | Reports counted in grid squares, coloured from yellow (1) to dark red (11 or more), with a legend. |
| Findings by partner | Reports per partner, stacked by finding, the partner with the most reports at the top. |
| Cause of death | Causes recorded for carcasses and dead vultures. |
| Species at the findings | Per species: reports, carcasses, poisoned, unnatural deaths, latest date and share. |
| Reports by type | Per report type: count, first and latest date, still open, no location. |
| Data quality | Reports the other widgets may miss or misplace: no location, outside Africa, still open, carcasses with no species, deaths with no cause, titles with no partner prefix. |
| Latest reports | The newest 200 reports, each finding with its colour dot (sortable, filterable, downloadable). |
| Files: vulture_followups….csv | Every classified report of the view, to open in Excel or QGIS. |

## Requirements

- An **EarthRanger** connection to the NCZ site (or another site with the same *Vulture Cluster Followup* event
  types and fields), with permission to read those events.

## 1. Load the workflow

In Ecoscope Desktop, add a new workflow template with this repository's URL and pick **NCZ EITS Monitoring** from
the list.

## 2. Fill in the form

### Workflow Details
| Field | Description | Default |
|---|---|---|
| Workflow Name *(required)* | The dashboard's title. | none |
| Workflow Description | Shown under the title. | empty |

### Time Range
| Field | Description | Default |
|---|---|---|
| Since, Until *(required)* | The reports' dates (the time the report was made). | none |
| Timezone | Dates, the monthly chart and the tables use this timezone. | set by Ecoscope Desktop |

### Group Data
Optional. Leave empty for one dashboard. Add a **Category** row and pick **Partner**, **Finding**, **Report type**,
**Species** or **Country** for one view per value, or a **Time** row (e.g. Year) for one view per period; the dashboard then gets a
drop-down to switch views. With Species, reports that record no species (nothing found, nests, roosts …) are the
*Not recorded* view.
Or add a **Spatial** row for one view per area of the NCZ **ER All Project Areas** feature group (the only choice
offered). Reports without a location, or outside every area, aren't in those views; a report inside two
overlapping areas is in both.

### Data Source
| Field | Description | Default |
|---|---|---|
| Data Source *(required)* | The EarthRanger connection to read the reports from. | none |

### Base Map Layers *(advanced)*
The map tiles under both maps, bottom layer first. Default: a light grey base map (Esri World Light Gray Canvas), so
the finding colours stand out. Add a preset (Open Street Map, Roadmap, Satellite, Terrain, USGS Hillshade) or a
custom tile URL to change it.

### Grid Size *(advanced)*
| Field | Description | Default |
|---|---|---|
| Grid Cell Size | The size of the hotspot map's squares. *Auto-scale* picks one from the reports' extent; *Customize* sets it in metres. | Auto-scale |

## 3. Run it

A run over all of NCZ's follow-ups (January 2023 to November 2026, about 1,500 reports) took about 2 minutes in testing; one view per partner or per species over 18 months, just over a minute.

More detail: [docs/user-guide.html](docs/user-guide.html), [docs/technical-guide.html](docs/technical-guide.html),
[docs/troubleshooting.html](docs/troubleshooting.html).

## Developing

Edit `spec.yaml` (and `layout.json` for where the dashboard widgets sit), then recompile the package with
`./dev/recompile.sh --update`.

```bash
# offline run on made-up reports (no connection needed; CI runs this one)
./dev/pytest-cli.sh ncz-eits-monitoring --case mock --skip-setup

# run a live case, with the NCZ connection's ECOSCOPE_WORKFLOWS__CONNECTIONS__EARTHRANGER__NCZ__* variables set
# (the NCZ cases are local_only: they read NCZ, so CI skips them)
./dev/pytest-cli.sh ncz-eits-monitoring --case ncz --skip-setup
```

The `mock` case's reports (520 made-up follow-ups around six cluster areas in southern Kenya and northern
Tanzania, January 2025 to November 2026) are written by `dev/fixtures/build_mock_fixtures.py` into
`dev/mock-io/followups.example-return.parquet`. It is seeded: re-run the script rather than editing the file.
`resources/thumbnail.png` is the mock run's headline cards, findings map and findings bars.
