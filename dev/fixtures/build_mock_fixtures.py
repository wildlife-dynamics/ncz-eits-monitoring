"""Build the synthetic mock-IO file for the `mock` test case.

    pixi run --manifest-path ecoscope-workflows-ncz-eits-monitoring-workflow/pixi.toml -e default \
        python dev/fixtures/build_mock_fixtures.py

Nothing here comes from EarthRanger or from any site's records. Writes, into dev/mock-io/:

- followups.example-return.parquet: made-up vulture cluster follow-up reports, January 2025 to
  November 2026, with their details already keyed by field title, as process_events_details
  returns them. A mock replaces a task, so get_events and process_events_details both hand back
  this file.

The reports sit around six made-up cluster areas in southern Kenya and northern Tanzania, so the
maps show hotspots and the Country grouper has two countries. A few reports have no location
(the data quality table counts them). Partners are made-up team names (North, South, River, Air)
in the report title, the way partners prefix their reports. Each report type gets the fields the
workflow reads (species, cause of death, signs of poisoning, snare line, vulture deaths, active
nest, notes); poisoning is rare but sometimes kills many vultures at once. Seeded, so a re-run
writes the same file; re-run this script rather than editing it.
"""

from __future__ import annotations

import random
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

import geopandas as gpd
import pandas as pd
from shapely.geometry import Point

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "dev" / "mock-io"
SEED = 20261229
START = datetime(2025, 1, 1, tzinfo=timezone.utc)
END = datetime(2026, 11, 30, 18, tzinfo=timezone.utc)

# Made-up cluster areas: (lon, lat, spread in degrees, weight).
AREAS = [
    (35.05, -1.45, 0.12, 30),
    (35.45, -1.75, 0.10, 18),
    (34.85, -2.25, 0.14, 22),
    (35.30, -2.65, 0.12, 12),
    (36.55, -2.45, 0.10, 10),
    (37.35, -3.05, 0.08, 8),
]
PARTNERS = [("NORTH", 34), ("SOUTH", 26), ("RIVER", 18), ("AIR", 14), ("", 8)]
# Event type, weight, report label used in the title.
TYPES = [
    ("carcass_from_vulture_cluster", 30, "Carcass"),
    ("vulture_nothing_found", 18, "Nothing found"),
    ("vulture_cluster_investigation_rep", 12, "Investigation"),
    ("vulture_mortality", 9, "Vulture mortality"),
    ("vulture_human_activity", 9, "Human activity"),
    ("vulture_nest", 8, "Nest"),
    ("vulture_roost", 6, "Roost"),
    ("vulture_bathing_point", 5, "Bathing point"),
    ("vulture_feeding_site", 3, "Feeding site"),
]
CARCASS_SPECIES = [
    ("Wildebeest", 26),
    ("Zebra", 18),
    ("Elephant", 10),
    ("Buffalo", 9),
    ("Giraffe", 7),
    ("Cattle", 12),
    ("Impala", 8),
    ("Hippo", 4),
    ("", 6),
]
VULTURE_SPECIES = [
    ("White-backed vulture", 60),
    ("Rüppell's vulture", 18),
    ("Lappet-faced vulture", 12),
    ("Hooded vulture", 6),
    ("White-headed vulture", 4),
]
KEYS = [
    "Species",
    "Cause of Death",
    "Signs of Poisoning at Carcass",
    "Snare Line",
    "How many Vulture Deaths",
    "Poisoned Bait Source Found",
    "Poisons found",
    "Active",
    "Carcass Notes",
    "Mortality of Vulture Notes",
    "General Notes",
    "Feeding Site Notes",
]


def _pick(rng: random.Random, options: list[tuple]) -> tuple:
    return rng.choices(options, weights=[o[1] for o in options])[0]


def _when(rng: random.Random) -> datetime:
    """A time in the period, busier in the dry months (June to October) and later on."""
    while True:
        when = START + timedelta(seconds=rng.uniform(0, (END - START).total_seconds()))
        dry = 1.6 if 6 <= when.month <= 10 else 1.0
        growth = 0.7 + 0.6 * (when - START) / (END - START)
        if rng.random() < dry * growth / 2.0:
            return when.replace(hour=rng.randint(4, 15), microsecond=0)


def _where(rng: random.Random) -> Point | None:
    if rng.random() < 0.03:
        return None
    lon, lat, spread, _ = rng.choices(AREAS, weights=[a[3] for a in AREAS])[0]
    return Point(round(rng.gauss(lon, spread), 5), round(rng.gauss(lat, spread), 5))


def _details(rng: random.Random, event_type: str) -> dict:
    d: dict = {}
    if event_type == "carcass_from_vulture_cluster":
        poisoned = rng.random() < 0.10
        snared = not poisoned and rng.random() < 0.12
        d["Species"] = _pick(rng, CARCASS_SPECIES)[0]
        d["Signs of Poisoning at Carcass"] = "Yes" if poisoned else "No"
        d["Snare Line"] = "Yes" if snared else "No"
        if rng.random() > 0.15:
            d["Cause of Death"] = "Unnatural" if (poisoned or snared or rng.random() < 0.25) else "Natural"
        d["Carcass Notes"] = rng.choice(
            [
                "Carcass mostly eaten, vultures feeding on arrival.",
                "Fresh carcass, about 40 vultures present.",
                "Old carcass, bones only.",
                "Carcass near a waterhole, hyena tracks around.",
                "",
            ]
        )
    elif event_type == "vulture_mortality":
        poisoned = rng.random() < 0.35
        d["Species"] = _pick(rng, VULTURE_SPECIES)[0]
        d["Cause of Death"] = (
            "Poisoning" if poisoned else rng.choice(["Unnatural", "Natural", "Natural", ""])
        )
        d["How many Vulture Deaths"] = str(rng.randint(4, 38) if poisoned else rng.randint(1, 3))
        d["Poisoned Bait Source Found"] = "Yes" if poisoned and rng.random() < 0.6 else "No"
        d["Mortality of Vulture Notes"] = rng.choice(
            [
                "Birds collected and sampled.",
                "Found under a power line.",
                "Several birds dead around a carcass.",
                "",
            ]
        )
    elif event_type == "vulture_human_activity":
        d["Poisons found"] = "Yes" if rng.random() < 0.12 else "No"
        d["Snare Line"] = "Yes" if rng.random() < 0.20 else "No"
        d["General Notes"] = rng.choice(
            ["Livestock herders nearby.", "Fresh footprints and a fire site.", "Charcoal burning.", ""]
        )
    elif event_type == "vulture_nest":
        d["Active"] = "Yes" if rng.random() < 0.6 else "No"
        d["Species"] = _pick(rng, VULTURE_SPECIES)[0]
        d["General Notes"] = rng.choice(["Adult on nest.", "Chick seen.", "Nest empty.", ""])
    elif event_type == "vulture_feeding_site":
        d["Feeding Site Notes"] = rng.choice(["Supplementary feeding site in use.", ""])
    elif event_type == "vulture_roost":
        d["General Notes"] = rng.choice(["Roost in use, about 20 birds.", "Roost trees along the river.", ""])
    elif event_type == "vulture_bathing_point":
        d["General Notes"] = rng.choice(["Birds bathing at a river pool.", "Bathing point at a dam.", ""])
    else:
        d["General Notes"] = rng.choice(
            ["Cluster checked on foot.", "Checked from the air.", "No sign of a carcass.", ""]
        )
    return {k: d.get(k) for k in KEYS}


def build_followups(rng: random.Random, n: int = 520) -> gpd.GeoDataFrame:
    rows = []
    for _ in range(n):
        event_type, _, label = _pick(rng, TYPES)
        partner = _pick(rng, PARTNERS)[0]
        when = _when(rng)
        age = (END - when).days
        state = "resolved" if age > 45 or rng.random() < 0.6 else rng.choice(["active", "new"])
        rows.append(
            {
                "id": str(uuid.UUID(int=rng.getrandbits(128), version=4)),
                "time": when,
                "event_type": event_type,
                "state": state,
                "title": f"{partner}-{label}" if partner else label,
                "event_details": _details(rng, event_type),
                "geometry": _where(rng),
            }
        )
    rows.sort(key=lambda r: r["time"])
    for serial, row in enumerate(rows, start=1001):
        row["serial_number"] = serial
    df = pd.DataFrame(rows)[
        ["id", "time", "event_type", "state", "serial_number", "title", "event_details", "geometry"]
    ]
    df["time"] = pd.to_datetime(df["time"], utc=True)
    return gpd.GeoDataFrame(df, geometry="geometry", crs="EPSG:4326")


def main() -> None:
    rng = random.Random(SEED)
    OUT.mkdir(parents=True, exist_ok=True)
    followups = build_followups(rng)
    followups.to_parquet(OUT / "followups.example-return.parquet")
    print(f"{len(followups)} reports -> {OUT / 'followups.example-return.parquet'}")
    print(followups["event_type"].value_counts().to_string())


if __name__ == "__main__":
    main()
