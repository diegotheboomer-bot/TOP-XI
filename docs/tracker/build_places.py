# Builds places.json from an OpenStreetMap Overpass export (ov.json) of restaurants, cafés and bars
# between Continente (Av. Miguel Bombarda) and Praia da Rocha. Chains and the Continente food court are left out.
import json, math, re
ov = json.load(open("ov.json"))["elements"]
nom = {str(p["osm_id"]): p for p in json.load(open("pois.json"))}
CONT = (37.13381, -8.54450)  # Continente: its food court and anything north of it are left out
CHAINS = {"o seu bitoque", "vitaminas", "sopas & companhia", "burger ranch", "mcdonald's", "telepizza", "pizza hut",
          "häagen-dazs", "haagen daz", "nosoloágua portimão", "nosoloágua beach bar", "nosolo italia - marina de portimão",
          "h3", "joshua's shoarma grill", "mundo do café"}
def area(la, lo):
    if la <= 37.1215:
        if lo < -8.5465: return "Três Castelos & Vau"
        return "Rocha · west" if lo < -8.5415 else "Rocha · centre" if lo < -8.536 else "Rocha · east"
    return "V6 · Rua do Luar" if lo <= -8.541 else "Av. 25 de Abril"
ORDER = ["V6 · Rua do Luar", "Av. 25 de Abril", "Três Castelos & Vau", "Rocha · west", "Rocha · centre", "Rocha · east"]
out, seen = [], set()
for e in ov:
    t = e["tags"]; name = (t.get("name") or "").strip()
    la = e.get("lat") or e["center"]["lat"]; lo = e.get("lon") or e["center"]["lon"]
    if not name or name.lower() in CHAINS or "brand" in t and name != "San Martino": continue
    if la > CONT[0] - 0.0004 or math.hypot((la - CONT[0]) * 111000, (lo - CONT[1]) * 88700) < 80: continue
    if lo > -8.527 and la > 37.12: continue  # across the river
    key = re.sub(r"\W", "", name.lower())
    if key in seen: continue
    seen.add(key)
    n = nom.get(str(e["id"]), {}).get("address", {})
    street = t.get("addr:street") or n.get("road") or ""
    out.append({"name": name, "type": t.get("amenity"), "street": street if len(street) < 40 else "", "area": area(la, lo), "lat": round(la, 6), "lon": round(lo, 6)})
out.sort(key=lambda p: (ORDER.index(p["area"]), p["lon"] if p["area"] not in ("V6 · Rua do Luar", "Av. 25 de Abril") else -p["lat"]))
lats = [p["lat"] for p in out]; lons = [p["lon"] for p in out]; k = math.cos(math.radians(37.125))
cx, cy = (min(lons) + max(lons)) / 2, (min(lats) + max(lats)) / 2; s = max((max(lons) - min(lons)) * k, max(lats) - min(lats)) * 1.15
for i, p in enumerate(out):
    p["n"] = i + 1; p["xy"] = [round(50 + (p["lon"] - cx) * k / s * 100, 1), round(50 - (p["lat"] - cy) / s * 100, 1)]
json.dump({"areas": ORDER, "places": out}, open("/home/user/TOP-XI/docs/tracker/places.json", "w"), ensure_ascii=False, separators=(",", ":"))
from collections import Counter; print(len(out), Counter(p["area"] for p in out))
