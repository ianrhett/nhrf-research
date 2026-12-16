# Forest recommendations outside the 19 recurring ones

124 forest-related Commitments rows are forest recommendations (category in forest_protection, tree_canopy, highland_rim_named_place, habitat_natural_area, land_acquisition or open_space) but are not tagged to any of the 19 recurring recommendations P01 through P19. Grouped below by plain theme, not by promise_id.

Reconciliation: 340 forest recommendations (R2) minus 216 rows tagged to the 19 (R3) equals 124, matching the 124 rows in the CSV.

scripts/count_funnel.py could not be run live in this environment (count_funnel.py exited with an error (ModuleNotFoundError: No module named 'pandas')). This script reimplements count_funnel.py's row-selection rules independently in the standard library and got recommendations_forest=340 and recurring19_rows=216, matching the published figures and FACTS.md section I. Rerun with pandas installed to get a live cross-check against count_funnel.py itself.

## Themes

| Theme | Rows | Recurs across documents | Documents |
|---|---|---|---|
| Tree canopy percentage targets by subarea, transect zone or downtown | 34 | Yes | Nashville_Open_Space_Plan_2011, Urban_Forestry_Landscape_Master_Plan_2016 |
| Open space and parks access planning and policy | 17 | Yes | Climate_Adaptation_Resilience_Plan_2024_Final, Concept_2010_General_Plan_1992, General_Plan_1980_2000, Hazard_Mitigation_Plan_2026_Final, NashvilleNext |
| Tree planting programs, strategies and numeric planting goals | 13 | Yes | Climate_Adaptation_Resilience_Plan_2024_Final, Green_Infrastructure_Master_Plan_2009, MS4_Annual_Report_FY19, NashvilleNext, Plan_to_Play_2017_Full_Plan, Urban_Forestry_Landscape_Master_Plan_2016 |
| Parkland and open space acquisition, including anchor parks | 11 | Yes | General_Plan_1980_2000, NashvilleNext, Nashville_Open_Space_Plan_2011, Plan_to_Play_2026, Urban_Tree_Canopy_Assessment_2023 |
| Tree canopy assessment and expansion on public and private land | 9 | Yes | Tree_Canopy_Assessment_2010, Urban_Tree_Canopy_Assessment_2023 |
| Street trees and tree preservation policy in development and public right of way | 9 | Yes | General_Plan_1980_2000, Hazard_Mitigation_Plan_2026_Final, NEA_1973_Natural_Environmental_Analysis, NashvilleNext, Plan_to_Play_2017_Full_Plan, Urban_Tree_Canopy_Assessment_2023 |
| Floodplain and repetitive loss property buyouts converted to open space | 8 | Yes | Climate_Adaptation_Resilience_Plan_2024_Final, Hazard_Mitigation_Plan_2026_Final, Home_Buyout_Audit_2014, NashvilleNext |
| Highland Rim named place items: rural character, hazard and site specific studies | 7 | Yes | General_Plan_1980_2000, Hazard_Mitigation_Plan_2026_Final, NashvilleNext, Plan_to_Play_2017_Full_Plan |
| Forest protection policy to keep natural and rural areas from development | 6 | Yes | Concept_2010_General_Plan_1992, NashvilleNext |
| Habitat and natural area education, access and protection options | 4 | Yes | Climate_Adaptation_Resilience_Plan_2024_Final, General_Plan_1980_2000, NashvilleNext |
| Stream corridor and waterway land acquisition and regulation | 3 | No (single document) | NEA_1973_Natural_Environmental_Analysis |
| Surplus or underused public property redirected to open space or community use | 3 | No (single document) | NashvilleNext |

10 of 12 themes recur across more than one document; those are the candidates for a 20th recurring recommendation. The rest appear in a single document only.

