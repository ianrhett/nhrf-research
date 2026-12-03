"""Park Board Policy 3000.45 (October 2026 manual), the 2002 Parks and Greenways Master Plan and its July 2008 update.

Usage: python3 parks_plans_policy_add.py <repo_root> [--write]
Reads the archived PDFs in <repo_root>/data/archive/. Every excerpt is rechecked word for word against the text of
its stated PDF page (for a passage that runs over a page break, both pages, as "Chapter 4 p35-36"). The script
exits without writing on any miss, duplicate, or unexpected Sources row. Without --write it only checks.
Text comparison changes whitespace only and joins words broken by a hyphen at a line end (the hyphen kept or dropped,
either accepted); quotation marks and every other character must match exactly.
All three documents stay counted = no. After --write: nothing else to run (no counted number moves).

pdf_page for the 2002 plan names the file and its PDF page, for example "Chapter 4 p31"; the plan is 11 files.
"""
import csv, re, subprocess, sys
import openpyxl
from copy import copy

ROOT = sys.argv[1]
ARC = f'{ROOT}/data/archive'
CDIR = f'{ROOT}/data'
XLSX = f'{CDIR}/NHRF_Recommendations.xlsx'

POL = 'Park_Board_Policy_3000.45_2026'
P02 = 'Parks_Greenways_Master_Plan_2002'
P08 = 'Parks_Greenways_Master_Plan_2008_Update'
POL_URL = 'https://www.nashville.gov/sites/default/files/2026-10/Metro-Board-of-Parks-Policy-Manual-OCTOBER-2026.pdf?ct=1791477105'
WB = 'https://web.archive.org/web/20100528142000id_/http://www.nashville.gov/parks/pdfs/master/'
U08 = 'https://web.archive.org/web/20121117064952id_/http://nashville.gov/parks/docs/masterplan/MasterPlanUpdateJuly2008.pdf'
PART = {'Intro': 'Intro', 'Summary': 'Summary', 'Contents': 'Contents', 'Chapter 1': 'Chapter_1', 'Chapter 2': 'Chapter_2',
        'Chapter 3': 'Chapter_3', 'Chapter 4': 'Chapter_4', 'Chapter 5': 'Chapter_5',
        'Appendix A': 'Appendix_A', 'Appendix B': 'Appendix_B', 'Appendix C': 'Appendix_C'}


def locate(doc, pdf_page):
    """-> (pdf path, [page numbers]) for a row."""
    if doc == POL:
        return f'{ARC}/{POL}.pdf', [int(pdf_page)]
    if doc == P08:
        a, b = re.fullmatch(r'(\d+)(?:-(\d+))?', pdf_page).groups()
        return f'{ARC}/{P08}_July2008.pdf', list(range(int(a), int(b or a) + 1))
    part, a, b = re.fullmatch(r'(.+) p(\d+)(?:-(\d+))?', pdf_page).groups()
    return f'{ARC}/{P02}_{PART[part]}.pdf', list(range(int(a), int(b or a) + 1))


def url_of(doc, pdf_page):
    if doc == POL:
        return POL_URL
    if doc == P08:
        return U08
    return WB + PART[re.fullmatch(r'(.+) p\d+(?:-\d+)?', pdf_page).group(1)] + '.pdf'


# doc, page, category, item_type, metric, value, unit, target_year, responsible_party, excerpt, notes, promise_id
LD = 'Metropolitan Government of Nashville and Davidson County'
BPR = 'Metropolitan Board of Parks and Recreation'
ROWS = [
    # ---- Policy 3000.45 and other policies in the October 2026 manual (PDF page; manual page in notes) ----
    (POL, '76', 'open_space', 'recommendation', 'No net loss of open space in Metro Parks after 2012 (per the 2011 Open Space Plan)', None, None, '2012', BPR,
     'As per the 2011 Open Space Plan there should be no net loss of open Space in Metro Parks after 2012.',
     'Policy 3000.25 item 4, manual page P.25. Same ask as Nashville_Open_Space_Plan_2011 p31 (No Net Loss of Open Space policy by 2012). "Should", not "shall".', 'P09'),
    (POL, '76', 'land_acquisition', 'recommendation', 'Park Board committee to evaluate acquisition and disposition of park property', None, None, None, BPR,
     'The Park Board should establish a committee to evaluate all requests for acquisition and disposition of park property.',
     'Policy 3000.25 item 1, manual page P.25. The committee is chaired by the Planning Commission representative on the Parks Board (same item).', None),
    (POL, '7', 'land_acquisition', 'definition', 'Board recommends to Council the sale of surplus parkland, condemnation for park land and acceptance of gifts of land', None, None, None, BPR,
     'It shall recommend to the Council (a) the sale of any lands owned by the Metropolitan Government and no longer needed for such purposes (b) the acquisition by condemnation of any additional lands needed for park or recreation purposes, and (c) the acceptance of any gift of lands offered for park and recreation purposes and useful for such purposes.',
     'Section 1000.2 item 5 (Powers and Duties of the Board), manual page 2. The next sentence requires the Board to cooperate closely with the Planning Commission on acquisition and disposition.', None),
    (POL, '107', 'tree_canopy', 'definition', 'Public art in parks generally not to require removal of landscaping or trees', None, None, None, BPR,
     'Public art installations generally shall not necessitate the removal of existing features, landscaping, or trees.',
     'Policy 3000.42 item I.D (approved June 3, 2008), manual page P.42. "Generally": exceptions are allowed.', None),
    (POL, '112', 'habitat_natural_area', 'commitment', 'Board policy to formally designate qualifying park land as Designated Natural Areas, protected in perpetuity', None, None, None, BPR,
     'It is the Policy of the Metropolitan Nashville Board of Parks and Recreation to formally designate qualifying park land as Designated Natural Areas (DNA) that will recognize the value of habitat conservation, human access to wild places, and help ensure that these areas are protected in perpetuity.',
     'Policy 3000.45, approved August 4, 2026, manual page P.45. Opening statement of the policy.', 'P13'),
    (POL, '112', 'habitat_natural_area', 'status_claim', 'Purpose: designation is in fulfillment of countywide parks master plan recommendations', None, None, None, BPR,
     'In fulfillment of countywide parks master plan recommendations, to designate qualifying park land as Designated Natural Areas (DNA).',
     'Policy 3000.45 section 1 (Purpose). Names no plan. The 2017 Plan to Play (p230, local natural area designation recommended in the 2002 plan) and the 2002 plan Chapter 4 p30 (Objective 3.5) ask for the same designation.', None),
    (POL, '112', 'habitat_natural_area', 'commitment', 'Objective: adopt policies that provide protection for natural areas', None, None, None, BPR,
     'Adopt policies that provide protection for natural areas.',
     'Policy 3000.45 section 2 (Objectives), item C.', None),
    (POL, '112', 'habitat_natural_area', 'definition', 'Definition of a Designated Natural Area', None, None, None, BPR,
     'A tract of park land possessing scenic, ecological, geological, historical, archeological, and/or recreational value which provides significant habitat for native plants and animals, provides land and open space for passive recreational opportunities and is worthy of restoration, protection and preservation.',
     'Policy 3000.45 section 3. Compare Plan_to_Play_2017_Full_Plan p422 (the definition in the Natural Resource Management Plan appendix).', None),
    (POL, '113', 'habitat_natural_area', 'commitment', 'Inventory of rare species, caves, wetlands and old growth forest tracts at candidate natural area sites', None, None, None, 'Natural Resources Division',
     'Staff will conduct and compile inventories that document the presence and condition of biological resources including rare, threatened and endangered species; unique ecological features such as caves, wetlands, and old growth forest tracts; and historic, archaeological, geological and scenic resources.',
     'Policy 3000.45 section 4 (Assessment Process and Criteria for Qualification).', None),
    (POL, '113', 'policy_mechanism', 'definition', 'Areas with active recreational facilities to be excluded from Designated Natural Area boundaries', None, None, None, BPR,
     'Areas containing active recreational facilities such as habitable buildings, sports fields and courts, playgrounds, dog parks, swimming pools, golf courses, fitness stations, splashpads, large event facilities, and similar developed features should be excluded from the boundaries of a DNA.',
     'Policy 3000.45 section 4. "Should", not "shall". Allowable new development and uses are given in tables on PDF pages 114 and 115 (not entered: table cells).', None),
    (POL, '113', 'habitat_natural_area', 'definition', 'Level One Designated Natural Area: exceptional diversity, undisturbed natural features', None, None, None, BPR,
     'Level One: Exhibits exceptional diversity and contains undisturbed natural features and intact native plant and animal communities.',
     'Policy 3000.45 section 4. Two DNA levels.', None),
    (POL, '113', 'habitat_natural_area', 'definition', 'Level Two Designated Natural Area: significant features, fragmented communities', None, None, None, BPR,
     'Level Two: Exhibits significant ecological, natural and recreational features and contains fragmented native plant and animal communities.',
     'Policy 3000.45 section 4. Two DNA levels.', None),
    (POL, '113', 'policy_mechanism', 'definition', 'Protections, allowable uses and policy governed by each site management plan', None, None, None, BPR,
     'Ultimate protections, allowable uses and policy will be governed by the management objective for each site as determined in its individual management plan.',
     'Policy 3000.45 section 4. The tables on PDF pages 114 and 115 state intent only; the individual plan governs.', None),
    (POL, '116', 'policy_mechanism', 'definition', 'Designation process: staff recommendation to the Director, then Parks Board approval', None, None, None, BPR,
     'Upon consensus among internal subject matter experts that a property exhibits sufficient characteristics of the DNA definition, and that designation is consistent with the mission of Metro Parks and in the public interest, a recommendation will be made to the Director of Parks for authorization to be submitted for approval to the Parks Board.',
     'Policy 3000.45 section 5. The "recommendation" is a staff step within Metro Parks, not a recommendation addressed to others.', None),
    (POL, '116', 'policy_mechanism', 'definition', 'Boundary changes or de-listing of a Designated Natural Area require Park Board approval', None, None, None, BPR,
     'Proposed amendments to the boundaries, or de-listing of a DNA shall be set forth in detail, together with the reason(s) for the change, and require the approval of the Park Board.',
     'Policy 3000.45 section 5.', None),
    (POL, '116', 'habitat_natural_area', 'commitment', 'Staff to enter Designated Natural Area boundaries in Metro GIS', None, None, None, 'Metro Parks staff',
     'Upon designation, staff will enter DNA geographic boundaries in to Metro’s GIS mapping record',
     'Policy 3000.45 section 6. The words "in to" are as printed (a line break falls between them on the page).', None),
    (POL, '116', 'habitat_natural_area', 'commitment', 'Management plan for each Designated Natural Area', None, None, None, 'Natural Resources Division',
     'The Natural Resources Division, in collaboration with the Maintenance and Planning divisions and others as appropriate, will develop a management plan for each DNA.',
     'Policy 3000.45 section 6. Same ask as Plan_to_Play_2017_Full_Plan p423 (individual management plan for each designated natural area).', 'P13'),

    # ---- 2002 plan, Introduction and Executive Summary ----
    (P02, 'Chapter 1 p1', 'open_space', 'commitment', 'Master Plan to guide the system and help protect natural and cultural resources and open spaces countywide', None, None, None, LD,
     'The Master Plan will guide future development of the parks and greenways system to meet the changing recreation needs of Nashville and Davidson County residents and will help to protect important natural and cultural resources and valuable open spaces throughout the County.',
     'Section 1.0 Introduction. Cover of the plan reads "November 2002".', 'P19'),
    (P02, 'Chapter 1 p1', 'forest_protection', 'baseline', 'Forest and woodland around stream corridors buffers streambanks, slows runoff and filters pollutants', None, None, None, None,
     'Conservation of forest and woodland areas around stream corridors provides important buffers that help prevent erosion of streambanks, slow the rate of stormwater runoff, and improve the cleanliness of water bodies by filtering pollutants from water flowing from rooftops and across paved areas',
     'Section 1.1 (benefits of parks and greenways: water quality and stormwater management).', None),
    (P02, 'Chapter 1 p1', 'tree_canopy', 'baseline', 'Trees and vegetation in parks filter air pollutants and absorb carbon dioxide', None, None, None, None,
     'Trees and other vegetation in parks improve air quality by filtering pollutants from the air and absorbing carbon dioxide and other gases that may contribute to global warming.',
     'Section 1.1 (benefits of parks and greenways: air quality).', None),
    (P02, 'Summary p3', 'open_space', 'target', 'Minimum 17.5 acres of parkland per 1,000 residents', '17.5', 'acres per 1,000 residents', None, 'Metro Parks',
     'The plan recommends maintaining a minimum ratio of 17.5 acres of parkland per 1,000 residents.',
     'Executive Summary. The page gives the 2002 ratio as 19.9 acres per 1,000 residents. The four park standards in Chapter 4 Action 1.1.1 sum to 17.5.', 'P09'),
    (P02, 'Summary p3', 'land_acquisition', 'baseline', 'Deficit of about 2,000 acres of parkland by 2020 without additional parkland', '2000', 'acres', '2020', None,
     'Based on population projections, without additional parkland Nashville will have a deficit of roughly 2,000 acres of parkland by the year 2020.',
     'Executive Summary.', None),
    (P02, 'Summary p3', 'open_space', 'baseline', 'Parkland 3.3 percent of land area against a national average of 7.7 percent', '3.3', 'percent of land area', None, None,
     'More significantly, parkland as a percentage of land area (3.3%) ranks well below the national average of 7.7% for major cities.',
     'Executive Summary. National figure is for major cities, from a Trust for Public Land source cited in the footnote.', None),
    (P02, 'Summary p4', 'land_acquisition', 'target', 'Add 2,000 acres of new parkland', '2000', 'acres', None, 'Metro Parks',
     'Adding 2,000 acres of new parklands',
     'Executive Summary, "additional highlights of the plan". The plan is written for the next 20 years; no year is given for this item.', 'P09'),
    (P02, 'Summary p4', 'greenways', 'target', 'Build greenway system to nearly 200 miles of greenway trails', '200', 'miles', None, 'Metro Parks',
     'Building the greenway system to link parks, neighborhoods, and schools, ultimately achieving nearly 200 miles of greenway trails',
     'Executive Summary. Chapter 4 p43 gives 210 miles for the same system.', None),
    (P02, 'Summary p4', 'greenways', 'target', 'All residents within 2 miles of a greenway', '2', 'miles', None, 'Metro Parks',
     'All residents within 2 miles of a greenway',
     'Executive Summary, under "A major goal of the plan is to provide green space and recreational opportunities to better serve neighborhoods".', None),

    # ---- 2002 plan, Chapter 2 existing system ----
    (P02, 'Chapter 2 p1', 'habitat_natural_area', 'baseline', 'Four regional parks over 500 acres hold large undisturbed tracts that protect habitat', None, None, None, None,
     'These parks provide large undisturbed tracts of land that are important for the protection of wildlife habitats and ecological communities and that provide passive use recreation experiences, including hiking and picnicking.',
     'Section 2.1.1 A, regional parks of more than 500 acres (the paragraph names four large regional parks).', None),
    (P02, 'Chapter 2 p4', 'greenways', 'baseline', 'Potential 210 miles of greenways in Davidson County', '210', 'miles', None, None,
     'There are potentially 210 miles of greenways within Nashville-Davidson County.',
     'Section 2.1.2.', None),
    (P02, 'Chapter 2 p4', 'greenways', 'status_claim', '13.8 miles of greenway trails constructed by 2002', '13.8', 'miles', None, None,
     'Of this total, 13.8 miles of trails have been constructed, much of which is located in the Shelby Bottoms Greenway',
     'Section 2.1.2. The next sentence expects another 19 miles by 2003.', None),
    (P02, 'Chapter 2 p8', 'habitat_natural_area', 'status_claim', 'Seven-Mile Creek corridor designated worthy of conservation by the State and environmental groups', None, None, None, 'State of Tennessee; environmental organizations',
     'This corridor has also been designated as worthy of conservation by the State and various environmental organizations because of the presence of many rare plants and animals.',
     'Section 2.1.2, Seven-Mile Creek Greenway.', None),
    (P02, 'Chapter 2 p9', 'habitat_natural_area', 'baseline', 'Harpeth River among the most ecologically diverse rivers in Tennessee', None, None, None, None,
     'The Harpeth River is considered one of the most ecologically diverse rivers within Tennessee.',
     'Section 2.1.2, Harpeth River Greenway.', None),
    (P02, 'Chapter 2 p10', 'habitat_natural_area', 'status_claim', 'Mill Creek corridor identified as worthy of conservation; endangered Nashville Crawfish', None, None, None, 'State of Tennessee; environmental groups',
     'Due to the abundant wildlife found within the corridor, the State of Tennessee and various environmental groups have identified Mill Creek as important environmental resource that is worthy of conservation. The most significant of these is the endangered Nashville Crawfish.',
     'Section 2.1.2, Mill Creek Greenway.', None),
    (P02, 'Chapter 2 p11', 'open_space', 'baseline', 'Beaman Park is 1,500 acres', '1500', 'acres', None, None,
     'Beaman Park is a 1,500-acre park located within Subarea 3 along the border of Subarea 1.',
     'Section 2.1.2.', None),
    (P02, 'Chapter 2 p11', 'habitat_natural_area', 'status_claim', 'Beaman Park home to rare plants and animals; identified as worthy of conservation', None, None, None, 'State of Tennessee; environmental organizations',
     'It is home to many rare plants and animals and has been identified by the State of Tennessee and various environmental organizations as worthy of conservation.',
     'Section 2.1.2, Beaman Park paragraph ("It" is Beaman Park).', None),

    # ---- 2002 plan, Chapter 3 needs ----
    (P02, 'Chapter 3 p11', 'open_space', 'baseline', 'Population growth to 2020 creates need for more parks, open space and greenways', None, None, '2020', None,
     'The growth in population will result in a corresponding need for additional parks, open space, facilities, and greenways.',
     'Section 3.2.2.', None),
    (P02, 'Chapter 3 p11', 'open_space', 'baseline', 'Regional park surplus of nearly 1,150 acres in 2000', '1150', 'acres', '2000', None,
     'In the year 2000, the system-wide surplus of Regional Parks was nearly 1,150 acres.',
     'Section 3.2.2 C.', None),
    (P02, 'Chapter 3 p11', 'open_space', 'baseline', 'Regional park surplus projected to become a deficit of about 250 acres by 2020', '250', 'acres', '2020', None,
     'By the year 2020, the system-wide surplus is projected to shift to a deficit of approximately 250 acres',
     'Section 3.2.2 C (Table 3-14).', None),
    (P02, 'Chapter 3 p14', 'open_space', 'baseline', 'Every park category projected in deficit by 2020', None, None, '2020', None,
     'Every category of parks – neighborhood/mini-parks, community parks, and regional parks – is anticipated to be in a deficit situation by 2020.',
     'Section 3.2.3.', None),
    (P02, 'Chapter 3 p18', 'habitat_natural_area', 'status_claim', 'Greenways and preservation of parklands and natural areas drew the most public comments', None, None, None, None,
     'Greenways and preservation of existing parklands and natural areas represented the most significant percentage of comments made.',
     'Section 3.4, of 1,140 comments recorded at the public meetings.', None),

    # ---- 2002 plan, Chapter 4 plan for the future ----
    (P02, 'Chapter 4 p1', 'habitat_natural_area', 'commitment', 'Mission: a network of parks and greenways that preserves and protects the region’s natural resources', None, None, None, BPR,
     'It is the mission of the Metropolitan Board of Parks and Recreation to provide every citizen of Nashville and Davidson County with an equal opportunity for safe recreational and cultural activities within a network of parks and greenways that preserves and protects the region’s natural resources',
     'Section 4.1, Mission Statement. Repeated on slide 3 of the 2008 update.', 'P19'),
    (P02, 'Chapter 4 p1', 'habitat_natural_area', 'commitment', 'Vision: parks and greenways system helps protect sensitive natural resources', None, None, None, BPR,
     'The parks and greenways system will benefit the community by helping to stabilize and enhance neighborhoods and historic places, to protect sensitive natural resources, to link adjacent neighborhoods, and to promote community interaction.',
     'Section 4.1, Vision for the Future.', 'P19'),
    (P02, 'Chapter 4 p7', 'land_acquisition', 'recommendation', 'Acquire parkland that connects to parks in adjacent counties', None, None, None, 'Metro Parks',
     'Where possible, acquire parkland that will enable connections to parks and recreation facilities in adjacent counties',
     'Action 1.4.2.', None),
    (P02, 'Chapter 4 p8', 'green_infrastructure', 'recommendation', 'Coordinate park, greenway and open space planning with Metro Water Services stormwater', None, None, None, 'Metro Parks; Metro Water Services',
     'Aggressively pursue coordinated park and greenway planning efforts with the Metro Water Services Department / Stormwater Division in order to strengthen the mutual benefit of multi-functional park, greenways, and open space',
     'Action 1.5.3.', None),
    (P02, 'Chapter 4 p9', 'greenways', 'target', 'Greenway within two miles of all neighborhoods, centers and core areas', '2', 'miles', None, 'Metro Parks',
     'Develop a greenway within two miles of all neighborhoods, centers and core areas within Davidson County',
     'Action 1.6.3, second bullet.', None),
    (P02, 'Chapter 4 p27', 'land_acquisition', 'recommendation', 'System for effectively acquiring land to meet the Master Plan objectives', None, None, None, 'Metro Parks',
     'Develop a clear system for effectively acquiring lands to meet the objectives of the Metropolitan Parks and Greenways Master Plan',
     'Objective 3.4.', None),
    (P02, 'Chapter 4 p27', 'land_acquisition', 'recommendation', 'Mechanisms to capitalize on unique or limited land acquisition opportunities', None, None, None, LD,
     'Develop mechanisms within Metropolitan Government to capitalize on unique or limited opportunities for land acquisition when property meets criteria listed in Action 3.4.5.',
     'Action 3.4.2. Similar ask to Nashville_Open_Space_Plan_2011 p30 (department responsible for identifying strategic parkland acquisitions); grouping is a judgment.', 'P08'),
    (P02, 'Chapter 4 p28', 'land_acquisition', 'recommendation', 'Checklist for assessing properties for acquisition, including natural resource value', None, None, None, 'Metro Parks',
     'Utilize the following checklist of factors in assessing the suitability of properties for acquisition in three categories: local (neighborhood and community), regional, and greenways',
     'Action 3.4.5. The checklists (pp28-30) include riparian corridor, 100-year floodplain, steep slopes, wetlands, rare species and productive woodlands; they are lists and are not entered separately.', None),
    (P02, 'Chapter 4 p30', 'habitat_natural_area', 'recommendation', 'Establish a Designated Natural Areas Program', None, None, None, 'Metro Parks',
     'Establish a “Designated Natural Areas Program” within the parks and greenways system to identify, protect, preserve, and provide stewardship for our local natural biological diversity and heritage, significant natural communities and features, and scenic beauty',
     'Objective 3.5. Plan to Play 2017 p230 says a local natural area designation from the 2002 plan was never implemented.', 'P13'),
    (P02, 'Chapter 4 p30', 'habitat_natural_area', 'recommendation', 'Natural Areas Program Committee appointed by the Director', None, None, None, 'Director of the Parks and Recreation Department',
     'Establish a Natural Areas Program Committee (NAPC), appointed by the Director of the Parks and Recreation Department',
     'Action 3.5.1.', 'P13'),
    (P02, 'Chapter 4 p31', 'habitat_natural_area', 'recommendation', 'Identify sites worthy of natural area designation, inventory them and write management plans', None, None, None, 'Natural Areas Program Committee',
     'Direct the NAPC to identify the parks, sections of parks, and specific sites that are worthy of natural areas designation. Inventory the flora, fauna, and other natural features of these areas, and develop management plans for appropriate protection and stewardship.',
     'Action 3.5.2.', 'P13'),
    (P02, 'Chapter 4 p31', 'habitat_natural_area', 'recommendation', 'Potential natural areas: Warner Parks, Beaman Park, Peeler Park, Bells Bend, Shelby Bottoms', None, None, None, 'Natural Areas Program Committee',
     'Potential natural areas for consideration include but are not limited to the Warner Parks, Beaman Park, Peeler Park, Bells Bend, and Shelby Bottoms.',
     'Action 3.5.2, second paragraph.', 'P13'),
    (P02, 'Chapter 4 p31', 'habitat_natural_area', 'recommendation', 'Seek natural area designation for habitats and other state and federal recognition', None, None, None, 'Metro Parks',
     'Seek natural area designation for appropriate habitats and consider other state and federal recognition that would aid in protection',
     'Action 3.5.3.', 'P13'),
    (P02, 'Chapter 4 p31', 'habitat_natural_area', 'recommendation', 'Assign staff to oversee resource management of designated natural areas', None, None, None, 'Metro Parks',
     'Assign responsibilities to specific staff to oversee the resource management, programming, and other business of the designated natural areas.',
     'Action 3.5.4.', 'P13'),
    (P02, 'Chapter 4 p31', 'habitat_natural_area', 'recommendation', 'Designate the natural resource manager', None, None, None, 'Metro Parks',
     'Designate the natural resource manager',
     'Action 3.5.5. Not grouped: a staff position, not the designation or management of areas.', None),
    (P02, 'Chapter 4 p35', 'open_space', 'commitment', 'Goal 6: network of public and private open space complementing the public parks and greenways', None, None, None, BPR,
     'Encourage development of a network of public and private open space throughout Nashville and Davidson County that complements the network of public parks and greenways owned by the Metropolitan Board of Parks and Recreation',
     'Goal 6, Regional Open Space System. Chapter 4 p2 gives the goal without "public and private".', 'P18'),
    (P02, 'Chapter 4 p35', 'open_space', 'recommendation', 'Identify and preserve open space to protect natural, cultural and historic resources', None, None, None, 'Metro Parks',
     'Identify and preserve open space areas to protect valuable natural, cultural, and historic resources and provide critical linkages in the greenway system',
     'Objective 6.1.', 'P18'),
    (P02, 'Chapter 4 p35', 'habitat_natural_area', 'recommendation', 'Comprehensive survey of habitats, plants and animals in Davidson County', None, None, None, 'Metro Parks with State and Federal agencies, universities and non-profits',
     'Strengthen the partnership with State and Federal agencies, local universities and environmental non-profits groups to develop a comprehensive survey of habitats, plants and animals within Davidson County',
     'Action 6.1.1.', None),
    (P02, 'Chapter 4 p35', 'open_space', 'recommendation', 'Evaluation process to prioritize significant areas for protection', None, None, None, 'Metro Parks',
     'Develop an evaluation process to prioritize for protection the areas that have been identified as having environmental, cultural or historical significance',
     'Action 6.1.2.', None),
    (P02, 'Chapter 4 p35', 'land_acquisition', 'recommendation', 'Actively seek to protect the highest priority parcels', None, None, None, 'Metro Parks',
     'Actively seek to protect the highest priority parcels (see Action 6.1.2)',
     'Action 6.1.3. Grouping with P08 is a judgment: the parcels are those found significant under Action 6.1.2, not named as natural land.', 'P08'),
    (P02, 'Chapter 4 p35', 'policy_mechanism', 'recommendation', 'Partner with land trusts to secure conservation easements on high priority sites', None, None, None, 'Metro Parks with land trusts',
     'Engage in partnerships with various land trusts, such as the Land Trust for Tennessee, Tennessee Parks and Greenways Foundation, The Nature Conservancy, Greenways for Nashville, and/or other private organizations, in order to secure conservation easements or cooperative management agreements on high priority sites identified in Action 6.1.2 where direct purchase by Metro, or where agreements between landowners and Metro, are not possible',
     'Action 6.1.4.', 'P11'),
    (P02, 'Chapter 4 p35', 'land_acquisition', 'recommendation', 'Explore a land bank or land trust if existing land trusts cannot act', None, None, None, 'Metro Parks',
     'Explore the establishment of a land bank or land trust to undertake the role envisioned in Action 6.1.4 if existing land trusts serving the Nashville / Davidson County area are not able to do so',
     'Action 6.1.5.', None),
    (P02, 'Chapter 4 p35-36', 'habitat_natural_area', 'recommendation', 'Multi-county habitat and water quality protection programs for shared watersheds', None, None, None, 'Metro Parks with neighboring counties',
     'Work with the neighboring counties of Robertson, Cheatam, Williamson, Rutherford, Wilson, and Summer to develop habitat and water quality protection programs for multi-county watersheds that effect Nashville-Davidson County, including the watersheds of Sycamore Creek, the Cumberland River, Stones River, Mill Creek, the Harpeth River, and the South Harpeth River',
     'Action 6.1.7, runs over the page break. County names ("Cheatam", "Summer") are as printed. Same ask as NashvilleNext_Vol4_Actions p78 (regional efforts with upstream counties); grouping is a judgment.', 'P12'),
    (P02, 'Chapter 4 p36', 'floodplain_stream', 'recommendation', 'Revise Stormwater Management Manual for more protection of 100-year floodplain land', None, None, None, 'Metro Water Services',
     'Explore preparation and adoption of revisions to the Metro Nashville-Davidson County Stormwater Management Manual that provides increased levels of protection (over existing regulations) for lands within the 100-year floodplain',
     'Action 6.1.8.', None),
    (P02, 'Chapter 4 p36', 'floodplain_stream', 'recommendation', 'Advocate larger stormwater buffers and stronger buffer easement rules', None, None, None, 'Metro Parks',
     'Advocate increasing stormwater buffer requirements in the Metro Nashville-Davidson County Stormwater Management Manual, and work to strengthen the buffer easement regulations',
     'Action 6.1.9.', None),
    (P02, 'Chapter 4 p36', 'habitat_natural_area', 'recommendation', 'Park development plans sensitive to the function of natural systems', None, None, None, 'Metro Parks',
     'Ensure that Metro Parks development plans are sensitive to the function of natural systems in specific parks',
     'Action 6.2.1.', 'P17'),
    (P02, 'Chapter 4 p36', 'habitat_natural_area', 'recommendation', 'Preserve ecologically unique areas such as the Cedar Glades', None, None, None, 'Metro Parks',
     'Lead or assist in the preservation of ecologically unique areas (containing specific flora or fauna) or ecosystems (containing habitats that support complex flora and fauna interactions) within and outside of the Metro system, such as the Cedar Glades.',
     'Action 6.2.2.', 'P15'),
    (P02, 'Chapter 4 p36', 'open_space', 'recommendation', 'Encourage private protection of open space in Davidson County', None, None, None, 'Metro Parks',
     'Encourage private protection of open space in Davidson County',
     'Objective 6.3.', None),
    (P02, 'Chapter 4 p37', 'policy_mechanism', 'recommendation', 'Advocate Conservation Development and educate Codes, Planning, Public Works and Water Services staff', None, None, None, 'Metro Parks',
     'Advocate the use of Conservation Development and other techniques in land development, and work with Codes, Planning, Public Works and Water Services to educate their staff about the benefits of such developments',
     'Action 6.3.4. The plan defines Conservation Development as clustering with permanently protected open space.', 'P05'),
    (P02, 'Chapter 4 p37', 'policy_mechanism', 'recommendation', 'Advocate changing development ordinances to permit Conservation Development', None, None, None, 'Metro Parks',
     'Advocate the modification of existing development ordinances to permit Conservation Development',
     'Action 6.3.5. Advocacy to permit the option, not a requirement.', 'P05'),
    (P02, 'Chapter 4 p37-38', 'policy_mechanism', 'recommendation', 'Explore transfer of development rights and purchase of development rights for sensitive lands', None, None, None, 'Metro Parks with Metro Planning Department',
     'In coordination with the Metro Planning Department, explore the use of transfer of development rights (TDR) and purchase of development rights (PDR) techniques as potential methods for encouraging sensitive lands protection through private development',
     'Action 6.3.8, runs over the page break.', 'P11'),
    (P02, 'Chapter 4 p38', 'open_space', 'recommendation', 'Explore incentives for developers to provide parks and open space', None, None, None, 'Metro Parks with Metro Planning Department',
     'Explore, in coordination with the Metro Planning Department, the potential for incentives that encourage developers to include the provision of significant parks and open space as part of the development process',
     'Action 6.3.9.', None),
    (P02, 'Chapter 4 p43', 'greenways', 'target', '210-mile connected greenway system from 27 projects over 25 years', '210', 'miles', '2027', 'Metro Parks',
     'Implementation of the 27 projects over the next 25 years will result in a 210-mile coordinated, connected and continuous system of greenways, paths and trails throughout Davidson County.',
     'Section 4.3.2: 16 projects in the first ten years and 11 more from 2012 to 2027. The Executive Summary says nearly 200 miles.', None),
    (P02, 'Chapter 4 p43', 'funding', 'funding_estimate', 'Estimated capital cost of all greenway projects over 25 years', '176000000', 'USD', '2027', 'Metro Parks',
     'The total estimated capital cost of all of the projects proposed over the next 25 years is $ 176 million.',
     'Section 4.3.2, 2002 constant dollars (Table 4-2).', None),
    (P02, 'Chapter 4 p43', 'funding', 'funding_estimate', 'Additional parkland acquisition cost over ten years', '10600000', 'USD', '2012', 'Metro Parks',
     'Additional parkland acquisition costs are estimated at $ 10.6 million over the next ten years.',
     'Section 4.3.2, 2002 constant dollars (Table 4-2 lists New Parks at $25,000,000 over all years).', 'P09'),
    (P02, 'Chapter 4 p43', 'land_acquisition', 'recommendation', 'Parkland acquisition necessary to meet the recommended level of service', None, None, None, 'Metro Parks',
     'Parkland acquisition is necessary for Metro Parks to meet the recommended level of service for the anticipated population growth over the next 20 years.',
     'Section 4.3.2.', 'P09'),

    # ---- 2002 plan, Appendix A design guidelines ----
    (P02, 'Appendix A p44', 'habitat_natural_area', 'recommendation', 'Natural corridors worthy of conservation may be left in their natural state without trails', None, None, None, 'Metro Parks',
     'Some natural areas will be so environmentally important or historically significant that the open space may be deemed Worthy of Conservation. Natural corridors may thereby be designated as part of Metro’s open space planning and be left in their natural states, without trail development.',
     'Appendix A 4.3.4 (design guidelines for greenways). "May", not "shall".', None),
    (P02, 'Appendix A p48', 'forest_protection', 'recommendation', 'Limit soil disturbance, grading and clearing for trail routes', None, None, None, 'Metro Parks',
     'Efforts should be made to limit the amounts of native soil disturbance, grading and clearing required to implement a trail route.',
     'Appendix A 4.5 (site preservation and landscape planting, greenways).', 'P17'),

    # ---- 2008 update (slides) ----
    (P08, '3', 'habitat_natural_area', 'commitment', 'Master Plan mission: network of parks and greenways that preserves and protects natural resources', None, None, None, BPR,
     'It is the mission of the Metropolitan Board of Parks and Recreation to provide every citizen of Nashville and Davidson County with an equal opportunity for safe recreational and cultural activities within a network of parks and greenways that preserves and protects the region’s natural resources',
     'Slide 3 "Master Plan Mission". Same wording as the 2002 plan, Chapter 4 p1.', 'P19'),
    (P08, '30', 'open_space', 'recommendation', 'Phase II of the Master Plan update: Open Space Preservation Initiative and Acquisition Strategy', None, None, None, 'Greenways division',
     'Initiate Phase II of Master Plan update through the Greenways division to include: • Open Space Preservation Initiative • Acquisition Strategy',
     'Recommendations slide. Excerpt includes the two bullet marks as printed. Three further bullets on the slide (funding mechanisms, sidewalks and bikeways, blueways) are not entered.', None),
]

SOURCES = {
    P02: dict(
        title='Metropolitan Parks and Greenways Master Plan (Nashville and Davidson County; Mayor Bill Purcell; consultant Wallace Roberts & Todd), eleven text parts and eleven map sheets',
        date='November 2002 (cover). Approved by the Park Board 9/3/2002 and by the Metropolitan Planning Commission 9/12/2002 (Resolution No. 2002-323); a 2008 news release says the Park Board adopted it in November 2002',
        status='Adopted (Planning Commission minutes of 9/12/2002 record approval; the adoption date differs between sources)',
        pages=198,
        url='https://web.archive.org/web/20110222202650/http://www.nashville.gov/parks/about/facilitydev/master_plan.asp',
        reason='Read in full and entered in the workbook, but not counted: it is held out of the published counts until the project decides whether to include it.',
        note='Text parts archived under data/archive/ (198 PDF pages; 11 map sheets not stored, fingerprints in sources/MANIFEST.csv). Part file URLs: web.archive.org/web/20100528142000id_/http://www.nashville.gov/parks/pdfs/master/NAME.pdf.'),
    P08: dict(
        title='2008 Master Plan Update, Nashville and Davidson County Metropolitan Parks and Greenways Master Plan (Mayor Karl Dean; presentation slides, July 2008)',
        date='July 2008 (accepted by the Park Board in July 2008, per Metro’s archived Master Plan page)',
        status='Accepted by the Park Board (secondary source: Metro’s archived web page; no Board minutes read)',
        pages=32,
        url=U08,
        reason='Read in full and entered in the workbook, but not counted: it is held out of the published counts until the project decides whether to include it. It is a 32-slide presentation, and its acceptance is shown only by Metro’s web page.',
        note='Archived under data/archive/. Board minutes for July 2008 not yet obtained.'),
    POL: dict(
        title='Metro Board of Parks and Recreation Policy Manual (October 2026), including Policy 3000.45: Designated Natural Areas',
        date='Policy 3000.45 approved August 4, 2026 (manual revision dated October 2026)',
        status='Adopted Board policy',
        pages=127,
        url=POL_URL,
        reason='Read in full and entered in the workbook, but not counted: it is an adopted Board policy that carries out earlier master plan recommendations, so it would be treated as an enacted rule, not as a plan; it is held out of the published counts until the project decides.',
        note=None),
}

n = lambda s: re.sub(r'\s+', ' ', s.replace('\xa0', ' ')).strip()
RAWTXT = {}


def raw(pdf, p, mode):
    k = (pdf, p, tuple(mode))
    if k not in RAWTXT:
        r = subprocess.run(['pdftotext'] + mode + ['-f', str(p), '-l', str(p), pdf, '-'], capture_output=True, text=True)
        RAWTXT[k] = '\n'.join(l for l in r.stdout.splitlines() if not re.search('[ÌÅ×²\x00-\x08\x0e-\x1f\x80-\x9f]', l))  # drop garbled running heads and feet
    return RAWTXT[k]


def variants(pdf, pages):
    out = []
    for mode in ([], ['-raw']):
        t = '\n'.join(raw(pdf, p, mode) for p in pages)
        out.append(n(t))
        out.append(n(re.sub(r'-\n', '-', t)))      # hyphen kept
        out.append(n(re.sub(r'-\n', '', t)))       # hyphen dropped
    return out


def check(r):
    doc, page, excerpt = r[0], r[1], r[9]
    pdf, pages = locate(doc, page)
    return n(excerpt) == excerpt and any(excerpt in v for v in variants(pdf, pages))


def main():
    wb = openpyxl.load_workbook(XLSX)
    have = {(x[0], str(x[1]), n(str(x[9]))) for x in wb['Commitments'].iter_rows(min_row=2, values_only=True) if x[0]}
    bad = [(r[0], r[1], r[9][:50]) for r in ROWS if not check(r)]
    bad += [('dup in file', r[0], r[1], r[9][:40]) for r in ROWS if (r[0], r[1], n(r[9])) in have]
    seen = set()
    for r in ROWS:
        k = (r[0], r[1], r[9])
        bad += [('dup in rows', r[1], r[9][:40])] if k in seen else []
        seen.add(k)
    bad += [('item_type', r[3]) for r in ROWS if r[3] not in ('recommendation', 'commitment', 'target', 'funding_estimate', 'baseline', 'status_claim', 'definition')]
    bad += [('promise', r[11]) for r in ROWS if r[11] and not re.fullmatch(r'P(0[1-9]|1[0-9])', r[11])]
    ws = wb['Sources']
    srow = {ws.cell(i, 1).value: i for i in range(2, ws.max_row + 1) if ws.cell(i, 1).value in SOURCES}
    bad += [('no Sources row', d) for d in SOURCES if d not in srow]
    bad += [('Sources row is counted', d) for d, i in srow.items() if ws.cell(i, 8).value != 'no']
    per = {}
    for r in ROWS:
        per.setdefault(r[0], []).append(r[11] or '-')
    print('rows', len(ROWS), {d: len(v) for d, v in per.items()}, 'bad', bad)
    print('promise_id', {d: {p: v.count(p) for p in sorted(set(v)) if p != '-'} for d, v in per.items()})
    if bad or '--write' not in sys.argv:
        sys.exit(1 if bad else 0)

    ws = wb['Commitments']
    last = ws.max_row
    num = lambda v: v if v is None else (int(v) if re.fullmatch(r'\d+', v) else (float(v) if re.fullmatch(r'\d+\.\d+', v) else v))
    for k, r in enumerate(ROWS, 1):
        doc, page, cat, typ, metric, val, unit, year, who, exc, notes, pid = r
        vals = [doc, page if doc == P02 or doc == P08 and '-' in page else int(page), cat, typ, metric, num(val), unit, num(year), who, exc, notes, 'verified', url_of(doc, page), None, None, pid]
        for col, v in enumerate(vals, 1):
            s, d = ws.cell(last, col), ws.cell(last + k, col)
            d.value = v
            d.font, d.alignment, d.border, d.fill, d.number_format = copy(s.font), copy(s.alignment), copy(s.border), copy(s.fill), s.number_format

    ws = wb['Sources']
    for d, i in srow.items():
        s = SOURCES[d]
        for col, v in ((2, s['title']), (3, s['date']), (4, s['status']), (5, s['pages']), (6, s['url']), (9, s['reason']), (10, s['note'])):
            ws.cell(i, col).value = v
        ws.cell(i, 8).value = 'no'
    wb.save(XLSX)

    # The CSVs are patched, not regenerated: other Sources rows differ between the workbook and the CSV (older
    # edits made only to the CSV), and a full dump would overwrite them.
    def cells(ws, r, width):
        return ['' if ws.cell(r, c).value is None else ws.cell(r, c).value for c in range(1, width + 1)]

    def patch(path, eol, edit):
        rows = list(csv.reader(open(path, encoding='utf-8', newline='')))
        edit(rows)
        with open(path, 'w', encoding='utf-8', newline='') as f:
            csv.writer(f, lineterminator=eol).writerows(rows)

    wsc = wb['Commitments']
    patch(f'{CDIR}/recommendation_statements.csv', '\n',
          lambda rows: rows.extend([str(v) for v in cells(wsc, last + k, 16)] for k in range(1, len(ROWS) + 1)))

    def sources_edit(rows):
        for x in rows:
            if x and x[0] in srow:
                x[:] = [str(v) for v in cells(ws, srow[x[0]], 10)]
    patch(f'{CDIR}/sources.csv', '\r\n', sources_edit)   # sources.csv is kept with CRLF line ends
    print('written')


main()
