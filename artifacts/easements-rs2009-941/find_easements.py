#!/usr/bin/env python3
import csv
import datetime
import json
import os
import sys
import time
import urllib.parse
import urllib.request

import pyproj
from shapely.geometry import Polygon
from shapely.ops import transform, unary_union

PADUS = "https://services.arcgis.com/v01gqwM5QqNysAAi/arcgis/rest/services/Protection_Mechanism_Category/FeatureServer/0/query"
PARCELS = "https://maps.nashville.gov/arcgis/rest/services/Cadastral/Parcels/MapServer/0/query"
BBOX = "-87.06,35.96,-86.51,36.41"
CORRIDOR_2009 = {"Bernado Property", "Lazarov/ Sulkin Property", "Wolff/ Price Property", "Ingle Property", "Moses Property"}
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
TO_FT = pyproj.Transformer.from_crs(4326, 2274, always_xy=True).transform


def post(url, params):
    data = urllib.parse.urlencode(params).encode()
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=data), timeout=180) as r:
                return json.load(r)
        except OSError:
            if attempt == 3:
                raise
            time.sleep(5 * (attempt + 1))


def shape(rings):
    return unary_union([Polygon(r).buffer(0) for r in rings])


def main():
    run = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    padus = post(PADUS, {
        "where": "State_Nm='TN' AND (FeatClass='Easement' OR Category='Easement')",
        "geometry": BBOX, "geometryType": "esriGeometryEnvelope", "inSR": 4326,
        "spatialRel": "esriSpatialRelIntersects",
        "outFields": "Unit_Nm,EsmtHldr,EHoldTyp,GIS_Acres,Date_Est,Agg_Src,Source_PAID,Src_Date,Des_Tp,Own_Name,Mang_Name",
        "returnGeometry": "true", "outSR": 4326, "f": "json"})
    with open(os.path.join(OUT, "padus_easements_raw.json"), "w") as f:
        json.dump(padus, f)
    rows = []
    for feat in padus["features"]:
        a = feat["attributes"]
        g = shape(feat["geometry"]["rings"])
        gft = transform(TO_FT, g)
        hits = post(PARCELS, {
            "geometry": json.dumps({"rings": feat["geometry"]["rings"], "spatialReference": {"wkid": 4326}}),
            "geometryType": "esriGeometryPolygon", "inSR": 4326, "spatialRel": "esriSpatialRelIntersects",
            "outFields": "APN,Owner,Acres,Council,PropAddr,OwnInstr", "returnGeometry": "true", "outSR": 4326, "f": "json"})
        parcels = []
        for p in hits.get("features", []):
            pft = transform(TO_FT, shape(p["geometry"]["rings"]))
            ov = pft.intersection(gft).area
            if ov / max(gft.area, 1) > 0.05 or ov / max(pft.area, 1) > 0.5:
                pa = p["attributes"]
                parcels.append(f'{pa["APN"]} | {pa["Owner"]} | D{pa["Council"]} | {pa["PropAddr"]} | {round(ov / 43560, 1)} ac overlap')
        if not parcels:
            continue
        c = g.centroid
        rows.append({
            "name": a["Unit_Nm"], "holder": a["EsmtHldr"], "holder_type": a["EHoldTyp"],
            "gis_acres": a["GIS_Acres"], "year_established": a["Date_Est"],
            "rs2009_941_candidate": a["Unit_Nm"] in CORRIDOR_2009,
            "lat": round(c.y, 5), "lon": round(c.x, 5),
            "parcels": " ; ".join(parcels), "padus_source": a["Agg_Src"], "source_id": a["Source_PAID"]})
    rows.sort(key=lambda r: (not r["rs2009_941_candidate"], -(r["gis_acres"] or 0)))
    with open(os.path.join(OUT, "davidson_easements.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    cand = [r for r in rows if r["rs2009_941_candidate"]]
    summary = {"run_utc": run, "padus_query": PADUS, "parcel_query": PARCELS, "bbox": BBOX,
               "easements_in_davidson": len(rows),
               "rs2009_941_candidates": len(cand),
               "rs2009_941_candidate_acres": sum(r["gis_acres"] for r in cand)}
    with open(os.path.join(OUT, "summary.json"), "w") as f:
        json.dump(summary, f, indent=1)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
