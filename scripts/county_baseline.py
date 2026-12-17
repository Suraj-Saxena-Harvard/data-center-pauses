"""Reproduces the county-based comparisons described in the methods note.

Usage:
  node scripts/county_centers.js > county_centers.json   (needs: npm i d3 topojson-client)
  python3 scripts/county_baseline.py
Reads story.json (operating sites, restrictions) and county_centers.json.
"""
import json, math
import numpy as np

S = json.load(open("story.json"))
C = json.load(open("county_centers.json"))
op = np.array(S["op"])

def hav(lat, lon, LAT, LON):
    p = math.pi / 180
    a = np.sin((LAT - lat) * p / 2) ** 2 + np.cos(lat * p) * np.cos(LAT * p) * np.sin((LON - lon) * p / 2) ** 2
    return 3958.8 * 2 * np.arcsin(np.sqrt(a))

d = np.array([hav(c["lat"], c["lon"], op[:, 0], op[:, 1]).min()
              for c in C if 24 < c["lat"] < 50 and -125 < c["lon"] < -66])
print("Typical county: median %.0f mi to nearest running data center; %.0f%% within 25 mi"
      % (np.median(d), 100 * (d < 25).mean()))
r26 = np.array([x["dop"] for x in S["rest"] if x["d"] >= "2026"])
print("2026 restrictions: median %.0f mi; %.0f%% within 25 mi" % (np.median(r26), 100 * (r26 < 25).mean()))
