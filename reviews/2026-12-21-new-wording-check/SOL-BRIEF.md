# Independent check: new wording on the staging research pages and the v1.8.0 one-pager

You are checking ten short claims that were added to a conservation group's staging website and one-page brief in December 2026. Work alone. Another model checks the same claims separately; you will not see its answers and it will not see yours.

For each claim give: claim id, verdict (supported / partly / wrong / could not check), and one or two sentences of reason that name the exact field, row or passage below that supports or contradicts it. Judge only against the data provided here. Do not suggest replacement numbers; if a number does not match the data, say which field it disagrees with.

Answer as a table: id | verdict | reason.

## The claims

| id | where it appears | exact text |
| --- | --- | --- |
| C1 | site menu and Recommendations page headline | "19 recommendations, made 228 times in 19 Metro documents since 1973." |
| C2 | site menu, Sources item | "The 44 documents we counted, each with its official URL." |
| C3 | Recommendations page, overview | "We looked at 44 official plans, studies, and documents and found 19 of them had recommendations specific to the Forest." |
| C4 | Recommendations page, section "The 19 documents" | Lists six newly added documents as: "Bellevue Subarea 6 1996Update 1996-08-08", "Bellevue Subarea 6 2011Update 2012-01-26", "Bordeaux Whites Creek Subarea 3 1997Update 1998-04-16", "Joelton Subarea 1 2003Update 2003-10-09", "Parkwood Union Hill Subarea 2 2006Update 2006-09-28", "West Nashville Subarea 7 2009Update 2009-07-23". Check that these are the right documents and that the labels identify them accurately. |
| C5 | one-pager, lead | "Since 1973, Metro Nashville's own plans have made the same 19 recommendations for the forest that rings the city, 228 times over 53 years." |
| C6 | one-pager, stat | "21 of 44 Metro documents we reviewed make forest recommendations" |
| C7 | one-pager, method line | "We reviewed 44 Metro documents, 1973 to 2026 (plans, studies, reports, Planning Commission records adopting 12 community plans, and the ordinances, code and minutes that show what was enacted), and pulled 1,322 statements on forests, trees, open space and slopes." |
| C8 | one-pager, method line | "355 are forest recommendations, in 21 documents; 228 restate the same 19 shown here." |
| C9 | one-pager, footer | "All 228 checked against original sources (research workbook, December 2026)." |
| C10 | one-pager, status stat | "1 of 19 classified implemented: the urban forestry program; 17 partly implemented, 1 with no implementation reported" |

For C9, the record of checks is: all 216 first-corpus statements were matched to their cited source pages by two Claude reviews (Nov 24, 2026) and by a GPT review (Dec 9, 2026); the 12 statements added from the Planning Commission records were checked by Claude and ChatGPT blind against the record PDFs (Dec 14, 2026).

## Data

### scripts/funnel.json (the research's count output)
```json
{
  "workbook_rows_all": 1607,
  "workbook_rows_counted": 1322,
  "files_counted": 61,
  "documents_counted": 44,
  "nashvillenext_files": 17,
  "documents_with_forest_recommendations": 21,
  "documents_with_forest_recommendations_list": [
    "Bellevue_Subarea6_1996Update_1996-08-08",
    "Bellevue_Subarea6_2011Update_2012-01-26",
    "Bordeaux_WhitesCreek_Subarea3_1997Update_1998-04-16",
    "Climate_Adaptation_Resilience_Plan_2024_Final",
    "Concept_2010_General_Plan_1992",
    "General_Plan_1980_2000",
    "Green_Infrastructure_Master_Plan_2009",
    "Hazard_Mitigation_Plan_2026_Final",
    "Home_Buyout_Audit_2014",
    "Joelton_Subarea1_2003Update_2003-10-09",
    "MS4_Annual_Report_FY19",
    "NEA_1973_Natural_Environmental_Analysis",
    "NashvilleNext",
    "Nashville_Open_Space_Plan_2011",
    "Parkwood_UnionHill_Subarea2_2006Update_2006-09-28",
    "Plan_to_Play_2017_Full_Plan",
    "Plan_to_Play_2026",
    "Tree_Canopy_Assessment_2010",
    "Urban_Forestry_Landscape_Master_Plan_2016",
    "Urban_Tree_Canopy_Assessment_2023",
    "WestNashville_Subarea7_2009Update_2009-07-23"
  ],
  "recommendations_all_topics": 646,
  "recommendations_by_type": {
    "recommendation": 401,
    "commitment": 122,
    "target": 101,
    "funding_estimate": 22
  },
  "recommendations_forest": 355,
  "recommendations_forest_by_type": {
    "recommendation": 207,
    "target": 80,
    "commitment": 67,
    "funding_estimate": 1
  },
  "recurring19_rows": 228,
  "recurring19_distinct": 19,
  "recurring19_documents": 19,
  "core12_rows": 172,
  "core12_distinct": 12,
  "core12_documents": 17,
  "recurring19_years": [
    1973,
    2026
  ],
  "core12_years": [
    1973,
    2026
  ],
  "recurring19_document_list": [
    "Bellevue_Subarea6_1996Update_1996-08-08",
    "Bellevue_Subarea6_2011Update_2012-01-26",
    "Bordeaux_WhitesCreek_Subarea3_1997Update_1998-04-16",
    "Climate_Adaptation_Resilience_Plan_2024_Final",
    "Concept_2010_General_Plan_1992",
    "General_Plan_1980_2000",
    "Hazard_Mitigation_Plan_2026_Final",
    "Joelton_Subarea1_2003Update_2003-10-09",
    "MS4_Annual_Report_FY19",
    "NEA_1973_Natural_Environmental_Analysis",
    "NashvilleNext",
    "Nashville_Open_Space_Plan_2011",
    "Parkwood_UnionHill_Subarea2_2006Update_2006-09-28",
    "Plan_to_Play_2017_Full_Plan",
    "Plan_to_Play_2026",
    "Tree_Canopy_Assessment_2010",
    "Urban_Forestry_Landscape_Master_Plan_2016",
    "Urban_Tree_Canopy_Assessment_2023",
    "WestNashville_Subarea7_2009Update_2009-07-23"
  ],
  "status_19": {
    "Partly implemented": 17,
    "No implementation reported": 1,
    "Implemented": 1
  },
  "status_core12": {
    "Partly implemented": 11,
    "No implementation reported": 1
  },
  "per_recommendation": {
    "P01": {
      "times": 32,
      "documents": 7,
      "first_year": 1973
    },
    "P02": {
      "times": 16,
      "documents": 4,
      "first_year": 1973
    },
    "P03": {
      "times": 15,
      "documents": 5,
      "first_year": 1973
    },
    "P04": {
      "times": 17,
      "documents": 7,
      "first_year": 1981
    },
    "P05": {
      "times": 15,
      "documents": 5,
      "first_year": 1973
    },
    "P06": {
      "times": 9,
      "documents": 5,
      "first_year": 1992
    },
    "P07": {
      "times": 22,
      "documents": 6,
      "first_year": 1973
    },
    "P08": {
      "times": 16,
      "documents": 7,
      "first_year": 1973
    },
    "P09": {
      "times": 19,
      "documents": 4,
      "first_year": 2011
    },
    "P10": {
      "times": 1,
      "documents": 1,
      "first_year": 2011
    },
    "P11": {
      "times": 9,
      "documents": 3,
      "first_year": 2011
    },
    "P12": {
      "times": 1,
      "documents": 1,
      "first_year": 2015
    },
    "P13": {
      "times": 10,
      "documents": 4,
      "first_year": 1981
    },
    "P14": {
      "times": 9,
      "documents": 6,
      "first_year": 2010
    },
    "P15": {
      "times": 8,
      "documents": 6,
      "first_year": 1973
    },
    "P16": {
      "times": 5,
      "documents": 2,
      "first_year": 1981
    },
    "P17": {
      "times": 8,
      "documents": 2,
      "first_year": 1981
    },
    "P18": {
      "times": 8,
      "documents": 5,
      "first_year": 1973
    },
    "P19": {
      "times": 8,
      "documents": 4,
      "first_year": 1981
    }
  },
  "brief_rows_any": 140,
  "brief_documents_any": 13,
  "brief_rows_full": 46,
  "brief_documents_full": 10,
  "enacted_rule_documents": [
    "Executive_Order_041A_2024",
    "Metro_Code_17.28.030",
    "Metro_Code_17.28.065",
    "Metro_Code_17.40.440",
    "Ordinance_BL2017-725",
    "Ordinance_BL2021-829",
    "Subdivision_Regulations_Chapter_4_2024"
  ],
  "resolution_documents": [
    "Resolution_RS2025-1549",
    "Resolution_RS2025-1556"
  ],
  "documents_without_forest_recommendations": 23,
  "ruled_enacted_present": [
    "Ordinance_BL2021-829",
    "Executive_Order_041A_2024",
    "Metro_Code_17.28.030"
  ],
  "funding_allocated_rows": 19,
  "funding_allocated_forest_rows": 0,
  "pvd_pairs_all": 27,
  "pvd_tally_all": {
    "No status reported": 9,
    "Partly met": 7,
    "Not verified": 4,
    "Not yet due": 3,
    "Goal restated": 2,
    "Not met": 2
  },
  "pvd_pairs_counted_docs": 25,
  "pvd_tally_counted_docs": {
    "No status reported": 9,
    "Partly met": 6,
    "Not yet due": 3,
    "Not verified": 3,
    "Goal restated": 2,
    "Not met": 2
  }
}
```

### The 19 recommendations (data/recommendations.csv: id, recommendation, times, documents, first year, last year, status)

| id | recommendation | times | documents | first | last | status |
|---|---|---|---|---|---|---|
| P01 | Keep building off steep slopes, and keep the slopes wooded | 32 | 7 | 1973 | 2016 | Partly implemented |
| P02 | Preserve the Highland Rim escarpment as a natural landscape | 16 | 4 | 1973 | 2003 | Partly implemented |
| P03 | Keep sewers and urban services out of rural Rim land | 15 | 5 | 1973 | 2026 | Partly implemented |
| P04 | Keep rural land rural and low density | 17 | 7 | 1981 | 2019 | Partly implemented |
| P05 | Require conservation subdivisions that keep open space | 15 | 5 | 1973 | 2015 | Partly implemented |
| P06 | Protect existing trees on private land during development | 9 | 5 | 1992 | 2023 | Partly implemented |
| P07 | Hold the county's tree canopy, including large forested tracts | 22 | 6 | 1973 | 2024 | Partly implemented |
| P08 | Buy and protect natural land on and around the Rim | 16 | 7 | 1973 | 2017 | Partly implemented |
| P09 | Meet the conserved-land acreage goals | 19 | 4 | 2011 | 2026 | Partly implemented |
| P10 | Keep the Open Space Fund replenished | 1 | 1 | 2011 | 2011 | Partly implemented |
| P11 | Use conservation easements and transfer of development rights | 9 | 3 | 2011 | 2016 | Partly implemented |
| P12 | Join regional efforts to conserve upstream land | 1 | 1 | 2015 | 2015 | No implementation reported |
| P13 | Designate and actively manage Metro's natural areas | 10 | 4 | 1981 | 2026 | Partly implemented |
| P14 | Run a funded urban forestry program and keep canopy studies current | 9 | 6 | 2010 | 2026 | Implemented |
| P15 | Protect rare habitats and species (cedar glades, wetlands, aquatic habitat, invasive pests) | 8 | 6 | 1973 | 2024 | Partly implemented |
| P16 | Protect scenic hills, vistas and roadside corridors | 5 | 2 | 1981 | 2015 | Partly implemented |
| P17 | Site development around existing trees, land forms and natural features | 8 | 2 | 1981 | 2015 | Partly implemented |
| P18 | Assemble a connected system of protected natural areas and open space | 8 | 5 | 1973 | 2019 | Partly implemented |
| P19 | Broad goals to protect and invest in the natural environment | 8 | 4 | 1981 | 2024 | Partly implemented |

### Source documents (data/sources.csv: doc key, title, date, counted, source URL)

| doc | title | date | counted | source_url |
|---|---|---|---|---|
| Hazard_Mitigation_Plan_2026_Final | Metro Nashville-Davidson County Multi-Hazard Mitigation Plan | April 2026; adopted by Mayor O'Connell April 15, 2026; FEMA approved June 4, 202 | yes | https://www.nashville.gov/sites/default/files/2026-06/_FINAL_Metro_Nashville_Hazard_Mitigation_Plan_2026.pdf |
| Plan_to_Play_2017_Full_Plan | Plan to Play: Parks and Greenways Master Plan | March 2017 | yes | https://www.nashville.gov/sites/default/files/2025-05/2017-04-12-Parks-MP-Book.pdf |
| Climate_Adaptation_Resilience_Plan_2024_Final | Climate Adaptation and Resilience Plan | September 2024 | yes | https://www.nashville.gov/sites/default/files/2024-09/Climate_Adaptation_Resilience_Plan_Final.pdf |
| SAC_Climate_Mitigation_Action_Plan_2021 | Sustainability Advisory Committee Climate Mitigation Action Plan | 2021 | no | https://www.nashville.gov/sites/default/files/2021-04/2021-Report-Climate-Change-Mitigation-Action-Plan.pdf |
| Green_Infrastructure_Master_Plan_2009 | Green Infrastructure Master Plan | November 2009 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/WaterServices/docs/development/Green_Infrastructure_Report_20Nov09.pdf |
| Green_Ribbon_Committee_Report_2009 | Green Ribbon Committee Report (Together Making Nashville Green) | June 2009 | no | https://filetransfer.nashville.gov/portals/0/sitecontent/MayorsOffice/docs/Sustainability/GRC-Report-090701.pdf |
| NashvilleNext_Natural_Resources_Background_2013 | NashvilleNext Background Report: Natural Resources and Green Spaces | 2013 | no | https://filetransfer.nashville.gov/portals/0/sitecontent/Planning/docs/NashvilleNext/next-report-NaturalResources.pdf |
| Urban_Forestry_Landscape_Master_Plan_2016 | Urban Forestry and Landscape Master Plan | 2016 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/pw/docs/beautification/Trees/UFLMP.pdf |
| Livable_Nashville_2017_DRAFT | Livable Nashville | 2017 | no | https://www.nashville.gov/sites/default/files/2025-11/LivableNashvilleDraft.pdf |
| NashvilleNext_Vol2_Natural_Resources_Hazard_Adaptation | NashvilleNext Vol. II: Natural Resources and Hazard Adaptation | Adopted June 22, 2015 | yes | https://www.nashville.gov/sites/default/files/2025-09/next-volume2-Elements_NRHA.pdf |
| Urban_Tree_Canopy_Assessment_2023 | Urban Tree Canopy Assessment | December 2023 | yes | https://www.nashville.gov/sites/default/files/2024-03/UTC_Assessment-Final_Report-2023.pdf |
| Nashville_Open_Space_Plan_2011 | Nashville Open Space Plan (Nashville: Naturally) | March 2011 | yes | https://www.nashville.gov/sites/default/files/2021-06/NashvilleOpenSpacePlanFinal.pdf |
| Plan_to_Play_2026_Appendix | Plan to Play 2026 Update: Appendix | June 2026 | yes | https://www.nashville.gov/sites/default/files/2026-06/P2P2026_Appendix.pdf |
| Plan_to_Play_2026_Update | Plan to Play 2026 Update | June 2026 | yes | https://www.nashville.gov/sites/default/files/2026-06/P2P2026_v2.pdf |
| Ordinance_BL2017-725 | Ordinance establishing a Conservation Assistance Grant Fund (amends Metro Code ch. 2.154) | June 21, 2017 | yes | https://legisarchive.nashville.gov/mc/ordinances/term_2015_2019/bl2017_725.htm |
| NEA_1973_Natural_Environmental_Analysis | Natural Environmental Analysis (Metropolitan Planning Commission) | 1973 | yes | https://www.nashvillehighlandrimforest.org/archive/PlanningCommissionNaturalEnvironmentalAnalysis1973.pdf |
| General_Plan_1980_2000 | General Plan for Nashville, 1980-2000 (Metropolitan Planning Commission) | Adopted September 23, 1981 (Res. 81-657) | yes | https://www.nashvillehighlandrimforest.org/archive/GP1980-2000.pdf |
| Home_Buyout_Audit_2014 | Metro Water Services Home Buyout Program, Internal Audit Final Report | January 29, 2014 | yes | https://filetransfer.nashville.gov/Portals/0/SiteContent/InternalAudit/docs/FY2014/MetroWaterServicesHomeBuyoutProgramFinalReport20140129.pdf |
| MS4_Annual_Report_FY19 | Nashville MS4 Annual Report FY19 (Metro Water Services) | December 2019 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/WaterServices/Stormwater/docs/reports/Nashville%20MS4%20Annual%20Report%20(FY19)%20December%202019_Web_Posting.pdf |
| Tree_Canopy_Assessment_2010 | Tree Canopy Assessment (AMEC) for Metro Nashville | 2010 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/pw/docs/beautification/tree_canopy/tc-assessment.pdf |
| NashvilleNext_Vol3_CCM_CI_CO_OS_T_2017 | NashvilleNext Volume III Community Character Manual: Civic (CI), Conservation (CO), Open Space (OS), and Transition (TR) policies (pp. III-CCM-63 to III-CCM-94) | Adopted August 24, 2017 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/Planning/docs/CCM/2017Adopted/next_vol3_CCM-CCM-CI_CO_OS_T_Amended2017.pdf |
| NashvilleNext_Vol3_CCM_T2_Rural_2017 | NashvilleNext Volume III Community Character Manual: T2 Rural Transect policies (pp. III-CCM-103 to III-CCM-128) | Adopted August 24, 2017 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/Planning/docs/CCM/2017Adopted/next_vol3_CCM-T2_Amended2017.pdf |
| NashvilleNext_Vol4_Actions | NashvilleNext: A General Plan for Nashville & Davidson County, Volume IV: Actions | Adopted June 22, 2015 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/Planning/docs/NashvilleNext/PlanVolumes/next-volume4-Actions.pdf |
| Metro_Code_17.28.030 | Metro Code of Laws 17.28.030, Hillside development standards (Title 17 Zoning, Chapter 17.28) | Read on Municode October 22, 2026; last amended by BL2022-1121 (2022) | yes | https://library.municode.com/tn/metro_government_of_nashville_and_davidson_county/codes/code_of_ordinances?nodeId=CD_TIT17ZO_CH17.28ENOPPEST |
| MPC_Minutes_2022-04-28 | Metropolitan Planning Commission Minutes, April 28, 2022 (item 13a: 2022Z-004TX-001, BL2022-1121 Conservation Development) | April 28, 2022 | yes | https://www.nashville.gov/sites/default/files/2022-05/MPC-220428m.pdf |
| Ordinance_BL2006-1046 | Ordinance BL2006-1046: conservation subdivision standards for AG, AR2a, R80, RS80, R40 and RS40 districts (proposed Metro Code 17.12.120) | Introduced April 4, 2006 | no | https://legisarchive.nashville.gov/mc/ordinances/term_2003_2007/bl2006_1046.htm |
| Unified_Flood_Preparedness_Plan_2013 | Unified Flood Preparedness Plan Final Report (Metro Water Services and USACE; Barge Waggoner Sumner & Cannon) | January 2013 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/WaterServices/docs/reports/UFPP%20Final%20report.pdf |
| Stormwater_Master_Plan_2025_DRAFT | Metropolitan Nashville and Davidson County Stormwater Master Plan, DRAFT (Metro Water Services; Barge Design Solutions) | June 2025 (cover); PDF created June 20, 2023; posted September 2025 | no | https://www.nashville.gov/sites/default/files/2025-09/DRAFT-SW_MasterPlan-2025.pdf |
| Metro_Code_17.28.065 | Metro Code of Laws 17.28.065, Trees (protected and heritage trees, tree preservation, tree density, protection during development) | Read on Municode October 22, 2026; created by BL2022-1122 (2022), amended by BL2 | yes | https://library.municode.com/tn/metro_government_of_nashville_and_davidson_county/codes/code_of_ordinances?nodeId=CD_TIT17ZO_CH17.28ENOPPEST |
| Metro_Code_17.40.440 | Metro Code of Laws 17.40.440, Tree Protection and Replacement Procedures: General (tree removal permit) | Read on Municode October 22, 2026; last amended by BL2022-1122 (2022) | yes | https://library.municode.com/tn/metro_government_of_nashville_and_davidson_county/codes/code_of_ordinances?nodeId=CD_TIT17ZO_CH17.40ADPR_ARTXTRPRREPR_17.40.470TRREPEPR |
| NashvilleNext_Vol3_Joelton_2017 | NashvilleNext Volume III Community Plans: Joelton | Adopted June 22, 2015; amended August 24, 2017 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/Planning/docs/CommPlans2017/next-vol3-Joelton_Amended2017.pdf |
| Ecological_Conservation_Strategy_2026 | Davidson County Ecological Conservation Strategy, project page (Metro Planning) | Launched March 2026; read October 22, 2026 | yes | https://engage.nashville.gov/w12375 |
| Mayor_Release_Beaman_Park_2026-07-24 | Mayor Freddie O'Connell announces acquisition of 300 acres for Beaman Park (Mayor's Office media release) | July 24, 2026 | yes | https://www.nashville.gov/departments/mayor/news/mayor-freddie-oconnell-announces-acquisition-300-acres-beaman-park |
| Parks_Board_Agenda_2026-09-01 | Metropolitan Board of Parks and Recreation, meeting agenda, September 1, 2026 (item 08-26-08) | September 1, 2026 | yes | https://www.nashville.gov/sites/default/files/2026-08/Parks-Agenda-2026-09-01.pdf |
| Resolution_RS2025-1556 | Resolution RS2025-1556: approving an application for a Beaman Park Protection grant from the Tennessee Heritage Conservation Trust Fund | Adopted October 21, 2025; approved by the Mayor October 23, 2025 | yes | https://webapi.legistar.com/v1/nashville/matters/19714 |
| NashvilleNext_Vol3_Bellevue_2017 | NashvilleNext Volume III Community Plans: Bellevue | Adopted June 22, 2015; amended August 24, 2017 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/Planning/docs/CommPlans2017/next-vol3-Bellevue_Amended2017.pdf |
| NashvilleNext_Vol3_West_Nashville_2017 | NashvilleNext Volume III Community Plans: West Nashville | Adopted June 22, 2015; amended August 24, 2017 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/Planning/docs/CommPlans2017/next-vol3-West%20Nashville_Amended2017.pdf |
| NashvilleNext_Vol3_Bordeaux_Whites_Creek_Haynes_Trinity | NashvilleNext Volume III Community Plans: Bordeaux-Whites Creek-Haynes Trinity (adopted and updated; includes the Haynes Trinity Small Area Plan) | Updated 2017; Haynes Trinity maps dated December 27, 2017; PDF created February  | yes | https://www.nashville.gov/sites/default/files/2025-10/Bordeaux-Whites-Creek-Haynes-Trinity_Adopted_and_Updated.pdf |
| NashvilleNext_Vol1_ABCD_Intro_2017 | NashvilleNext Volume I: Vision, Trends & Strategy, parts A-D (introduction, role of the plan, community engagement) | Adopted June 22, 2015; amended August 24, 2017 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/Planning/docs/NashvilleNext/2017Update/next-volume1-ABCD-IntroWhyPlan_Amended2017.pdf |
| NashvilleNext_Vol1_E_Key_Issues_2017 | NashvilleNext Volume I: Vision, Trends & Strategy, part E (key issues and trends) | Adopted June 22, 2015; amended August 24, 2017 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/Planning/docs/NashvilleNext/2017Update/next-volume1-E-KeyIssues_Amended2017.pdf |
| NashvilleNext_Vol1_F_Guiding_Principles_2017 | NashvilleNext Volume I: Vision, Trends & Strategy, part F (guiding principles) | Adopted June 22, 2015; amended August 24, 2017 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/Planning/docs/NashvilleNext/2017Update/next-volume1-F-Guiding%20Principles_Amended2017.pdf |
| NashvilleNext_Vol1_GH_Strategy_Implementation_2017 | NashvilleNext Volume I: Vision, Trends & Strategy, parts G-H (strategy and implementation) | Adopted June 22, 2015; amended August 24, 2017 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/Planning/docs/NashvilleNext/2017Update/next-volume1-GH-StrategyImplementation_Amended2017.pdf |
| NashvilleNext_Vol2_Land_Use_Transportation_Infrastructure | NashvilleNext Volume II Elements: Land Use, Transportation & Infrastructure | Adopted June 22, 2015 | yes | https://www.nashville.gov/sites/default/files/2025-09/next-volume2-Elements_LUTI.pdf |
| NashvilleNext_Vol3_CCM_Intro_2017 | NashvilleNext Volume III Community Character Manual: Introduction and General Principles | Adopted June 22, 2015; amended August 24, 2017 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/Planning/docs/CCM/2017Adopted/next_vol3_CCM-Intro_Amended2017.pdf |
| NashvilleNext_Vol3_CCM_T1_Natural_2017 | NashvilleNext Volume III Community Character Manual: T1 Natural Transect policy | Adopted June 22, 2015; amended August 24, 2017 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/Planning/docs/CCM/2017Adopted/next_vol3_CCM-T1_Amended2017.pdf |
| NashvilleNext_Vol3_CCM_T3_Suburban_2017 | NashvilleNext Volume III Community Character Manual: T3 Suburban Transect policies | Adopted June 22, 2015; amended August 24, 2017 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/Planning/docs/CCM/2017Adopted/next_vol3_CCM-T3_Amended2017.pdf |
| NashvilleNext_Vol3_Green_Hills_Midtown_2017 | NashvilleNext Volume III Community Plans: Green Hills-Midtown | Adopted June 22, 2015; amended August 24, 2017 | yes | https://filetransfer.nashville.gov/portals/0/sitecontent/Planning/docs/CommPlans2017/next-vol3-Green%20Hills-Midtown_Amended2017.pdf |
| MPC_Minutes_2015-06-22 | Metropolitan Planning Commission Minutes, June 22, 2015 (NashvilleNext adoption; Whites Creek and Scottsboro/Bells Bend amendments) | June 22, 2015 | yes | https://www.nashville.gov/sites/default/files/2021-09/150622m.pdf |
| MPC_Minutes_2016-04-28 | Metropolitan Planning Commission Minutes, April 28, 2016 (Rural Character Subdivision Regulations, 2015S-001R-001) | April 28, 2016 | yes | https://www.nashville.gov/sites/default/files/2021-09/160428m.pdf |
| MPC_Minutes_2016-05-26 | Metropolitan Planning Commission Minutes, May 26, 2016 (Whites Creek deferred areas, 2015CP-000-002) | May 26, 2016 | yes | https://www.nashville.gov/sites/default/files/2021-09/160526m.pdf |
| Concept_2010_General_Plan_1992 | Concept 2010: A General Plan for Nashville-Davidson County (Metropolitan Planning Commission) | Adopted 1992 (per later Metro Planning records [ASSUMED]; Alliance copy filed as | yes | https://www.nashvillehighlandrimforest.org/archive/Concept2010.pdf |
| Resolution_RS2025-1549 | Resolution RS2025-1549: recognizing the portion of the Western Highland Rim Forest within Metro as "Nashville's Highland Rim Forest" | Passed October 2025 (Legistar passed date 2025-10-10) | yes | https://webapi.legistar.com/v1/nashville/matters/19659/texts/9302 |
| Ordinance_BL2021-829 | Ordinance BL2021-829: tree protection and replacement on certain Metro department properties (Metro Code Chapter 2.226) | Enacted August 17, 2021 | yes | https://webapi.legistar.com/v1/nashville/matters/13387/texts/2662 |
| Executive_Order_041A_2024 | Executive Order 41 (Amended), Mayor Freddie O'Connell: Tree Policy on Metropolitan Government Properties | Issued April 26, 2024 | yes | https://nashville.gov/departments/metro-clerk/legal-resources/executive-orders/mayor-freddie-oconnell/fo041a |
| Parks_Greenways_Master_Plan_2002 | Parks and Greenways Master Plan (Metro Nashville; commissioned by Mayor Bill Purcell) | 2002 (per Plan to Play 2017, PDF p71, printed 25) | no |  |
| Parks_Greenways_Master_Plan_2008_Update | Parks and Greenways Master Plan, minor update | 2008 (per Plan to Play 2017, PDF p71, printed 25) | no |  |
| Park_Board_Policy_3000.45_2026 | Metro Board of Parks and Recreation Policy Manual (October 2026), Policy 3000.45: Designated Natural Areas | Policy approved August 4, 2026 (manual dated October 2026) | no | https://www.nashville.gov/sites/default/files/2026-10/Metro-Board-of-Parks-Policy-Manual-OCTOBER-2026.pdf?ct=1791477105 |
| MPC_Minutes_2008-08-14 | Metro Planning Commission minutes, August 14, 2008 (RS2008-167, Scottsboro/Bells Bend Detailed Design Plan, 2008CP-07G-03, adopted 10-0) | 2008-08-14 | no | https://www.nashville.gov/sites/default/files/2021-09/080814m.pdf |
| Subdivision_Regulations_Chapter_4_2024 | Metro Planning Commission Subdivision Regulations, Chapter 4 (Rural Character Subdivisions), amended June 27, 2024 | 2024-06-27 | yes | https://www.nashville.gov/sites/default/files/2024-08/Subdivision-Regulations-Chapter-4-240627.pdf |
| FY26_Report_on_Council_Requests_2025 | Report on Council Requests, FY2026 to FY2031 Capital Improvements Budget (Planning Department) | February 3, 2025 | no | https://www.nashville.gov/sites/default/files/2025-02/FY26_CouncilRequests_CIB.pdf |
| FY27_Report_on_Council_Requests_2026 | Report on Council Requests, FY2027 to FY2032 Capital Improvements Budget (Planning Department) | February 6, 2026 | no | https://www.nashville.gov/sites/default/files/2026-02/FY27_CIB_CouncilRequests_C.pdf |
| CIB_FY2027_FY2032_Adopted | Capital Improvements Budget FY2027 to FY2032, Adopted (Metropolitan Planning Commission) | Adopted June 9, 2026 | no | https://www.nashville.gov/sites/default/files/2026-10/FY27_CIB_Adopted.pdf |
| Council_CIB_Prioritization_FY2027 | FY2027 Metro Council CIB Project Prioritization Report | September 2026 (PDF created September 23, 2026) | no | https://www.nashville.gov/sites/default/files/2026-10/FY27_Council_PriorityReport.pdf |
| Joelton_Subarea1_1997Update_1997-12-11 | Subarea 1 Plan: 1997 Update (Joelton), Planning Commission meeting minutes | December 11, 1997 | yes | https://www.nashville.gov/sites/default/files/2021-10/Planning-Minutes-1997-12-11.pdf |
| Joelton_Subarea1_2003Update_2003-10-09 | Joelton Community Plan: 2003 Update, Planning Commission staff report | October 9, 2003 | yes | https://www.nashville.gov/sites/default/files/2021-10/Planning-October-9-2003-Staff-reports.pdf |
| Parkwood_UnionHill_Subarea2_1995Plan_1995-06-29 | Subarea 2 Plan (Parkwood-Union Hill), Planning Commission meeting minutes | June 29, 1995 | yes | https://www.nashville.gov/sites/default/files/2021-10/Planning-Minutes-1995-06-29.pdf |
| Parkwood_UnionHill_Subarea2_2006Update_2006-09-28 | Parkwood-Union Hill Community Plan: 2006 Update, Planning Commission staff report | September 28, 2006 | yes | https://www.nashville.gov/sites/default/files/2021-09/060928sr.pdf |
| Bordeaux_WhitesCreek_Subarea3_1997Update_1998-04-16 | Subarea 3 Plan: 1997 Update (Bordeaux-Whites Creek), Planning Commission meeting minutes | April 16, 1998 | yes | https://www.nashville.gov/sites/default/files/2021-10/Planning-Minutes-1998-04-16.pdf |
| Bordeaux_WhitesCreek_Subarea3_2003Update_2003-09-25 | Bordeaux-Whites Creek Community Plan: 2003 Update, Planning Commission meeting minutes | September 25, 2003 | yes | https://www.nashville.gov/sites/default/files/2021-10/Planning-September-25-2003-Minutes.pdf |
| Bellevue_Subarea6_1996Update_1996-08-08 | Subarea 6 Plan: 1996 Update (Bellevue), Planning Commission meeting minutes | August 8, 1996 | yes | https://www.nashville.gov/sites/default/files/2021-10/Planning-Minutes-1996-08-08.pdf |
| Bellevue_Subarea6_2002Update_2003-02-13 | Bellevue Community Plan: 2002 Update, Planning Commission staff report | February 13, 2003 | yes | https://www.nashville.gov/sites/default/files/2021-10/Planning-February-13-2003-Staff-reports.pdf |
| Bellevue_Subarea6_2011Update_2012-01-26 | Bellevue Community Plan: 2011 Update, Planning Commission meeting minutes | January 26, 2012 | yes | https://www.nashville.gov/sites/default/files/2021-09/January-26-2012-Minutes.pdf |
| WestNashville_Subarea7_1999Update_2000-01-20 | Subarea 7 Plan: 1999 Update (West Nashville), Planning Commission meeting minutes | January 20, 2000 | yes | https://www.nashville.gov/sites/default/files/2021-10/Planning-Minutes-2000-01-20.pdf |
| WestNashville_Subarea7_2009Update_2009-07-23 | West Nashville Community Plan: 2009 Update, Planning Commission meeting minutes | July 23, 2009 | yes | https://www.nashville.gov/sites/default/files/2021-09/090723m.pdf |
| GreenHillsMidtown_Subarea10_2005Update_2005-07-28 | Green Hills-Midtown Community Plan: 2005 Update, Planning Commission staff report | July 28, 2005 | yes | https://www.nashville.gov/sites/default/files/2021-09/050728sr.pdf |
| Total |  |  |  |  |
| All figures are excerpted verbatim from text extracted from the official PDFs at source_url, retrieved 2026-10-21. verify column: "verified" = excerpt matched on the stated page by script; "verified_by_hand" = matched manually (chart labels or text broken by a graphic). Notes flagged INCONSISTENT mark conflicts within or across documents. "verified_ocr" = matched against Tesseract OCR of an archival scan (1973 NEA, 1980 General Plan). |  |  |  |  |
| Round 2 (2026-10-21): pdf_page is the PDF page index. For the Appendix, PDF page = printed A-number. For the 2026 Update, printed page = PDF page minus 9. For the Open Space Plan, printed page = PDF page minus 5 on odd text pages. Pages were extracted fresh from the PDFs downloaded from source_url (Appendix and 2026 Update byte-identical to nashville.gov copies). |  |  |  |  |

### About the 12 Planning Commission records (reviews/2026-12-14-community-plans-pre2015/SECOND-CORPUS/README.md, opening section)

# Second corpus: pre-2015 community plan versions

This folder is the second corpus of community plans, kept apart from the main research set. Per Ian (December 14, 2026), nothing here is counted in, compared to, or merged with the main set of 19 recommendations, 216 times, 13 documents since 1973. It reports only what these 12 plan records say.

## What the corpus is

- **Named:** 17 Planning Commission adopted versions of six Highland Rim community plans, 1990 to 2012 (from WP-010).
- **Found:** 12 records, 463 PDF pages, in `../sources/`. Eight are meeting minutes and four are staff reports.
- **Not found online:** 5 original versions (1990 to 1994). Not checked; see Limits.
- **These are adoption records, not the plans themselves.** They summarize each plan. A topic missing here may still be in the full plan.

