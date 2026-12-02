# NCZ Vulture Cluster

A dashboard of the vulture cluster follow-ups in the NCZ EarthRanger: what ground and air teams found when they
visited the clusters flagged by tracked vultures. It shows headline counts with monthly trends, a findings map, a
hotspot map, an Over time chart you set up on the form, cumulative totals, findings by partner, species, year and
cause of death, the latest reports, a summary of each report type, and the reports as a CSV download.

It replicates the Eye in the Sky (EITS) dashboard for NCZ's data, built only from ecoscope-platform (core) and
ecoscope-workflows-ext-custom tasks, so it runs in Ecoscope Desktop.

> No thumbnail yet: the only data this workflow runs on is NCZ's, a client site, and its outputs (exact
> carcass, poisoning and nest locations) are not used for catalog images or guide screenshots.

## What it does

1. **Fetches the follow-up reports** for the time range: the nine event types in the *Vulture Cluster Followup*
   category (carcass, vulture mortality, human activity, nest, roost, water-bathing point, feeding site,
   investigation and nothing found), with their details mapped to the form's readable titles.
2. **Classifies each report** into one *finding* (the map colours and chart categories):

   | Finding | Reports | Colour |
   |---|---|---|
   | Carcass | *Carcass (Found from Vulture Cluster)* | blue |
   | Poisoning | a carcass with *Signs of Poisoning = Yes*, a vulture mortality with *Cause of Death = Poisoning* or *Poisoned Bait Source Found = Yes*, or human activity with *Poisons found = Yes* | red |
   | Vulture mortality | *Mortality of Vulture* (not poisoning) | purple |
   | Human activity | *Vulture Human Activity Found* | amber |
   | Vulture site | nest, roost, water-bathing point, supplementary feeding site | green |
   | Investigation | *Vulture Cluster Investigation* | orange |
   | Nothing found | *Nothing Found* | grey |

   It also takes the **partner** from the report title's prefix (`GK-Carcass…` → `GK`; titles with no prefix are
   `Other`), the carcass **species**, the **cause of death**, the **number of vulture deaths** (*How many Vulture
   Deaths*, at least 1 per mortality report), the status and the notes.
3. **Builds the dashboard** (one view per group if *Group Data* is set).

Reports with no location count in every number but are left off the maps (the *Reports by type* table shows how
many).

## Outputs

One dashboard with 23 widgets, and a Files section:

| Widget | What it shows |
|---|---|
| At a glance | Latest report date, number of reports, still open, without a location, partners. |
| Cluster follow-ups, Carcasses found, Vulture deaths, Poisoning incidents, Human activity sites | Headline numbers. *Vulture deaths* counts birds, not reports. |
| Monthly follow-ups, carcasses, vulture deaths, poisoning, human activity | A small monthly chart under each headline number. |
| Findings map | Every located report, coloured by finding; hover a point for its details. |
| What the teams found | Share of each finding, with the total in the middle. |
| Over time | The chart set up in the form's *Over Time Chart* card (by default: follow-ups per month, stacked by finding). |
| Cumulative findings | Running total of each finding, month by month. |
| Findings and report types | Sunburst: findings in the middle, report types around them; click a slice to zoom in. |
| Follow-up hotspots | Reports counted in 10 km squares, coloured from yellow (1) to dark red (11 or more), with a legend. |
| Findings by partner | Reports per partner, stacked by finding. |
| Species at the findings | Per species: reports, carcasses, poisoned, unnatural deaths, latest date and share. |
| Cause of death | Causes recorded for carcasses and dead vultures. |
| Findings by year | Reports per finding per year, with totals. |
| Latest reports | The newest 200 reports (sortable, filterable, downloadable). |
| Reports by type | Per report type: count, first and latest date, still open, no location. |
| Files: vulture_followups….csv | Every classified report of the view, to open in Excel or QGIS. |

## Requirements

- An **EarthRanger** connection to the NCZ site (or another site with the same *Vulture Cluster Followup* event
  types and fields), with permission to read those events.

## 1. Load the workflow

In Ecoscope Desktop, add a new workflow template with this repository's URL and pick **NCZ Vulture Cluster** from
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
Optional. Leave empty for one dashboard. Add a **Category** row and pick **Partner**, **Finding**, **Report type** or
**Species** for one view per value, or a **Time** row (e.g. Year) for one view per period; the dashboard then gets a
drop-down to switch views. With Species, reports that record no species (nothing found, nests, roosts …) are the
*Not recorded* view.
*Spatial* groupers aren't supported by this workflow.

### Data Source
| Field | Description | Default |
|---|---|---|
| Data Source *(required)* | The EarthRanger connection to read the reports from. | none |

### Over Time Chart
Sets up the *Over time* chart. The defaults give follow-ups per month, stacked by finding, in the finding colours.

| Field | Description | Default |
|---|---|---|
| Metrics | What to count each period: Follow-ups, Carcasses, Vulture deaths, Poisoning incidents or Human activity sites. Add several only when Compares is *Metrics*. | Follow-ups |
| Time Interval | The length of each bar or point: Year, Month, Week, Day or Hour. | Month |
| Compares | *Metrics*: one colour per metric. *Category*: the one metric split by the Category below. *Time*: one colour per year (or month), laid over each other to compare them. | Category |
| Category | Used when Compares is Category: Finding, Partner, Report type or Species. | Finding |
| Period | Used when Compares is Time: Years or Months. The Time Interval must be smaller (e.g. Month to compare years). | Years |
| Chart Type | Bar or Line. | Bar |
| Bar Mode | For bars: Stacked or Grouped (side by side). | Stacked |
| Show value labels on bars | Numbers on each bar. | off |
| Line Shape, Line Style, Mark each data point | For lines. | Straight, Solid, on |
| Color Palette | *Finding colours* (the map's colours, in order: Carcass, Human activity, Investigation, Nothing found, Poisoning, Vulture mortality, Vulture site) or a named colour map. | Finding colours |
| Y-Axis Title | Optional label for the y axis. | empty |

## 3. Run it

A run over all of NCZ's follow-ups (January 2023 to November 2026, about 1,500 reports) took about 2 minutes in testing; one view per partner or per species over 18 months, just over a minute.

More detail: [docs/user-guide.html](docs/user-guide.html), [docs/technical-guide.html](docs/technical-guide.html),
[docs/troubleshooting.html](docs/troubleshooting.html).

## Developing

This workflow is made in EcoBench (design `ncz_vulture_cluster`). Compiling from EcoBench rewrites `spec.yaml`,
`metadata.yaml`, `pixi.toml` and `layout.json`; change those in EcoBench, not by hand.

```bash
# run a test case, with the NCZ connection's ECOSCOPE_WORKFLOWS__CONNECTIONS__EARTHRANGER__NCZ__* variables set
# (all four cases are local_only: they read NCZ, so CI skips them)
./dev/pytest-cli.sh ncz-vulture-cluster --case ncz --skip-setup
```
