# NCZ Vulture Cluster

A dashboard of vulture cluster follow-ups from the NCZ EarthRanger: what ground and air teams found when they visited clusters flagged by tracked vultures (carcasses, poisoning, vulture deaths, human activity, nests, roosts and bathing points), with headline counts, a findings map, a hotspot map, monthly trends, partner and species breakdowns, and the latest reports.

## What it does

| Step | What it does |
|---|---|
| **Workflow Details** | Add information that will help to differentiate this workflow from another. |
| **Time Range** | Choose the period of time to analyze. |
| **Timezone** | Utility function to return the TimezoneInfo object nested in the provided TimeRange in workflow specs |
| **Data Source** |  |
| **Group Data** |  |
| **Get Vulture Cluster Follow-ups** | Get events. |
| **Readable Report Details** | Extracts and processes event details for all events in the DataFrame, resolving enum values from the schema for each event type and mapping keys to titles. |
| **Local Time** | Converts the listed columns in the df to the timezone provided NOTE: Timezone naive timestamps are ignored Args:     df (AnyDataFrame): The input DataFrame.     timezone (str \| datetime.tzinfo \| TimezoneInfo): The timezone to convert to     columns (list[str]): List of columns to cast to string.     auto_detect (bool): If True, auto-detect all timezone-aware datetime columns,         ignoring the columns list. |
| **Classify Findings** | Apply a SQL query to a DataFrame using pandasql. |
| **Add Temporal Index** |  |
| **Split by Group** |  |
| **Finding Colours** | Add a column of RGBA tuples derived from a column of hex color strings. |
| **Headline Numbers** | Apply a SQL query to a DataFrame using pandasql. |
| **Follow-ups** |  |
| **Follow-ups Tile** | Create a single value widget with a single view. |
| **Merge Follow-ups Tile** | Merge widgets with the same `title` and `widget_type`. |
| **Carcasses** |  |
| **Carcasses Tile** | Create a single value widget with a single view. |
| **Merge Carcasses Tile** | Merge widgets with the same `title` and `widget_type`. |
| **Vulture Deaths** |  |
| **Vulture Deaths Tile** | Create a single value widget with a single view. |
| **Merge Vulture Deaths Tile** | Merge widgets with the same `title` and `widget_type`. |
| **Poisoning Incidents** |  |
| **Poisoning Tile** | Create a single value widget with a single view. |
| **Merge Poisoning Tile** | Merge widgets with the same `title` and `widget_type`. |
| **Human Activity Sites** |  |
| **Human Activity Tile** | Create a single value widget with a single view. |
| **Merge Human Activity Tile** | Merge widgets with the same `title` and `widget_type`. |
| **Mapped Reports** |  |
| **Base Map** |  |
| **Findings Layer** | Creates a scatterplot layer definition based on the provided configuration. |
| **Draw Findings Map** | Creates a map based on the provided layer definitions and configuration. |
| **Save Findings Map** | Persist text to a file or cloud storage object. |
| **Findings Map Widget** | Create a map widget with a single view. |
| **Merge Findings Map Widget** | Merge widgets with the same `title` and `widget_type`. |
| **Draw Findings Donut** | Draw a pie chart, or a donut chart when `donut_style.donut` is True. |
| **Save Findings Donut** | Persist text to a file or cloud storage object. |
| **Findings Donut Widget** | Create a plot widget with a single view. |
| **Merge Findings Donut Widget** | Merge widgets with the same `title` and `widget_type`. |
| **Draw Monthly Trend** | Generates a stacked time series bar chart from the provided params |
| **Save Monthly Trend** | Persist text to a file or cloud storage object. |
| **Monthly Trend Widget** | Create a plot widget with a single view. |
| **Merge Monthly Trend Widget** | Merge widgets with the same `title` and `widget_type`. |
| **Hotspot Layer** | Creates a hexagon layer definition based on the provided configuration. |
| **Hotspot View** | Centre the map on the extent of `gdf` at the zoom that fits it, with the given pitch and bearing. |
| **Pair Hotspot Layer and View** |  |
| **Draw Hotspot Map** | Creates a map based on the provided layer definitions and configuration. |
| **Save Hotspot Map** | Persist text to a file or cloud storage object. |
| **Hotspot Map Widget** | Create a map widget with a single view. |
| **Merge Hotspot Map Widget** | Merge widgets with the same `title` and `widget_type`. |
| **Draw Findings by Partner** | Draw a bar chart in one of four modes. |
| **Save Findings by Partner** | Persist text to a file or cloud storage object. |
| **Findings by Partner Widget** | Create a plot widget with a single view. |
| **Merge Findings by Partner Widget** | Merge widgets with the same `title` and `widget_type`. |
| **Carcass Species** | Apply a SQL query to a DataFrame using pandasql. |
| **Draw Carcass Species** | Generates a bar chart from the provided params |
| **Save Carcass Species** | Persist text to a file or cloud storage object. |
| **Carcass Species Widget** | Create a plot widget with a single view. |
| **Merge Carcass Species Widget** | Merge widgets with the same `title` and `widget_type`. |
| **Causes of Death** | Apply a SQL query to a DataFrame using pandasql. |
| **Cause Colours** | Add a column of RGBA tuples derived from a column of hex color strings. |
| **Draw Causes of Death** | Draw a pie chart, or a donut chart when `donut_style.donut` is True. |
| **Save Causes of Death** | Persist text to a file or cloud storage object. |
| **Causes of Death Widget** | Create a plot widget with a single view. |
| **Merge Causes of Death Widget** | Merge widgets with the same `title` and `widget_type`. |
| **Latest Reports** | Apply a SQL query to a DataFrame using pandasql. |
| **Draw Latest Reports** | Creates an HTML table of the provided dataframe. |
| **Save Latest Reports** | Persist text to a file or cloud storage object. |
| **Latest Reports Widget** | Create a table widget with a single view. |
| **Merge Latest Reports Widget** | Merge widgets with the same `title` and `widget_type`. |
| **Reports by Type** | Apply a SQL query to a DataFrame using pandasql. |
| **Draw Reports by Type** | Creates an HTML table of the provided dataframe. |
| **Save Reports by Type** | Persist text to a file or cloud storage object. |
| **Reports by Type Widget** | Create a table widget with a single view. |
| **Merge Reports by Type Widget** | Merge widgets with the same `title` and `widget_type`. |
| **Create Dashboard** |  |

## Requirements

- Access to a **EarthRanger** data source, set up as a connection

---

## 1. Load the Workflow

In the workflow runner, add a new template using this repository's URL. Once added, select
**NCZ Vulture Cluster** from the available templates list to load it.

---

## 2. Configure the Workflow

You'll be prompted to fill in the following parameters before running.

### Workflow Details

| Field | Description | Default |
|---|---|---|
| Workflow Name *(required)* |  | — |

### Time Range

| Field | Description | Default |
|---|---|---|
| Since *(required)* | The start time | — |
| Until *(required)* | The end time | — |
| Timezone |  | — |

### Data Source

| Field | Description | Default |
|---|---|---|
| Data source *(required)* | Select one of your configured data sources. | — |

---

## Developing

```bash
# recompile spec.yaml (first time: --install; after that: --update, which bumps VERSION.yaml)
./dev/recompile.sh --update

# run the test cases in test-cases.yaml
pixi run --manifest-path pixi.toml -e default bash dev/pytest-cli.sh ncz_vulture_cluster --all
```

Documentation: [docs/index.html](docs/index.html).
