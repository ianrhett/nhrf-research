# Davidson County conservation easements, and the five easements funded by RS2009-941

Run: 2026-12-09 18:02 UTC, by the NHRF SO (Claude, chat session).

## Question

RS2009-941 funded "five conservation easements" to protect 290 acres in the Beaman to Bells Bend Corridor.
Source text: https://github.com/ianrhett/nhrf-research/blob/main/sources/text/cited/legisarchive.nashville.gov_mc_resolutions_term_2007_2011_rs2009_941/p0001.txt

Where are those five easements, and what other conservation easements does public data show in Davidson County?

## Where we looked (in order)

1. data.nashville.gov (Metro open data, now an ArcGIS Hub, not Socrata). Hub search for "easement", "conservation", "protected", "open space", "parks". No easement dataset exists. The only conservation hit is the USDA/NRCS projects layer.
2. Metro ArcGIS, maps.nashville.gov: Cadastral/Parcels (no easement field; easements do not change ownership, so owner names do not reveal them), Planning/CCM community character policy (Open Space policy does not mark these easements), Metro Parks boundaries (no easement records).
3. PAD-US 3.0 (USGS Protected Areas Database), which carries the National Conservation Easement Database (NCED) records with holder and year. This is where the easements are.

## Method

`find_easements.py` queries PAD-US for Tennessee easements inside a Davidson County bounding box, then intersects each easement polygon with Metro's ownership parcels to keep only those in Davidson County and attach the parcel APN, owner and council district.

Run it: `python3 find_easements.py <output-folder>` (needs `pyproj` and `shapely`).

## Result

31 PAD-US easement records fall in Davidson County (`davidson_easements.csv`): 30 distinct easements, because the Hill Tract at Warner Parks appears twice (once from NCED, once from Trust for Public Land ParkServe). 29 of the 30 are held by The Land Trust for Tennessee; the other is a federal NRCS Farm and Ranch Lands Protection Program easement (114 acres, Cleeces Ferry Rd, Bells Bend).

Five match RS2009-941 on every point the data can test: five easements, all in the Beaman to Bells Bend corridor (Council District 1), all held by The Land Trust for Tennessee, all established 2010 or 2011 (after the 2009 resolution):

| Easement | GIS acres | Year | Parcel (APN) | Address |
|---|---|---|---|---|
| Moses Property | 96 | 2011 | 04500003000 | 0 Little Marrowbone Rd |
| Bernado Property | 76 | 2010 | 05600001300 | 4435 Pecan Valley Rd |
| Wolff/Price Property | 43 | 2010 | 05700011800 | 5268 Old Hickory Blvd |
| Lazarov/Sulkin Property | 29 | 2010 | 05600001100 | 4443 Pecan Valley Rd |
| Ingle Property | 27 | 2010 | 04700013100, 04700013300 | 5711 Old Hickory Blvd |
| **Total** | **271** | | | |

271 GIS acres against the 290 acres in the resolution (19 acres, about 7 percent, short).

## What this does not prove

- The link between these five records and RS2009-941 is an inference from count, place, holder and timing. Proof is the recorded easement deeds (Davidson County Register of Deeds) or the Parks/Council grant records naming the parcels. Not yet pulled.
- PAD-US gives no recording date or instrument number. Those come from the Register of Deeds.
- GIS acres are mapped polygon areas, rounded; deeded acreage may differ.
- The NCED snapshot inside PAD-US 3.0 is dated 2018-02-07. Easements recorded after that date are missing.
- Metro appears as a holder on none of the 30. Two easements sit on Metro-owned land, held by The Land Trust for Tennessee: the Hill Tract at Warner Parks (324 acres, 2009) and Stones River Road Metro Greenways (10 acres, 2007). The data does not say who paid for any easement, so it neither confirms nor refutes a claim that Metro used easements only once.

## Files

- `find_easements.py`: the query, rerunnable.
- `davidson_easements.csv`: all 31 Davidson County easement records, with parcels; `rs2009_941_candidate` marks the five.
- `summary.json`: run time, endpoints, counts.
