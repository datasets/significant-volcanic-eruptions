"""Download NOAA NCEI's Global Significant Volcanic Eruptions database from its hazard service API into archive/.

Saves archive/volcanoes.json (all pages joined, sorted by id). Fails loudly if the item count differs from
the API's totalItems.

    python3 scripts/fetch.py
"""
import json, pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://www.ngdc.noaa.gov/hazel/hazard-service/api/v1/volcanoes?page={}"


def get(page):
    req = urllib.request.Request(API.format(page), headers={"User-Agent": "datahub.io data bot"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def main():
    first = get(1)
    items = list(first["items"])
    for p in range(2, first["totalPages"] + 1):
        items += get(p)["items"]
    if len(items) != first["totalItems"] or len(items) < 850:
        raise SystemExit(f"got {len(items)} of {first['totalItems']}")
    items.sort(key=lambda x: x["id"])
    (ROOT / "archive" / "volcanoes.json").write_text(json.dumps(items, indent=1, sort_keys=True) + "\n")
    print("fetched", len(items), "eruptions")


if __name__ == "__main__":
    main()
