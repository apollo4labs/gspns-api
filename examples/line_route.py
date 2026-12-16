#!/usr/bin/env python3
"""Tutorial 3 — Dump a bus line's full route as GeoJSON (from the network endpoint).

Run:  python3 line_route.py 7A
Then drag the output file into https://geojson.io to see the route on a map.
"""
import json
import sys
import urllib.request

API_KEY = "4670f468049bbee2260"
BASE = "https://online.nsmart.rs"


def fetch_network():
    req = urllib.request.Request(f"{BASE}/publicapi/v1/networkextended.php",
                                 headers={"X-Api-Authentication": API_KEY})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_line_route(line: str) -> dict:
    net = fetch_network()
    stations = {s["id"]: s for s in net["stations"]}
    matches = [l for l in net["lines"] if l.get("line_number_for_display") == line]
    if not matches:
        raise SystemExit(f"No line with display number {line}")
    l = matches[0]
    coords = []
    for sid in l["all_stations"]:
        s = stations[int(sid)]
        c = s["coordinates"]
        coords.append([float(c["longitude"]), float(c["latitude"])])
    return {
        "type": "Feature",
        "properties": {"line": l["line_number"], "title": l["line_title"]},
        "geometry": {"type": "LineString", "coordinates": coords},
    }


if __name__ == "__main__":
    line = sys.argv[1] if len(sys.argv) > 1 else "7A"
    route = get_line_route(line)
    out = f"line_{line}.geojson"
    with open(out, "w") as f:
        json.dump(route, f, ensure_ascii=False, indent=2)
    print(f"Saved {len(route['geometry']['coordinates'])} stops → {out}")
