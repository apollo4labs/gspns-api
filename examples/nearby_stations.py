#!/usr/bin/env python3
"""Tutorial 2 — Find every station within a radius of a point.

Pure standard library. Run:  python3 nearby_stations.py
"""
import json
import math
import urllib.request

API_KEY = "4670f468049bbee2260"
BASE = "https://online.nsmart.rs"
# Central Novi Sad point (Uspenska / Pozorišni trg area)
LAT0, LON0 = 45.25518, 19.84197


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
    net = fetch_network()
    print(f"{'id':<8} {'name':<40} {'dist_km':>8}")
    print("-" * 60)
    for s in net["stations"]:
        c = s["coordinates"]
        lat, lon = float(c["latitude"]), float(c["longitude"])
        dist = haversine_km(LAT0, LON0, lat, lon)
        if dist <= radius_km:
            print(f"{s['id']:<8} {s['name']:<40} {dist:>7.2f}")


if __name__ == "__main__":
    main()
