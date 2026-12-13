"""Shared workbook and CSV eligibility and document rules."""
REC_TYPES = {"recommendation", "commitment", "target", "funding_estimate"}
FOREST_CATS = {"forest_protection", "tree_canopy", "highland_rim_named_place",
               "habitat_natural_area", "land_acquisition", "open_space"}
RULES = {"Ordinance_BL2021-829", "Executive_Order_041A_2024", "Metro_Code_17.28.030",
         "Metro_Code_17.28.065", "Metro_Code_17.40.440", "Ordinance_BL2017-725",
         "Subdivision_Regulations_Chapter_4_2024"}
RESOLUTIONS = {"Resolution_RS2025-1549", "Resolution_RS2025-1556"}
ENACTED = RULES | RESOLUTIONS
RULED_ENACTED = ["Ordinance_BL2021-829", "Executive_Order_041A_2024", "Metro_Code_17.28.030"]


def document_of(doc):
    if doc.startswith("NashvilleNext_"):
        return "NashvilleNext"
    if doc.startswith("Plan_to_Play_2026"):
        return "Plan_to_Play_2026"
    return doc
