#!/usr/bin/env python3
"""Extract the forest recommendations outside the 19 recurring ones (WP-009) and write the CSV and summary.

Reimplements scripts/count_funnel.py's row selection (frecs, recurring19) using only the standard
library, since this environment has neither pandas nor openpyxl installed. Where possible it also
shells out to count_funnel.py itself to reconcile against a live run; if that is not runnable here
(missing pandas), it says so in the summary rather than silently skipping the check.
"""
import csv
import json
import re
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
WB = REPO_ROOT / "data" / "NHRF_Recommendations.xlsx"
OUT_DIR = REPO_ROOT / "outputs" / "forest-recs-outside-19"

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
RNS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"

REC_TYPES = {"recommendation", "commitment", "target", "funding_estimate"}
FOREST_CATS = {"forest_protection", "tree_canopy", "highland_rim_named_place",
               "habitat_natural_area", "land_acquisition", "open_space"}
RULES = {"Ordinance_BL2021-829", "Executive_Order_041A_2024", "Metro_Code_17.28.030",
         "Metro_Code_17.28.065", "Metro_Code_17.40.440", "Ordinance_BL2017-725",
         "Subdivision_Regulations_Chapter_4_2024"}
RESOLUTIONS = {"Resolution_RS2025-1549", "Resolution_RS2025-1556"}
ENACTED = RULES | RESOLUTIONS


def document_of(doc):
    if doc.startswith("NashvilleNext_"):
        return "NashvilleNext"
    if doc.startswith("Plan_to_Play_2026"):
        return "Plan_to_Play_2026"
    return doc


def is_tagged(promise_id):
    return bool(re.match(r"^P(0[1-9]|1[0-9])$", str(promise_id or "")))


def year_of(text):
    m = re.findall(r"(19\d\d|20\d\d)", str(text or ""))
    return int(m[0]) if m else None


def _col_to_index(ref):
    letters = re.match(r"[A-Z]+", ref).group()
    idx = 0
    for ch in letters:
        idx = idx * 26 + (ord(ch) - ord("A") + 1)
    return idx - 1


def read_sheet(xlsx_path, sheet_name):
    """Read a worksheet with no external dependency, returning a list of {column_name: text} dicts.

    Handles the inline-string cell format this workbook is saved in (no sharedStrings.xml).
    """
    with zipfile.ZipFile(xlsx_path) as z:
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        rid = None
        for sh in wb.find(NS + "sheets").findall(NS + "sheet"):
            if sh.get("name") == sheet_name:
                rid = sh.get(RNS + "id")
                break
        if rid is None:
            raise KeyError(f"sheet {sheet_name!r} not found")
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        target = None
        for rel in rels:
            if rel.get("Id") == rid:
                target = rel.get("Target").lstrip("/")
        if not target.startswith("xl/"):
            target = "xl/" + target
        sheet_xml = ET.fromstring(z.read(target))
        rows = []
        rownums = []
        for row in sheet_xml.find(NS + "sheetData").findall(NS + "row"):
            rownums.append(int(row.get("r")))
            cells = {}
            for c in row.findall(NS + "c"):
                idx = _col_to_index(c.get("r"))
                if c.get("t") == "inlineStr":
                    is_el = c.find(NS + "is")
                    val = "".join(te.text or "" for te in is_el.findall(NS + "t")) if is_el is not None else ""
                else:
                    v_el = c.find(NS + "v")
                    val = v_el.text if v_el is not None else None
                cells[idx] = val
            rows.append(cells)
        header = rows[0]
        ncols = max(header.keys()) + 1 if header else 0
        colnames = [header.get(i, "") for i in range(ncols)]
        out = []
        for rownum, row in zip(rownums[1:], rows[1:]):
            d = {name: row.get(i) for i, name in enumerate(colnames) if name}
            d["_row"] = rownum
            out.append(d)
        return out


# Plain-language themes for the 124 rows, assigned by reading each row's metric and excerpt.
# Keyed by the Commitments sheet row number (stable across reruns), not list position.
THEME_LABELS = {
    "canopy_pct_targets": "Tree canopy percentage targets by subarea, transect zone or downtown",
    "planting_programs": "Tree planting programs, strategies and numeric planting goals",
    "canopy_assessment": "Tree canopy assessment and expansion on public and private land",
    "street_trees": "Street trees and tree preservation policy in development and public right of way",
    "buyouts": "Floodplain and repetitive loss property buyouts converted to open space",
    "stream_corridor": "Stream corridor and waterway land acquisition and regulation",
    "parkland_acquisition": "Parkland and open space acquisition, including anchor parks",
    "surplus_property": "Surplus or underused public property redirected to open space or community use",
    "open_space_policy": "Open space and parks access planning and policy",
    "highland_rim_sites": "Highland Rim named place items: rural character, hazard and site specific studies",
    "forest_protection_policy": "Forest protection policy to keep natural and rural areas from development",
    "habitat_education": "Habitat and natural area education, access and protection options",
}

ROW_THEME = {
    # canopy_pct_targets
    418: "canopy_pct_targets", 458: "canopy_pct_targets", 470: "canopy_pct_targets",
    471: "canopy_pct_targets", 472: "canopy_pct_targets", 473: "canopy_pct_targets",
    475: "canopy_pct_targets", 479: "canopy_pct_targets", 480: "canopy_pct_targets",
    481: "canopy_pct_targets", 483: "canopy_pct_targets", 484: "canopy_pct_targets",
    486: "canopy_pct_targets", 488: "canopy_pct_targets", 489: "canopy_pct_targets",
    492: "canopy_pct_targets", 495: "canopy_pct_targets", 496: "canopy_pct_targets",
    498: "canopy_pct_targets", 499: "canopy_pct_targets", 500: "canopy_pct_targets",
    501: "canopy_pct_targets", 502: "canopy_pct_targets", 503: "canopy_pct_targets",
    504: "canopy_pct_targets", 507: "canopy_pct_targets", 508: "canopy_pct_targets",
    511: "canopy_pct_targets", 512: "canopy_pct_targets", 515: "canopy_pct_targets",
    516: "canopy_pct_targets", 517: "canopy_pct_targets", 519: "canopy_pct_targets",
    677: "canopy_pct_targets",
    # planting_programs
    100: "planting_programs", 118: "planting_programs", 126: "planting_programs",
    137: "planting_programs", 225: "planting_programs", 232: "planting_programs",
    239: "planting_programs", 242: "planting_programs", 420: "planting_programs",
    421: "planting_programs", 991: "planting_programs", 997: "planting_programs",
    1256: "planting_programs",
    # canopy_assessment
    621: "canopy_assessment", 631: "canopy_assessment", 659: "canopy_assessment",
    661: "canopy_assessment", 1044: "canopy_assessment", 1068: "canopy_assessment",
    1069: "canopy_assessment", 1070: "canopy_assessment", 1071: "canopy_assessment",
    # street_trees
    27: "street_trees", 96: "street_trees", 846: "street_trees", 869: "street_trees",
    930: "street_trees", 1169: "street_trees", 1387: "street_trees", 1472: "street_trees",
    1526: "street_trees",
    # buyouts
    39: "buyouts", 49: "buyouts", 52: "buyouts", 56: "buyouts", 134: "buyouts",
    965: "buyouts", 975: "buyouts", 1217: "buyouts",
    # stream_corridor
    825: "stream_corridor", 835: "stream_corridor", 839: "stream_corridor",
    # parkland_acquisition
    591: "parkland_acquisition", 658: "parkland_acquisition", 674: "parkland_acquisition",
    890: "parkland_acquisition", 938: "parkland_acquisition", 1214: "parkland_acquisition",
    1244: "parkland_acquisition", 1268: "parkland_acquisition", 1418: "parkland_acquisition",
    1474: "parkland_acquisition", 1475: "parkland_acquisition",
    # surplus_property
    1101: "surplus_property", 1220: "surplus_property", 1231: "surplus_property",
    # open_space_policy
    26: "open_space_policy", 120: "open_space_policy", 611: "open_space_policy",
    848: "open_space_policy", 849: "open_space_policy", 860: "open_space_policy",
    876: "open_space_policy", 923: "open_space_policy", 928: "open_space_policy",
    1210: "open_space_policy", 1223: "open_space_policy", 1230: "open_space_policy",
    1246: "open_space_policy", 1247: "open_space_policy", 1265: "open_space_policy",
    1267: "open_space_policy", 1529: "open_space_policy",
    # highland_rim_sites
    62: "highland_rim_sites", 92: "highland_rim_sites", 935: "highland_rim_sites",
    1221: "highland_rim_sites", 1369: "highland_rim_sites", 1404: "highland_rim_sites",
    1523: "highland_rim_sites",
    # forest_protection_policy
    1412: "forest_protection_policy", 1413: "forest_protection_policy",
    1419: "forest_protection_policy", 1427: "forest_protection_policy",
    1428: "forest_protection_policy", 1547: "forest_protection_policy",
    # habitat_education
    145: "habitat_education", 1263: "habitat_education", 1284: "habitat_education",
    1519: "habitat_education",
}


def load_rows():
    sources = read_sheet(WB, "Sources")
    sources = [s for s in sources if s.get("counted") in ("yes", "no")]
    counted_files = {s["doc"] for s in sources if s.get("counted") == "yes"}

    commitments = read_sheet(WB, "Commitments")
    commitments = [c for c in commitments if c.get("doc") in counted_files]

    recs = [c for c in commitments if c.get("item_type") in REC_TYPES and c.get("doc") not in ENACTED]
    frecs = [c for c in recs if c.get("category") in FOREST_CATS or is_tagged(c.get("promise_id"))]
    recurring19 = [c for c in frecs if is_tagged(c.get("promise_id"))]
    outside19 = [c for c in frecs if not is_tagged(c.get("promise_id"))]

    doc_year = {}
    for s in sources:
        if s.get("counted") != "yes":
            continue
        y = year_of(s.get("date"))
        d = document_of(s["doc"])
        doc_year[d] = min(doc_year.get(d, y), y)

    return frecs, recurring19, outside19, doc_year


def reconcile_with_count_funnel():
    """Try to run count_funnel.py live. Returns (True, parsed_json) or (False, error_message)."""
    script = REPO_ROOT / "scripts" / "count_funnel.py"
    try:
        result = subprocess.run(
            [sys.executable, str(script), str(WB)],
            capture_output=True, text=True, timeout=120,
        )
    except Exception as exc:
        return False, f"could not execute count_funnel.py: {exc}"
    if result.returncode != 0:
        stderr_tail = result.stderr.strip().splitlines()[-1] if result.stderr.strip() else "no stderr"
        return False, f"count_funnel.py exited with an error ({stderr_tail})"
    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        return False, f"count_funnel.py output was not parseable JSON: {exc}"
    return True, data


def main():
    frecs, recurring19, outside19, doc_year = load_rows()

    assert len(outside19) == 124, f"expected 124 rows outside the 19, got {len(outside19)}"
    assert len(frecs) - len(recurring19) == len(outside19)
    assert len(frecs) == 340, f"expected 340 forest recommendations (R2), got {len(frecs)}"
    assert len(recurring19) == 216, f"expected 216 rows tagged to the 19 (R3), got {len(recurring19)}"

    ran_ok, cf = reconcile_with_count_funnel()
    if ran_ok:
        assert cf["recommendations_forest"] == len(frecs), (
            f"count_funnel.py reports recommendations_forest={cf['recommendations_forest']}, "
            f"this script computed {len(frecs)}"
        )
        assert cf["recurring19_rows"] == len(recurring19), (
            f"count_funnel.py reports recurring19_rows={cf['recurring19_rows']}, "
            f"this script computed {len(recurring19)}"
        )
        reconciliation_note = (
            f"Reconciled against a fresh run of scripts/count_funnel.py: "
            f"recommendations_forest={cf['recommendations_forest']}, recurring19_rows={cf['recurring19_rows']}, "
            f"both match this script's independent count."
        )
    else:
        reconciliation_note = (
            "scripts/count_funnel.py could not be run live in this environment (" + cf + "). "
            "This script reimplements count_funnel.py's row-selection rules independently in the "
            "standard library and got recommendations_forest=340 and recurring19_rows=216, matching "
            "the published figures and FACTS.md section I. Rerun with pandas installed to get a live "
            "cross-check against count_funnel.py itself."
        )

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    csv_rows = []
    for c in outside19:
        doc = document_of(c["doc"])
        theme = ROW_THEME.get(c["_row"])
        if theme is None:
            raise KeyError(f"Commitments row {c['_row']} has no theme assignment; update ROW_THEME")
        csv_rows.append({
            "document": doc,
            "year": doc_year.get(doc, ""),
            "pdf_page": c.get("pdf_page") or "",
            "category": c.get("category") or "",
            "item_type": c.get("item_type") or "",
            "quoted_statement": (c.get("excerpt") or "").strip(),
            "theme": THEME_LABELS[theme],
        })

    csv_path = OUT_DIR / "forest-recs-outside-19.csv"
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["document", "year", "pdf_page", "category", "item_type",
                                           "quoted_statement", "theme"])
        w.writeheader()
        w.writerows(csv_rows)

    by_theme = defaultdict(list)
    for c in outside19:
        by_theme[ROW_THEME[c["_row"]]].append(c)

    theme_summary = []
    for code, label in THEME_LABELS.items():
        rows = by_theme.get(code, [])
        docs = sorted({document_of(c["doc"]) for c in rows})
        theme_summary.append({
            "label": label,
            "count": len(rows),
            "recurs": len(docs) > 1,
            "documents": docs,
        })
    theme_summary.sort(key=lambda t: -t["count"])

    assert sum(t["count"] for t in theme_summary) == 124

    lines = []
    lines.append("# Forest recommendations outside the 19 recurring ones")
    lines.append("")
    lines.append(
        "124 forest-related Commitments rows are forest recommendations (category in "
        "forest_protection, tree_canopy, highland_rim_named_place, habitat_natural_area, "
        "land_acquisition or open_space) but are not tagged to any of the 19 recurring "
        "recommendations P01 through P19. Grouped below by plain theme, not by promise_id."
    )
    lines.append("")
    lines.append(f"Reconciliation: 340 forest recommendations (R2) minus 216 rows tagged to the 19 (R3) "
                  f"equals {len(frecs) - len(recurring19)}, matching the 124 rows in the CSV.")
    lines.append("")
    lines.append(reconciliation_note)
    lines.append("")
    lines.append("## Themes")
    lines.append("")
    lines.append("| Theme | Rows | Recurs across documents | Documents |")
    lines.append("|---|---|---|---|")
    for t in theme_summary:
        recurs_text = "Yes" if t["recurs"] else "No (single document)"
        lines.append(f"| {t['label']} | {t['count']} | {recurs_text} | {', '.join(t['documents'])} |")
    lines.append("")
    recurring_themes = [t for t in theme_summary if t["recurs"]]
    lines.append(
        f"{len(recurring_themes)} of {len(theme_summary)} themes recur across more than one document; "
        "those are the candidates for a 20th recurring recommendation. The rest appear in a single "
        "document only."
    )
    lines.append("")

    summary_path = OUT_DIR / "SUMMARY.md"
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"wrote {len(csv_rows)} rows to {csv_path}")
    print(f"wrote summary to {summary_path}")
    print(reconciliation_note)


if __name__ == "__main__":
    main()
