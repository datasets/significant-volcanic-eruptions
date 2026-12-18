"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
TOT = "including those from tsunamis and earthquakes the eruption caused"
pkg = {
    "name": "significant-volcanic-eruptions",
    "title": "Significant Volcanic Eruptions since 4360 BC",
    "description": "Tambora's eruption in 1815 killed about 60,000 people, more than all the eruptions since 1950 put together (about 42,000). About 900 significant eruptions since 4360 BC, those that killed people, caused moderate damage (about $1 million or more), reached explosivity 6 or more, or set off a tsunami or earthquake, with date, volcano, location, explosivity, deaths, injuries and damage, from NOAA's National Centers for Environmental Information. Updated monthly.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "deadliest volcanic eruptions", "volcanic eruptions list", "volcano deaths by year", "significant volcanic eruptions database",
        "NOAA volcano data", "volcanic explosivity index VEI", "Tambora 1815", "Krakatau 1883", "eruptions since 1950",
        "volcano tsunami", "volcano damage", "eruptions by country",
    ],
    "licenses": [{"name": "US-PD", "title": "Public domain in the United States: a work of the US National Oceanic and Atmospheric Administration (17 U.S.C. 105); NCEI asks for citation",
                  "path": "https://www.law.cornell.edu/uscode/text/17/105"}],
    "sources": [
        {"title": "NOAA National Centers for Environmental Information (NCEI), Global Significant Volcanic Eruptions Database (doi:10.7289/V5JW8BSH)",
         "path": "https://www.ngdc.noaa.gov/hazel/view/hazards/volcano/event-search"},
        {"title": "NCEI hazard service API used", "path": "https://www.ngdc.noaa.gov/hazel/hazard-service/api/v1/volcanoes"},
    ],
    "upkeep": {"mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 400,
               "gate": {"resources": {"eruptions": {"key": "id", "minRows": 880, "maxKeyLoss": 0.01}}}},
    "resources": [{
        "path": "data/eruptions.csv", "name": "eruptions", "title": "Significant volcanic eruptions, one row per event",
        "mediatype": "text/csv", "encoding": "utf-8",
        "schema": {"fields": [
            F("id", "integer", "NCEI event id."),
            F("year", "integer", "Year (negative for BC)."), F("month", "integer", "Month, where known."), F("day", "integer", "Day, where known."),
            F("volcano", "string", "Volcano name as NCEI gives it."), F("country", "string", "Country or territory."),
            F("location", "string", "Region or island group."),
            F("latitude", "number", "Volcano latitude, decimal degrees."), F("longitude", "number", "Volcano longitude, decimal degrees."),
            F("elevation_m", "number", "Volcano elevation in metres."),
            F("volcano_type", "string", "Volcano type (for example Stratovolcano, Caldera, Shield)."),
            F("volcano_status", "string", "How the volcano's last eruption is dated (for example Historical, Holocene, Radiocarbon)."),
            F("vei", "integer", "Volcanic Explosivity Index, 0 (gentle) to 8 (largest); each step is about ten times more erupted material."),
            F("eruption", "boolean", "False for events that were not eruptions (for example a lahar or collapse without an eruption)."),
            F("agent_codes", "string", "What killed people, as NCEI codes: A avalanche, E electrical, F floods, G gas, I indirect (famine, disease), L lava, M mudflow (lahar), m secondary mudflow, P pyroclastic flow, S seismic, T tephra (ash), W waves (tsunami); several codes are joined with commas, and '?' means unknown."),
            F("deaths", "integer", "Deaths from the eruption itself."),
            F("deaths_total", "integer", f"Total deaths, {TOT}."),
            F("deaths_total_scale", "integer", "NCEI's order of magnitude of total deaths, given for most events with deaths and the only measure where no number is known: 0 none, 1 few (about 1-50), 2 some (51-100), 3 many (101-1,000), 4 very many (over 1,000)."),
            F("injuries", "integer", "Injuries from the eruption."), F("injuries_total", "integer", f"Total injuries, {TOT}."),
            F("missing", "integer", "People missing."), F("missing_total", "integer", f"Total people missing, {TOT}."),
            F("houses_destroyed", "integer", "Houses destroyed."), F("houses_destroyed_total", "integer", f"Total houses destroyed, {TOT}."),
            F("damage_million_usd", "number", "Damage in millions of US dollars of the time."),
            F("damage_million_usd_total", "number", f"Total damage in millions of US dollars of the time, {TOT}."),
            F("damage_total_scale", "integer", "NCEI's order of magnitude of total damage: 1 limited (under $1 million), 2 moderate ($1-5 million), 3 severe ($5-25 million), 4 extreme ($25 million or more)."),
            F("tsunami_event_id", "integer", "Linked NCEI tsunami event, if any."), F("earthquake_event_id", "integer", "Linked NCEI earthquake event, if any."),
            F("gvp_volcano_number", "integer", "Smithsonian Global Volcanism Program volcano number."),
        ], "primaryKey": ["id"]},
    }],
    "views": [{
        "name": "deaths-by-eruption",
        "title": "Tambora in 1815 killed about 60,000 people, more than all eruptions since 1950 combined",
        "description": "Total deaths from each significant eruption since 1500 that killed people, including deaths from tsunamis it caused, on a logarithmic scale. Since 1950 eruptions have killed about 42,000 people in all; the deadliest was Nevado del Ruiz in 1985 (23,000).",
        "resourceName": "eruptions",
        "specType": "plot",
        "spec": {
            "height": 380, "marginLeft": 60,
            "x": {"tickFormat": "d", "label": None, "domain": [1500, 2030]},
            "y": {"grid": True, "label": "Deaths (log scale)", "type": "log", "tickFormat": "~s"},
            "marks": [
                {"type": "dot", "x": "year", "y": "deaths_total", "fill": "#111827", "r": 2.5, "fillOpacity": 0.7,
                 "filter": [{"field": "year", "gte": 1500}, {"field": "deaths_total", "gte": 1}]},
                {"type": "text", "staticData": [{"x": 1815, "y": 60000, "label": "Tambora 1815"}], "x": "x", "y": "y", "text": "label", "dx": 6, "textAnchor": "start"},
                {"type": "text", "staticData": [{"x": 1883, "y": 36417, "label": "Krakatau 1883"}], "x": "x", "y": "y", "text": "label", "dx": 6, "textAnchor": "start"},
                {"type": "text", "staticData": [{"x": 1985, "y": 23080, "label": "Nevado del Ruiz 1985"}], "x": "x", "y": "y", "text": "label", "dx": -6, "textAnchor": "end"},
            ],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
