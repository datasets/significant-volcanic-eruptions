"""Build data/eruptions.csv from NOAA NCEI's significant volcanic eruptions (archive/volcanoes.json).

One row per event. The API's camelCase fields become snake_case; "Total" fields (which add deaths and damage from
tsunamis and earthquakes the eruption caused) are kept beside the eruption-only figures.

    python3 scripts/build.py
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIELDS = [  # API field -> output column
    ("id", "id"), ("year", "year"), ("month", "month"), ("day", "day"), ("name", "volcano"), ("country", "country"),
    ("location", "location"), ("latitude", "latitude"), ("longitude", "longitude"), ("elevation", "elevation_m"),
    ("morphology", "volcano_type"), ("status", "volcano_status"), ("vei", "vei"), ("eruption", "eruption"),
    ("agent", "agent_codes"), ("deaths", "deaths"), ("deathsTotal", "deaths_total"),
    ("deathsAmountOrderTotal", "deaths_total_scale"), ("injuries", "injuries"), ("injuriesTotal", "injuries_total"),
    ("missing", "missing"), ("missingTotal", "missing_total"), ("housesDestroyed", "houses_destroyed"),
    ("housesDestroyedTotal", "houses_destroyed_total"), ("damageMillionsDollars", "damage_million_usd"),
    ("damageMillionsDollarsTotal", "damage_million_usd_total"), ("damageAmountOrderTotal", "damage_total_scale"),
    ("tsunamiEventId", "tsunami_event_id"), ("earthquakeEventId", "earthquake_event_id"),
    ("volcanoLocationNewNum", "gvp_volcano_number"),
]


def main():
    items = json.loads((ROOT / "archive" / "volcanoes.json").read_text())
    rows = []
    for it in items:
        row = {}
        for src, out in FIELDS:
            v = it.get(src, "")
            if isinstance(v, bool):
                v = "true" if v else "false"
            elif isinstance(v, str):
                v = v.strip()
            row[out] = v if v is not None else ""
        rows.append(row)
    rows.sort(key=lambda r: (r["year"], r["month"] or 0, r["day"] or 0, r["id"]))
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / "eruptions.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=[o for _, o in FIELDS], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(len(rows), "eruptions")


if __name__ == "__main__":
    main()
