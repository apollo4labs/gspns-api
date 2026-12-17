# 📚 GSPNS API — Tutorial

*How to use the reverse-engineered GSPNS (Novi Sad) public transport API, step by step.*

![OpenAPI](https://img.shields.io/badge/OpenAPI-3.0.3-6BA81E)

> ⚠️ **API changed (Dec 2026):** the old realtime endpoint
> `/publicapi/v1/announcement/announcement.php` now returns `403 Forbidden`,
> and the `rest_options/*` endpoints (except `android_login.php`) return
> `404`. The **static network** endpoint still works:
> `GET /publicapi/v1/networkextended.php` (no parameters). The NSmart app
> now uses a new unified endpoint `/publicapi/v3/api.php`
> (see `openapi.yaml`).

---

## Table of contents

1. [Before you start](#1-before-you-start)
2. [The data model](#2-the-data-model)
3. [Tutorial 1 — Your first request (curl)](#3-tutorial-1--your-first-request-curl)
4. [Tutorial 2 — Find stations near you (Python)](#4-tutorial-2--find-stations-near-you-python)
5. [Tutorial 3 — Build a line & station map (Python)](#5-tutorial-3--build-a-line--station-map-python)
6. [Tutorial 4 — JavaScript / Node.js](#6-tutorial-4--javascript--nodejs)
7. [Error handling & gotchas](#7-error-handling--gotchas)
8. [Mini project ideas](#8-mini-project-ideas)

---

## 1. Before you start

All you need is `curl` — or any HTTP client. No API key registration, no OAuth,
**no sign-up**. There is exactly one header that every request must carry:

```
X-Api-Authentication: 4670f468049bbee2260
```

**Base URL:** `https://online.nsmart.rs`

> It's static and shipped inside the public NSmart Android app, so treat it like a
> public identifier, not a secret. And because it's public, please *be polite*: a few
> requests per minute is plenty for learning.

---

## 2. The data model

The whole network is available from the network endpoint as one JSON document:

```
{
  "cities":   [ { id, name, default_station, stations[], pairs[], ... } ],
  "stations": [ { id, name, coordinates: {latitude, longitude} } ],
  "lines":    [ { id, line_number, line_title, all_stations[] } ]
}
```

**Key IDs you'll want to remember:**

| Thing | Value |
|---|---|
| Novi Sad city | `72` |
| Novi Sad default station | `7` |
| "Narodnog fronta-Šekspirova" station | `6532` |
| A line code (display form) | `7A` |

---

## 3. Tutorial 1 — Your first request (curl)

Open a terminal and run (no parameters — the server rejects query parameters with 403):

```bash
curl -s 'https://online.nsmart.rs/publicapi/v1/networkextended.php' \
  -H 'X-Api-Authentication: 4670f468049bbee2260' \
  | python3 -m json.tool > /tmp/network.json
```

You'll get the full network: cities, stations (with coordinates) and lines.

✅ **You just got the static transport network.** ⚠️ The old realtime endpoint
(`/publicapi/v1/announcement/announcement.php`) is dead (403) — live vehicle
positions and ETAs are no longer available from this API.

---

## 4. Tutorial 2 — Find stations near you (Python)

Let's find all stations within a radius of a given GPS point. No third-party
packages — just the standard library.

```python
#!/usr/bin/env python3
"""Find every station within `radius_km` of a point."""
import json
import math
import urllib.request

API_KEY = "4670f468049bbee2260"
BASE = "https://online.nsmart.rs"


def fetch_network():
    req = urllib.request.Request(f"{BASE}/publicapi/v1/networkextended.php",
                                 headers={"X-Api-Authentication": API_KEY})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def haversine_km(lat1, lon1, lat2, lon2):
    R = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(a))


def main():
    radius_km = 2.0
    lat0, lon0 = 45.25518, 19.84197  # Novi Sad center
    net = fetch_network()
    stations = net["stations"]

    print(f"{'id':<8} {'name':<40} {'dist_km':>8}")
    print("-" * 60)
    for s in stations:
        c = s["coordinates"]
        lat, lon = float(c["latitude"]), float(c["longitude"])
        dist = haversine_km(lat0, lon0, lat, lon)
        if dist <= radius_km:
            print(f"{s['id']:<8} {s['name']:<40} {dist:>7.2f}")


if __name__ == "__main__":
    main()
```

Save as `nearby_stations.py` and run:

```bash
python3 nearby_stations.py
```

---

## 5. Tutorial 3 — Build a line & station map (Python)

The network endpoint includes line data: each line has its ordered station IDs
(`all_stations[]`) and a title. Combine with the station list to build a
GeoJSON LineString per line.

```python
#!/usr/bin/env python3
"""Dump a line's full route (station order + coordinates) as GeoJSON."""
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
```

Run it, then drop the file into [geojson.io](https://geojson.io) — you'll see the
line drawn across Novi Sad. 🗺️

---

## 6. Tutorial 4 — JavaScript / Node.js

Same thing in Node.js (18+, global `fetch`):

```javascript
const API_KEY = "4670f468049bbee2260";
const BASE = "https://online.nsmart.rs";

async function getNetwork() {
  const res = await fetch(`${BASE}/publicapi/v1/networkextended.php`, {
    headers: { "X-Api-Authentication": API_KEY },
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

const net = await getNetwork();
console.log(`cities: ${net.cities.length}, stations: ${net.stations.length}, lines: ${net.lines.length}`);
```

Or in the browser:

```javascript
fetch("https://online.nsmart.rs/publicapi/v1/networkextended.php", {
  headers: { "X-Api-Authentication": "4670f468049bbee2260" }
})
  .then(r => r.json())
  .then(net => console.log(`cities: ${net.cities.length}, stations: ${net.stations.length}, lines: ${net.lines.length}`));
```

> ⚠️ **Browser CORS note:** if you test from `file://` or a random origin and get a CORS
> error, serve your page from a local server (`python3 -m http.server`) or proxy the API
> from a tiny backend — that also keeps your key out of public client code.

---

## 7. Error handling & gotchas

| Situation | What you get |
|---|---|
| Missing `action` on `rest_options/*` dispatchers | Plain text `POTREBAN JE PARAMETAR ACTION` (`android_login.php`) |
| Missing `ACTION` on `/api/api.php` | Plain text `ERROR_MISSING_PARAMETERS` |
| Registration (`action=register`) | `{"success":false,"msg":"SIGNUP_FORM_NOT_CONFIGURED"}` |
| `GET /publicapi/v1/networkextended.php?action=...` | HTTP 403 |
| `GET /publicapi/v1/announcement/announcement.php?…` | HTTP 403 (endpoint removed) |
| Other `rest_options/*` (e.g. `android_allsecure.php`) | HTTP 404 with body `[]` |
| Huge network payload | ⚠️ Server may **corrupt/truncate** mid-stream — retry until JSON parses |

**Golden rules:**

1. Wrap every parse in try/catch and **retry** `networkextended.php` on failure — the
   official app does exactly this.
2. Always cast coordinates: `float(lat)` — they arrive as **strings**.
3. Don't hammer the API. It's undocumented and shared — a request every few seconds is
   plenty for a course project.

---

## 8. Mini project ideas

Got the basics down? Try one of these for your course:

* 🗺️ **Station display** — a web page that shows stations near a point (from the
  network payload's `stations[]` with coordinates).
* 🚌 **Line explorer** — pick a line, render its full route from the line's
  `all_stations[]` + station coordinates.
* 📍 **Route distance study** — for a line, compute the distance between
  consecutive stops.
* 📱 **Companion app** — GTFS-style route data (see the
  [jqueguiner/gtfs](https://github.com/jqueguiner/gtfs) catalog for Serbia) merged
  with the static network gives you a complete journey planner.

---

*Happy hacking! If you build something cool, open an issue or PR — we'd love
to link to it.* 🚀
