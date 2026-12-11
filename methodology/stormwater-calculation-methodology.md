# Methodology II: Stormwater calculation methodology

**Alliance to Conserve Nashville's Highland Rim Forest**  
**Version:** 0.2, historical reconstruction for review (0.2 adds the district PDF check and the stadium dimension source)  
**Prepared:** December 10, 2026  
**Scope:** rainfall volumes, modeled stormwater runoff, and Nissan Stadium equivalents in the Highland Rim Forest StoryMaps and council-district derivatives.

This is a companion to the recommendations-count methodology. It does not replace or modify that methodology.

## Executive summary

The December 10, 2026 historical reconstruction identified the standalone Model My Watershed Runoff Simulation as the probable source of the StoryMap's stormwater runoff depths. A reported sequence of earlier conversations connects 1.2 cm of runoff, its rounded conversion to 0.47 inches, and a volume calculation across 127,000 acres. The same reconstruction reports 2.4 cm (0.94 inches) for medium-intensity development.

The model scenario consistent with those reported outputs is a uniform 5 cm (approximately 1.97-inch) 24-hour storm over hydrologic soil group A, comparing forest with low- and medium-intensity development. This is a candidate reconstruction, not an authenticated original settings record or a spatially validated prediction. The original model inputs, model version and exported results have not been archived here.

The acreage-to-volume conversions and stadium geometry are independently reproducible. At 127,000 acres, 0.47 inches corresponds to 1.620839 billion US gallons; 0.94 inches corresponds to 3.241679 billion gallons. A 48-inch annual precipitation assumption yields 165.532537 billion gallons of rainfall, not runoff. A 49-inch assumption yields 168.981132 billion gallons. The annual rainfall assumption and two competing stadium-volume estimates require reconciliation against the published materials.

**This document is not evidence that all forest soils are group A, that forests eliminate runoff, or that the entire forest would produce these amounts of runoff if developed.** It records the reconstructed calculation chain, the uncertainty, and the requirements for a defensible geographic analysis.

## 1. Provenance and evidence classification

Three evidence classes are used:

- **Verified:** source read for this write-up or arithmetic directly recomputed.
- **Reported historical recovery:** the preceding December 10, 2026 ChatGPT research response reported finding a past conversation or reproducing a model output. The underlying chat transcript, screenshot or execution record is not attached here. These are archival leads, not independently authenticated primary records.
- **Inferred:** a plausible setting or interpretation reconstructed from the reported figures, not established by an original settings record.

### 1.1 Historical reconstruction

| Date | Reported historical activity | Evidence status |
|---|---|---|
| Sept. 9, 2024 | StoryMap planning: forest absorption, stormwater runoff, fragmentation and flooding | Reported historical recovery |
| Nov. 9, 2024 | Discussion of Model My Watershed, metric output and conversion of 1.2 cm of runoff to gallons per acre | Reported historical recovery |
| Aug. 28, 2025 | Annual rainfall volume calculation over 127,000 acres using 49 inches | Reported historical recovery |
| Sept. 2, 2025 | Nissan Stadium estimated geometrically using field and upper-deck areas and height | Verified: core team email of September 2, 2025, "Can someone check my math?" (see Section 6.1); arithmetic verified below |
| Sept. 3, 2025 | Conversion of 1.2 cm over one acre to approximately 12,829 gallons | Reported historical recovery; arithmetic verified |
| Sept. 4, 2025 | Tampermonkey script requested to convert the simulator's metric display into imperial units | Reported historical recovery |
| Sept. 4, 2025 | Question reported as: “what is .47 inches of rain on 127,000 acres in gallons?” | Reported historical recovery; wording not independently transcript-verified |
| Sept. 4, 2025 | Approximately 1.62 billion gallons compared with approximately 4.24 Nissan Stadiums using 382 million gallons per stadium | Reported historical recovery; arithmetic verified |
| Dec. 10, 2026 | Model settings reverse-engineered from reported runoff depths; this companion methodology drafted | Reconstruction, pending review |

The word “rain” in the reported September 4 question is a dimensional conversion, not proof that 0.47 inches was the rainfall input rather than runoff output. Establish that distinction against the original StoryMap context. Exact conversation IDs and transcript URLs were not available for this write-up.

### 1.2 Publication artifacts

- [Nashville's Highland Rim Forest ArcGIS StoryMap](https://storymaps.arcgis.com/stories/6763f0b7f81f4509bc51d080145039df).
- Council-district letters for districts 1, 3, 10, 22, 23, 25, 34 and 35 and their Calculations pages are relevant derivatives. Their district rainfall figures were checked on December 11, 2026 (Section 7.1). The district worksheets have not been recovered. Archive copies with hashes and dates.
- The 127,000-acre number is the historical area assumption. It is not independently validated as the area of a particular GIS boundary. A canopy-only or county-only acreage must not silently replace it.

## 2. Model source and intended use

The identified tool is the [Model My Watershed Runoff Simulation](https://runoff.modelmywatershed.org/), part of WikiWatershed, an initiative of Stroud Water Research Center.

The official [Runoff Simulation introduction](https://wikiwatershed.org/knowledge-base/runoff-simulation-introduction/) (read December 10, 2026) describes a hypothetical small land unit with one hydrologic soil group and one land-cover class subjected to a 24-hour storm. The tool combines USDA TR-55 and Robert Pitt's Small Storm Hydrology Model for Urban Areas. The full [Model My Watershed Site Storm Model](https://modelmywatershed.org/) applies the calculations across actual mapped soil and land-cover data and aggregates the results.

This distinction is central: multiplying the standalone simulator's per-unit-area depth by forest acreage describes a homogeneous hypothetical scenario. It is not equivalent to running the mapped site-storm model over the forest boundary.

### 2.1 Candidate original settings

| Parameter | Candidate value | Status |
|---|---|---|
| Application | Standalone Runoff Simulation | Reported historical recovery; official documentation verified |
| Event duration | 24 hours | Verified simulator design |
| Precipitation | 5 cm (1.968504 in) | Inferred |
| Hydrologic soil group | A (high infiltration potential) | Inferred |
| Baseline land cover | Forest | Inferred |
| Counterfactual 1 | Developed, low intensity | Inferred |
| Counterfactual 2 | Developed, medium intensity | Inferred |
| Low-intensity representative impervious fraction | 38% | Reported model-code reconstruction; version not verified |
| Medium-intensity representative impervious fraction | 65% | Reported model-code reconstruction; version not verified |
| Historical extrapolation area | 127,000 acres | Historical assumption; boundary not validated |
| Output display precision | 0.1 cm, followed by conversion to inches | Inferred from reported matches |

Impervious fractions are candidate model parameters, not measurements of the Highland Rim Forest or necessarily the same as the class-definition ranges. Confirm the relevant software release and table before citing these as exact inputs.

### 2.2 Candidate runoff outputs

The preceding December 10 reconstruction reported the following for a 5 cm storm:

| Soil group | Forest (cm) | Developed-low (cm) | Developed-medium (cm) |
|---|---:|---:|---:|
| A | 0.0 | 1.2 | 2.4 |
| B | 0.0 | 1.8 | 2.8 |
| C | 0.6 | 2.1 | 2.9 |
| D | 1.1 | 2.5 | 3.3 |

These are reported reconstruction results, not a newly executed simulator run for this document. Within that reported fixed-rainfall grid, A is the only group matching both rounded developed outputs. Other rainfall depths, model versions and assumptions were not exhaustively searched; the inverse problem is not unique. The earlier reconstruction also reported unrounded A-group outputs of 1.177 cm and 2.403 cm for low and medium development. These require a pinned model rerun before being treated as verified.

| Scenario | Reported displayed runoff depth | Rounded imperial depth |
|---|---:|---:|
| Forest, group A | 0.0 cm | 0.00 in |
| Developed-low, group A | 1.2 cm | 0.47 in |
| Developed-medium, group A | 2.4 cm | 0.94 in |

The conversions are verified: 1.2 / 2.54 = 0.4724409449 in; 2.4 / 2.54 = 0.9448818898 in. Round the metric display first only when deliberately reproducing the historical sequence. For new estimates preserve full precision until final presentation.

## 3. Hydrologic equations

### 3.1 USDA NRCS curve-number component

For the conventional TR-55 equation with initial abstraction equal to 0.2 times potential maximum retention, use inches throughout:

    S = 1000 / CN - 10
    Ia = 0.2 * S
    Q = 0                              if P <= Ia
    Q = (P - Ia)^2 / (P - Ia + S)       if P > Ia

Equivalently, for P > Ia:

    Q = (P - 0.2*S)^2 / (P + 0.8*S)

| Symbol | Meaning | Unit |
|---|---|---|
| P | Storm precipitation depth | inches |
| CN | Curve number, dependent on cover, soil group and model assumptions | dimensionless |
| S | Potential maximum retention | inches |
| Ia | Initial abstraction | inches |
| Q | Event direct runoff depth | inches |

Use the zero-runoff branch rather than applying the squared numerator when P is below the abstraction threshold. For a metric implementation, use S = 25400 / CN - 254 in millimeters and keep all depths in millimeters.

### 3.2 Developed-land component

The standalone simulation is not simply a generic curve-number spreadsheet. Official documentation identifies a second component, Pitt's Small Storm Hydrology Model for Urban Areas. The prior reconstruction reported that the implementation compares the two estimates for developed land, selecting the larger subject to available precipitation after evapotranspiration. That implementation detail has not been independently verified for this write-up: attempts to reopen the raw source files did not succeed.

Do not use the curve-number equation alone to claim reproduction of developed-land simulator output. Archive and pin the actual [tr-55 source repository](https://github.com/WikiWatershed/tr-55), including the model implementation and coefficient tables, and run the same release as the historical simulator if available. Candidate source paths: [model.py](https://github.com/WikiWatershed/tr-55/blob/develop/tr55/model.py) and [tables.py](https://github.com/WikiWatershed/tr-55/blob/develop/tr55/tables.py). Branch links can change; replace with commit permalinks in a validated release of this methodology.

### 3.3 What the output represents

- Runoff depth is a modeled equivalent depth of direct runoff per unit area, not the depth of water in a stream or on a flooded street.
- Zero displayed runoff does not establish zero actual runoff everywhere. A positive result below display precision could round to zero.
- Non-runoff water is not necessarily all absorbed by soil or retained indefinitely; infiltration, evapotranspiration, storage and subsequent groundwater or stream contributions are distinct processes.
- The model does not establish peak discharge, flood stage, timing, downstream damage, or annual runoff from a single event. A uniform event across 127,000 acres is an illustrative spatial extrapolation.

## 4. Rainfall and runoff depth to gallons

### 4.1 Unit conversion

Use US gallons and international feet:

    1 acre = 43,560 square feet
    1 foot = 12 inches
    1 cubic foot = 7.48052 US gallons (rounded)
    1 inch = 2.54 centimeters

For area A in acres and uniform water depth D in inches:

    V_ft3 = A * 43560 * D / 12
    V_gal = V_ft3 * 7.48052
    V_gal = A * D * 27154.2876

The coefficient is approximately 27,154.29 gallons per acre-inch. For D in centimeters:

    V_gal = A * (D_cm / 2.54) * 27154.2876
          = A * D_cm * 10690.6644094488

The conversion works for a rainfall depth or runoff depth; the physical meaning of the result depends on which depth was supplied. The coefficient is exact only relative to the rounded 7.48052 conversion constant.

### 4.2 Forest-wide reconstruction

For historical area A = 127,000 acres:

    low development:    127000 * 0.47 * 27154.2876
                      = 1,620,839,426.844 US gallons

    medium development: 127000 * 0.94 * 27154.2876
                      = 3,241,678,853.688 US gallons

    annual rain (48 in): 127000 * 48 * 27154.2876
                       = 165,532,537,209.6 US gallons

    annual rain (49 in): 127000 * 49 * 27154.2876
                       = 168,981,131,734.8 US gallons

These are rounded-display arithmetic results, not estimates with ten-digit real-world precision. Report approximately 1.62 and 3.24 billion gallons for the historical modeled scenario.

### 4.3 Comparison table

| Depth or scenario | Inches | Gallons per acre | Billion gallons over 127,000 acres | Stadiums at 348.315M gal | Stadiums at 382M gal |
|---|---:|---:|---:|---:|---:|
| 1 cm | 0.393701 | 10690.66 | 1.357714 | 3.90 | 3.55 |
| 1.2 cm | 0.472441 | 12828.80 | 1.629257 | 4.68 | 4.27 |
| 0.47 in | 0.470000 | 12762.52 | 1.620839 | 4.65 | 4.24 |
| 2.4 cm | 0.944882 | 25657.59 | 3.258515 | 9.36 | 8.53 |
| 0.94 in | 0.940000 | 25525.03 | 3.241679 | 9.31 | 8.49 |
| 5 cm storm (total precipitation) | 1.968504 | 53453.32 | 6.788572 | 19.49 | 17.77 |
| 48 in annual precipitation | 48.000000 | 1303405.80 | 165.532537 | 475.24 | 433.33 |
| 49 in annual precipitation | 49.000000 | 1330560.09 | 168.981132 | 485.14 | 442.36 |

At full metric display precision, 1.2 cm yields approximately 1.629257 billion gallons instead of 1.620839 billion, a difference of approximately 8.418 million gallons (0.52% relative to the metric-based estimate). The 2.4 cm difference is twice as large in absolute terms. This is an expected rounding effect, not hydrologic disagreement.

### 4.4 Additional runoff from land-cover change

If baseline runoff Q_f and developed runoff Q_d are in inches over the same acreage:

    delta_Q = Q_d - Q_f
    delta_V_gal = A * delta_Q * 27154.2876

Only if the baseline is zero at the precision used can total modeled developed runoff equal additional modeled runoff. For soils B, C and D, use the actual baseline output, not a blanket zero. If the scenario converts only part of the forest, use the converted area, not the full forest acreage.

## 5. Annual precipitation volume

The historical annual rainfall conversations reportedly used 49 inches; 48 inches better matches a published figure of approximately 165 billion gallons. The match is consistent with 48 inches but does not prove the published input. With the historical area and 48 inches, the result is 165.53 billion gallons (about 166 billion to the nearest whole billion, or 165 billion if truncated).

Before publication, recover the cited annual precipitation source, station or gridded dataset, normal period, geographic coverage and exact input. If the original value is a Nashville station normal, do not describe it as a measured forest-wide mean. A spatially weighted annual precipitation estimate may be preferable for a revised analysis.

Annual rainfall volume is not annual runoff volume. Multiplying annual rainfall by a single-event runoff fraction is not validated here. A defensible annual runoff estimate would require an appropriate continuous simulation or other independently justified annual hydrologic method.

## 6. Nissan Stadium equivalents

### 6.1 Recovered geometry (arithmetic verified)

The reported September 2, 2025 exchange supplied these dimensions:

| Input | Value |
|---|---:|
| Field-level area A1 | 104,207 square feet |
| Upper-deck area A2 | 551,504 square feet |
| Vertical separation h | 156 feet |

The stadium bowl was approximated as a frustum with similar parallel cross-sections:

    V_ft3 = h/3 * (A1 + A2 + sqrt(A1*A2))
          = 46,562,943.3258 cubic feet

    V_gal = V_ft3 * 7.48052
          = 348,315,028.8073 US gallons

Source of the dimensions: a core team email of September 2, 2025, subject "Can someone check my math?", reports measuring the field area and the area of the top of the stadium in Metro Nashville's ParcelViewer and taking the 156-foot height from Nashville.gov, where it is given as the height of the top row of seats above the field. The same email gives a result of about 348 million gallons, and core team members who replied confirmed the math. This is a geometric approximation, not an independently measured stadium capacity. The similarity assumption and the treatment of the stadium as a sealed bowl remain approximations. The figure describes the current open-air stadium, not the new enclosed stadium. A stadium is not literally a watertight vessel.

### 6.2 Alternative historical denominator

The reported September 4, 2025 conversion instead used 382,000,000 gallons per stadium. No derivation was recovered. This is approximately 9.67% larger than the frustum estimate.

    stadium_equivalents = water_volume_gal / stadium_volume_gal

For low development, the two estimates yield about 4.65 and 4.24 stadiums respectively. For medium development, about 9.31 and 8.49. For 48 inches of annual rainfall, about 475.24 and 433.33 respectively.

The alternative denominator explains the historical 4.24 comparison, but does not validate the alternative stadium geometry. Identify the denominator explicitly from the StoryMap Calculations page before reproducing its counts. For any future revision choose one documented denominator consistently; do not silently swap them.

## 7. Council-district calculations and reconciliation

For each district i, determine forest acreage A_i using the same forest boundary and district geography vintage as the published material.

    district_forest_area = area(forest intersect district_i)
    percent_district_in_forest = 100 * A_i / district_total_acres
    percent_forest_in_district = 100 * A_i / forest_total_acres
    district_water_gallons = A_i * water_depth_in * 27154.2876
    district_stadiums = district_water_gallons / stadium_volume_gal

The two percentages have different denominators. Ensure the area covered by council districts and the forest-wide denominator refer to compatible boundaries. If the forest extends beyond Davidson County, the sum of district forest acreages should equal the forest area inside the county, not necessarily the full regional forest area.

For each published district letter (1, 3, 10, 22, 23, 25, 34 and 35), record PDF hash, page, district number, district total acres, forest acres, both percentages, rainfall depth, annual rainfall volume, modeled runoff scenario if stated, stadium denominator, displayed stadium equivalents, precision, recalculated values and discrepancy classification.

Reverse-engineering formulas:

    implied_depth_in = published_gallons / (A_i * 27154.2876)
    implied_stadium_gallons = published_gallons / published_stadium_count
    implied_acres = published_gallons / (D_in * 27154.2876)

For a figure stated in billions, multiply by 1e9 before using these equations. Allow for display rounding: if gallons are rounded to the nearest 0.1 billion, the possible true volume spans plus or minus 0.05 billion; if a stadium count is rounded to a whole number, the underlying count spans plus or minus 0.5. Compare ranges rather than demand exact equality from rounded values. Treat zero or missing denominators as undefined.

Use the same projected equal-area CRS (for example EPSG:5070) for all area calculations; inspect geometry validity, overlaps, gaps and boundary vintage. Record area units and conversion factors. Do not sum rounded district figures to validate an unrounded forest-wide total.

### 7.1 District letter check (December 11, 2026)

Each district letter states the district's forest acres, the rain falling on that forest each year, and the equivalent number of Nissan Stadiums. Every district figure reproduces with 49 inches of annual rainfall and the 348,315,028.8-gallon frustum from Section 6.1, rounded to the nearest whole stadium. Two independent model checks agreed on every row.

| District | Forest acres in letter | Rain at 49 in (billion gallons) | Stadiums (2 decimals) | Stadiums in letter |
|---|---:|---:|---:|---:|
| 1 | 50,168 | 66.75 | 191.64 | 192 |
| 3 | 4,063 | 5.41 | 15.52 | 16 |
| 10 | 20,922 | 27.84 | 79.92 | 80 |
| 22 | 3,855 | 5.13 | 14.73 | 15 |
| 23 | 3,683 | 4.90 | 14.07 | 14 |
| 25 | 1,967 | 2.62 | 7.51 | 8 |
| 34 | 8,315 | 11.06 | 31.76 | 32 |
| 35 | 33,575 | 44.67 | 128.26 | 128 |

Open items for the next revision of the letters, recorded here and not changed in the letters:

- The letters' runoff line ("4.2 Nissan Stadiums" for 1.62 billion gallons) reproduces with the 382-million-gallon denominator from Section 6.2 (4.24) and not with the frustum, while the district rainfall counts use the 348.3-million-gallon frustum. With the frustum the runoff line would be about 4.65 stadiums.
- The letters use 49 inches of rainfall. Another published forest-wide figure, about 165 billion gallons, matches 48 inches (165.53 billion; Section 5).
- The letters' forest acres date from September 2025. The current U.S. Fish and Wildlife Service forest layer gives different acreages for some districts.

## 8. Reproducibility protocol

### 8.1 Recover and archive historical records

1. Locate the dated conversations in Section 1 and preserve relevant transcript excerpts, conversation IDs, timestamps, original model inputs and any screenshots or Tampermonkey code. Do not publish unrelated private conversation content.
2. Archive the original StoryMap and district PDF Calculations pages, their publication dates and checksums.
3. Locate the 2024/2025 simulator release, if available. Record application build, algorithm repository commit, coefficient tables, display precision and retrieval date.
4. Archive the source used for acreage, annual precipitation and stadium dimensions.
5. Keep original inputs separate from corrected inputs and log every change.

### 8.2 Rerun the candidate model

1. Open the standalone Runoff Simulation and set precipitation to 5 cm, duration 24 hours if selectable.
2. Select soil group A. Run forest, developed-low, and developed-medium individually; record exact UI labels and values.
3. Record runoff, infiltration and evapotranspiration separately where available, along with screenshots or raw result exports.
4. Repeat for soil groups B, C and D, maintaining all other assumptions.
5. Compare the outputs against Section 2.2. If they differ, inspect version drift, class names, imperviousness, rounding and rainfall input before declaring the reconstruction confirmed or rejected.
6. Reproduce with the pinned source implementation and capture code version and dependency versions. Search alternative rainfall depths if attempting to demonstrate uniqueness.
7. Convert the results to gallons with Section 4 and compare with the published figures, keeping historical display rounding separate from full-precision calculations.

### 8.3 Minimal executable conversion reference (Python 3, standard library)

The following reproduces the volume arithmetic only; it does not implement the hydrologic simulator.

    from math import sqrt, isclose

    GALLONS_PER_FT3 = 7.48052
    GALLONS_PER_ACRE_IN = 43560 / 12 * GALLONS_PER_FT3

    def gallons(acres, depth_inches):
        if acres < 0 or depth_inches < 0:
            raise ValueError("area and depth must be nonnegative")
        return acres * depth_inches * GALLONS_PER_ACRE_IN

    def additional_runoff(acres, baseline_inches, developed_inches):
        return gallons(acres, developed_inches) - gallons(acres, baseline_inches)

    def frustum_gallons(area_bottom, area_top, height):
        return height / 3 * (
            area_bottom + area_top + sqrt(area_bottom * area_top)
        ) * GALLONS_PER_FT3

    acres = 127000
    stadium = frustum_gallons(104207, 551504, 156)

    assert isclose(GALLONS_PER_ACRE_IN, 27154.2876)
    assert isclose(gallons(acres, .47), 1620839426.844)
    assert isclose(gallons(acres, .94), 3241678853.688)
    assert isclose(gallons(acres, 48), 165532537209.6)
    assert isclose(gallons(acres, 49), 168981131734.8)
    assert isclose(stadium, 348315028.8072866)

    for label, d in [
        ("low, historical", .47),
        ("medium, historical", .94),
        ("low, metric display", 1.2 / 2.54),
        ("medium, metric display", 2.4 / 2.54),
        ("annual rain, 48 inches", 48),
        ("annual rain, 49 inches", 49),
    ]:
        v = gallons(acres, d)
        print(label, f"{v:,.2f} gal",
              f"{v/stadium:.2f} stadiums (frustum)",
              f"{v/382000000:.2f} stadiums (alternate)")

The numerical assertions were independently checked using equivalent arithmetic during document preparation; the Python listing itself was not executed as a standalone script.

## 9. Geographic validation and sensitivity analysis

Soil group A is a reconstructed input, not a verified characterization of the Highland Rim Forest. Actual soils may vary with soil texture, restrictive layers, bedrock, drainage, compaction and other factors. Development can alter infiltration properties as well as land cover.

A geographically specific revision should:

- Freeze the forest and district polygons; record dataset source, date, CRS, checksum and acreage.
- Obtain a documented hydrologic soil group layer (e.g., USDA NRCS SSURGO/gSSURGO), relevant land-cover data (e.g., NLCD), and applicable precipitation data.
- Resolve dual hydrologic soil groups, missing values, boundary cells and nonforest cover explicitly; do not default silently to group A.
- Run matched baseline and development counterfactuals over the same grid and storm assumptions. Define which pixels change and how soil compaction and imperviousness are handled.
- For pixel j, calculate runoff volume as area_j times runoff_depth_j times the unit conversion coefficient. Sum the differences across pixels for additional runoff. Do not average curve numbers before applying a nonlinear runoff equation unless that aggregation is justified by the model documentation.
- Report soil-group acreage distribution, model inputs, output precision, total storm rainfall, baseline runoff, counterfactual runoff and additional runoff. Compare with independent hydrologic evidence where available.
- Test soil groups, rainfall depths, development intensity, percent converted and antecedent conditions supported by the model. Report sensitivity and uncertainty, not a false-precision point estimate.

A mapped model still cannot independently establish peak flood discharge or downstream damage without suitable routing, watershed and hydraulic analysis.

## 10. Suggested publication wording

Until original settings and geographic representativeness are verified, use conditional language:

> In an illustrative 24-hour storm modeled with Model My Watershed, a hypothetical high-infiltration soil and approximately two inches of precipitation produced runoff depths reported as 0.47 inches for low-intensity development and 0.94 inches for medium-intensity development. If those uniform depths were applied across 127,000 acres, they would correspond to approximately 1.62 and 3.24 billion gallons of modeled direct runoff, respectively. This is a scenario illustration, not a site-specific prediction for the Highland Rim Forest.

Use that wording only once the model rerun verifies the reported outputs. In the meantime identify the values as reconstructed and awaiting confirmation. For an additional-runoff claim explicitly subtract the verified forest baseline. For annual precipitation state the source, depth and area, and label the result rainfall volume rather than runoff. Describe stadium counts as illustrative equivalents based on the stated geometric approximation.

## 11. Verification register

| Item | Status |
|---|---|
| Official simulator purpose and two model families | Verified from official documentation |
| Historical chat dates and excerpts | Reported recovery; original transcripts not attached |
| Original simulator identification | Strong historical lead; original artifact not archived |
| 5 cm event / soil group A | Candidate reconstruction |
| 1.2 and 2.4 cm model outputs | Reported reproduction; pinned rerun required |
| Conversion to 0.47 and 0.94 inches | Verified arithmetic |
| Acre-inch conversion and forest-wide volumes | Verified arithmetic |
| 48 vs 49 inches annual precipitation | Both calculated; actual published input and source unresolved |
| 127,000-acre geography | Historical input; GIS verification needed |
| Stadium frustum arithmetic | Verified arithmetic; dimension sources named in the September 2, 2025 email, not independently remeasured |
| 382 million gallon denominator | Historical alternative; derivation unresolved |
| District-specific calculations | Checked December 11, 2026: all eight district rainfall and stadium figures reproduce at 49 inches and 348,315,028.8 gallons (Section 7.1) |
| Soil group representativeness | Unverified |
| Exact historical software revision and code-level behavior | Unverified |
| Public-ready geographic runoff prediction | Not established |

## 12. References and archive targets

- Stroud Water Research Center / WikiWatershed, [Runoff Simulation: Introduction](https://wikiwatershed.org/knowledge-base/runoff-simulation-introduction/), accessed December 10, 2026. Official description of the two model families, 24-hour event, homogeneous standalone model and mapped Site Storm Model.
- [Standalone Runoff Simulation](https://runoff.modelmywatershed.org/): original application candidate.
- [Model My Watershed](https://modelmywatershed.org/): spatial modeling application.
- USDA Soil Conservation Service, *Urban Hydrology for Small Watersheds*, Technical Release 55, June 1986. Primary model reference linked from the official simulator introduction; not separately reopened for this document.
- Robert Pitt, Small Storm Hydrology Model for Urban Areas. Model family identified in official simulator documentation; original technical publication and parameter tables to be archived.
- [WikiWatershed/tr-55](https://github.com/WikiWatershed/tr-55): candidate implementation repository; archive the exact commit and dependencies before certifying code-level reproduction.
- [Nashville's Highland Rim Forest StoryMap](https://storymaps.arcgis.com/stories/6763f0b7f81f4509bc51d080145039df): publication artifact to reconcile against this reconstruction.
- Historical ChatGPT calculation exchanges, 2024 to 2025, as reported in the December 10, 2026 reconstruction: primary transcripts to be recovered and attached as evidence.

## 13. Change-control notes

This document deliberately preserves historical assumptions, alternative values and uncertainty. No published StoryMap, district letter, recommendations methodology, dataset or production site was modified. Submit any future correction as a documented revision with evidence, a reproducible calculation, and review before merging. A verified original record should supersede an inference; preserve the superseded inference in the revision history.
