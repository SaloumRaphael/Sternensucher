#!/usr/bin/env python3
"""Baut sternsucher.html aus app.template.html und den Katalogdaten von d3-celestial.

Aufruf: python3 build.py <pfad-zu-d3-celestial/data>
"""
import json, sys, pathlib

src = pathlib.Path(sys.argv[1])
here = pathlib.Path(__file__).parent
MAG_LIMIT = 5.0

stars = json.loads((src / "stars.6.json").read_text())["features"]
names = json.loads((src / "starnames.json").read_text())
cons = json.loads((src / "constellations.json").read_text())["features"]
lines = {f["id"]: f["geometry"]["coordinates"]
         for f in json.loads((src / "constellations.lines.json").read_text())["features"]}

stars = [s for s in stars if s["properties"]["mag"] <= MAG_LIMIT]
stars.sort(key=lambda s: s["properties"]["mag"])

flat, meta = [], {}
for i, s in enumerate(stars):
    lon, lat = s["geometry"]["coordinates"]
    try:
        bv = round(float(s["properties"]["bv"]), 1)
    except (TypeError, ValueError):
        bv = 0.6
    flat += [round(lon % 360, 2), round(lat, 2), round(s["properties"]["mag"], 1), bv]
    n = names.get(str(s["id"]))
    if n:
        desig = n.get("bayer") or n.get("flam") or ""
        if n.get("name") or desig:
            meta[i] = [n.get("name", ""), desig, n.get("c", "")]

con_out = []
for c in cons:
    p = c["properties"]
    lon, lat = c["geometry"]["coordinates"]
    segs = [[[round(x % 360, 2), round(y, 2)] for x, y in seg] for seg in lines.get(c["id"], [])]
    con_out.append([c["id"], p.get("de") or p["name"], round(lon % 360, 1), round(lat, 1), int(p.get("rank", 3)), segs])

data = json.dumps({"s": flat, "n": meta, "c": con_out}, ensure_ascii=False, separators=(",", ":"))
html = (here / "app.template.html").read_text().replace("/*DATA*/null", data)
out = here / "sternsucher.html"
out.write_text(html)
print(f"{len(stars)} Sterne, {len(con_out)} Sternbilder, {out.stat().st_size // 1024} KB -> {out}")
