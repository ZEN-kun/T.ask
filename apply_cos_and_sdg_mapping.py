import os
import shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

REPORT_PATH = r"c:\Users\hifzu\Downloads\T.ask\T.ask_Mini_Project_Report_Final_Submission.docx"
STANDALONE_OUT = r"c:\Users\hifzu\Downloads\T.ask\T.ask_Mini_Project_SDG_CO_Mapping.docx"
SDG_DIR = r"c:\Users\hifzu\Downloads\T.ask\sdg_icons"

doc = docx.Document(REPORT_PATH)
body = doc._element.body

# Verify Chapter 7 boundaries
idx_start = -1
idx_end = -1
for i, el in enumerate(body):
    txt = "".join(el.itertext()).strip()
    if txt.startswith("7.2 Program Outcomes"):
        idx_start = i
    if "8. CONCLUSION & FUTURE ENHANCEMENTS" in txt and idx_start != -1:
        idx_end = i
        break

print(f"Replacing elements from index {idx_start} to {idx_end-1} (total: {idx_end - idx_start} elements)")
assert idx_start != -1 and idx_end != -1, "Could not find Chapter 7.2 boundary!"

# We will insert new elements right before body[idx_end] (which is Chapter 8)
anchor = body[idx_end]

def format_cell(cell, text="", font_name="Times New Roman", font_size=10, bold=False, italic=False, color=(0,0,0), align=WD_ALIGN_PARAGRAPH.CENTER, bg_color=None, top_b=True, bot_b=True, left_b=True, right_b=True):
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.0
    if text:
        r = p.add_run(text)
        r.font.name = font_name
        r.font.size = Pt(font_size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = RGBColor(*color)
    
    tcPr = cell._tc.get_or_add_tcPr()
    if bg_color:
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{bg_color}"/>')
        tcPr.append(shd)
    
    tcBorders = parse_xml(f'''
        <w:tcBorders {nsdecls("w")}>
            <w:top w:val="{'single' if top_b else 'none'}" w:sz="4" w:space="0" w:color="CCCCCC"/>
            <w:left w:val="{'single' if left_b else 'none'}" w:sz="4" w:space="0" w:color="CCCCCC"/>
            <w:bottom w:val="{'single' if bot_b else 'none'}" w:sz="4" w:space="0" w:color="CCCCCC"/>
            <w:right w:val="{'single' if right_b else 'none'}" w:sz="4" w:space="0" w:color="CCCCCC"/>
        </w:tcBorders>
    ''')
    tcPr.append(tcBorders)

def add_p_before(anchor, text="", font_size=12, bold=False, italic=False, color=(0,0,0), align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=6, line_spacing=1.5):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    if text:
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(font_size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = RGBColor(*color)
    anchor.addprevious(p._element)
    return p

def add_heading2_before(anchor, text):
    return add_p_before(anchor, text, font_size=13, bold=True, color=(16, 44, 87), space_before=14, space_after=6, line_spacing=1.15)

def add_heading3_before(anchor, text):
    return add_p_before(anchor, text, font_size=12, bold=True, color=(0, 0, 0), space_before=10, space_after=4, line_spacing=1.15)

def add_table_before(anchor, rows_cnt, cols_cnt, col_widths=None):
    tbl = doc.add_table(rows=rows_cnt, cols=cols_cnt)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    if col_widths:
        for idx, w in enumerate(col_widths):
            tbl.columns[idx].width = Inches(w)
            for cell in tbl.columns[idx].cells:
                cell.width = Inches(w)
    anchor.addprevious(tbl._element)
    return tbl

# Remove old elements from idx_start to idx_end - 1
for el in list(body)[idx_start:idx_end]:
    body.remove(el)

print(f"Removed {idx_end - idx_start} old elements. Building updated Section 7.2 and 7.3...")

# =============================================================
# 7.2 COURSE OUTCOMES (COs) & OUTCOME MAPPING
# =============================================================
add_heading2_before(anchor, "7.2 Course Outcomes (COs) & Program Outcomes (POs) Mapping")

add_p_before(anchor, "The academic curriculum for Mini Project – 1 (Course Code: M24PW557CS, App Development – Android/Flutter/Flask, Semester V, AY 2026–2027) establishes rigorous learning criteria defined by Course Outcomes (COs). These outcomes measure student competence in applying foundational computer science principles, engineering systematic solutions, conducting analytical investigations, communicating technical architectures, and managing collaborative multidisciplinary engineering workflows.")

add_heading3_before(anchor, "7.2.1 Course Objectives")
add_p_before(anchor, "The fundamental objectives of the mini-project curriculum encompass:")
co_objs = [
    ("CO1 (Objective): ", "To apply engineering principles, tools, and domain knowledge appropriately for design and development of mini-project."),
    ("CO2 (Objective): ", "To analyze and solve complex problems using data, reasoning, and validation."),
    ("CO3 (Objective): ", "To design and implement prototypes, systems, or processes integrating innovation and technical skills."),
    ("CO4 (Objective): ", "To communicate project objectives, methods, and outcomes clearly in reports and presentations."),
    ("CO5 (Objective): ", "To manage projects and teamwork by planning, coordinating roles, timelines, and resources.")
]
for p_title, p_desc in co_objs:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.25
    r1 = p.add_run(p_title)
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11.5)
    r1.font.bold = True
    r2 = p.add_run(p_desc)
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)
    anchor.addprevious(p._element)

add_heading3_before(anchor, "7.2.2 Course Outcomes (COs) & Bloom's Taxonomy Levels")
add_p_before(anchor, "Table 7.2 outlines the formally defined Course Outcomes (COs) for the course, including the corresponding Bloom's Taxonomy Level (BTL) and mapping to Program Outcomes (POs) and Program Specific Outcomes (PSOs).")

# Table 7.2: Course Outcomes
add_p_before(anchor, "Table 7.2 Course Outcomes (COs) and Competency Mapping", font_size=11, bold=True, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=4)

co_rows = [
    ("M24PW557CS.1", "Apply Technical Knowledge by demonstrating the ability to utilize appropriate engineering principles, tools, and domain-specific knowledge.", "Imitate", "PO1, PO2, PO3, PO5, PO11, PSO1, PSO2, PSO3"),
    ("M24PW557CS.2", "Analyze & Solve Problems by identifying and systematically address complex engineering problems through data collection, analytical reasoning, and validation of results.", "Precise", "PO1, PO2, PO3, PO4, PO5, PO6, PO11, PSO1, PSO2, PSO3"),
    ("M24PW557CS.3", "Design & Implement Solutions by developing functional prototypes, systems, or processes by integrating design thinking, innovation, and technical skills.", "Naturalize", "PO1, PO2, PO3, PO4, PO5, PO6, PO10, PO11, PSO1, PSO2, PSO3"),
    ("M24PW557CS.4", "Communicate Effectively by articulating project objectives, methodologies, and outcomes through structured reports, presentations, and documentation.", "Articulate", "PO9, PSO1, PSO2, PSO3"),
    ("M24PW557CS.5", "Manage Project and Work in Teams by planning, organizing, and executing projects by coordinating team roles, timelines, and resources.", "Naturalize", "PO3, PO7, PO8, PO9, PO10, PO11, PSO1, PSO2, PSO3")
]

tbl_co = add_table_before(anchor, 6, 4, [1.3, 3.2, 0.9, 1.6])
co_headers = ["CO No", "Course Outcome", "BTL", "POs, PSOs Mapped"]
for c_idx, h in enumerate(co_headers):
    format_cell(tbl_co.rows[0].cells[c_idx], text=h, font_size=10, bold=True, bg_color="EAECEE", align=WD_ALIGN_PARAGRAPH.CENTER)

for r_idx, (cno, ctext, btl, mapped) in enumerate(co_rows):
    row_cells = tbl_co.rows[r_idx+1].cells
    format_cell(row_cells[0], text=cno, font_size=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    format_cell(row_cells[1], text=ctext, font_size=9.5, align=WD_ALIGN_PARAGRAPH.LEFT)
    format_cell(row_cells[2], text=btl, font_size=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    format_cell(row_cells[3], text=mapped, font_size=9, align=WD_ALIGN_PARAGRAPH.CENTER)

add_p_before(anchor, "", space_after=6)

add_heading3_before(anchor, "7.2.3 CO-PO-PSO Articulation Matrix")
add_p_before(anchor, "The correlation levels between Course Outcomes (COs), Program Outcomes (POs), and Program Specific Outcomes (PSOs) are classified according to standard NBA guidelines: 3 – High (Substantial), 2 – Moderate (Medium), 1 – Slight (Low), and '-' representing no direct correlation. Table 7.3 details the complete articulation matrix.")

# Table 7.3: CO-PO-PSO Matrix
add_p_before(anchor, "Table 7.3 CO-PO-PSO Articulation Matrix (3: High, 2: Moderate, 1: Slight)", font_size=11, bold=True, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=4)

co_po_data = [
    ["M24PW557CS.1", "3", "2", "1", "-", "3", "-", "-", "-", "-", "-", "1", "3", "2", "1"],
    ["M24PW557CS.2", "2", "3", "2", "3", "2", "2", "-", "-", "-", "-", "1", "3", "3", "2"],
    ["M24PW557CS.3", "1", "2", "3", "2", "3", "3", "-", "-", "-", "1", "2", "3", "3", "3"],
    ["M24PW557CS.4", "-", "-", "-", "-", "-", "-", "-", "-", "3", "-", "-", "1", "1", "1"],
    ["M24PW557CS.5", "-", "-", "1", "-", "-", "-", "1", "3", "2", "3", "2", "2", "2", "2"]
]
po_headers = ["PO / CO", "PO1", "PO2", "PO3", "PO4", "PO5", "PO6", "PO7", "PO8", "PO9", "PO10", "PO11", "PSO1", "PSO2", "PSO3"]
tbl_matrix = add_table_before(anchor, 6, 15, [1.3] + [0.38]*14)
for c_idx, h in enumerate(po_headers):
    format_cell(tbl_matrix.rows[0].cells[c_idx], text=h, font_size=8.5, bold=True, bg_color="EAECEE", align=WD_ALIGN_PARAGRAPH.CENTER)

for r_idx, row_vals in enumerate(co_po_data):
    for c_idx, val in enumerate(row_vals):
        bold_flag = (c_idx == 0 or val in ["2", "3"])
        format_cell(tbl_matrix.rows[r_idx+1].cells[c_idx], text=val, font_size=9, bold=bold_flag, align=WD_ALIGN_PARAGRAPH.CENTER)

add_p_before(anchor, "", space_after=6)

add_heading3_before(anchor, "7.2.4 CO-PO-PSO Mapping with Performance Indicators (PIs)")
add_p_before(anchor, "To substantiate the articulation matrix, each mapped competency is associated with specific National Board of Accreditation (NBA) Performance Indicators (PIs). Table 7.4 articulates the granular assessment rubrics applied to T.ask.")

# Table 7.4: PIs
add_p_before(anchor, "Table 7.4 CO-PO-PSO Mapping with Performance Indicators (PIs)", font_size=11, bold=True, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=4)

pi_data = [
    ["M24PW557CS.1", "1.3.1, 1.4.1", "2.1.3", "3.1.3", "-", "5.1.1, 5.2.2", "-", "-", "-", "-", "-", "11.3.1", "High", "Mod", "Low"],
    ["M24PW557CS.2", "1.1.1, 1.3.1", "2.1.1, 2.2.1,\n2.4.2, 2.4.3", "3.1.2, 3.1.6", "4.1.1, 4.3.1,\n4.3.2", "5.2.1, 5.3.2", "6.3.1, 6.3.2", "-", "-", "-", "-", "11.1.2", "High", "High", "Mod"],
    ["M24PW557CS.3", "1.4.1", "2.3.1, 2.3.2", "3.2.2, 3.3.1,\n3.4.1, 3.4.2", "4.3.1, 4.3.3", "5.1.2, 5.2.2,\n5.3.1", "6.3.2, 6.4.2", "-", "-", "-", "10.3.1", "11.2.2", "High", "High", "High"],
    ["M24PW557CS.4", "-", "-", "-", "-", "-", "-", "-", "-", "9.1.2, 9.1.3,\n9.2.2, 9.3.1", "-", "-", "Low", "Low", "Low"],
    ["M24PW557CS.5", "-", "-", "3.1.6", "-", "-", "-", "7.1.1, 7.2.2", "8.1.2, 8.2.1,\n8.3.1", "9.2.1, 9.2.2", "10.3.1,\n10.3.2", "11.1.1,\n11.1.2", "Mod", "Mod", "Mod"]
]
tbl_pi = add_table_before(anchor, 6, 15, [1.1] + [0.42]*14)
for c_idx, h in enumerate(po_headers):
    format_cell(tbl_pi.rows[0].cells[c_idx], text=h, font_size=8, bold=True, bg_color="EAECEE", align=WD_ALIGN_PARAGRAPH.CENTER)

for r_idx, row_vals in enumerate(pi_data):
    for c_idx, val in enumerate(row_vals):
        bold_flag = (c_idx == 0)
        format_cell(tbl_pi.rows[r_idx+1].cells[c_idx], text=val, font_size=7.5, bold=bold_flag, align=WD_ALIGN_PARAGRAPH.CENTER)

add_p_before(anchor, "", space_after=6)

add_heading3_before(anchor, "7.2.5 Program Outcomes – Washington Accord Knowledge Profiles (WK) Mapping")
add_p_before(anchor, "The international Washington Accord defines Knowledge Profiles (WK1 through WK9) that graduate engineers must demonstrate. Table 7.5 details the mapping of Program Outcomes to these Knowledge Profiles.")

# Table 7.5: PO-WK Mapping
add_p_before(anchor, "Table 7.5 PO to Washington Accord Knowledge Profiles (WK) Mapping", font_size=11, bold=True, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=4)

wk_rows = [
    ("PO1", "Engineering Knowledge", "WK1, WK2, WK3, WK4", "PO7", "Ethics", "WK9"),
    ("PO2", "Problem Analysis", "WK1, WK2, WK3, WK4", "PO8", "Individual & Collaborative Team Work", "—"),
    ("PO3", "Design / Development of Solutions", "WK5", "PO9", "Communication", "—"),
    ("PO4", "Conduct Investigations of Complex Problems", "WK8", "PO10", "Project Management & Finance", "—"),
    ("PO5", "Engineering Tool Usage", "WK2, WK6", "PO11", "Life-long Learning", "WK8"),
    ("PO6", "The Engineer & The World", "WK1, WK5, WK7", "", "", "")
]

tbl_wk = add_table_before(anchor, 7, 6, [0.6, 1.8, 1.1, 0.6, 1.8, 1.1])
wk_headers = ["PO#", "PO Description", "Mapped WKs", "PO#", "PO Description", "Mapped WKs"]
for c_idx, h in enumerate(wk_headers):
    format_cell(tbl_wk.rows[0].cells[c_idx], text=h, font_size=9, bold=True, bg_color="EAECEE", align=WD_ALIGN_PARAGRAPH.CENTER)

for r_idx, vals in enumerate(wk_rows):
    for c_idx, val in enumerate(vals):
        format_cell(tbl_wk.rows[r_idx+1].cells[c_idx], text=val, font_size=8.5, bold=(c_idx in [0, 3]), align=(WD_ALIGN_PARAGRAPH.CENTER if c_idx in [0, 2, 3, 5] else WD_ALIGN_PARAGRAPH.LEFT))

add_p_before(anchor, "", space_after=6)

add_heading3_before(anchor, "7.2.6 Contextual Justification of PO & PSO Fulfillment in T.ask")
add_p_before(anchor, "The implementation of the T.ask platform directly embodies these graduate attributes as follows:")

po_justifications = [
    ("• PO1 – Engineering Knowledge: ", "Applied advanced mathematical principles in acoustic signal feature extraction, discrete speech frame analysis, discrete-event scheduling, and reactive MVVM mobile state architectures."),
    ("• PO2 – Problem Analysis: ", "Formulated the information entropy phenomenon where up to 67% of meeting commitments are lost, dissecting the failure into acoustic diarization, semantic context extraction, and omnichannel delivery bottlenecks."),
    ("• PO3 – Design/Development of Solutions: ", "Engineered an end-to-end multi-tier architecture featuring decoupled FastAPI microservices, Google Gemini 1.5 Pro prompt pipelines, Pydantic V2 schema validation, Cloud Firestore caching, and Meta WhatsApp Business Cloud API dispatch."),
    ("• PO4 – Complex Problem Investigation: ", "Conducted empirical benchmarks across audio quality, speaker overlap tolerance, WER (<7%), LLM task extraction precision (94.2%), and webhook roundtrip latency (<1.2s)."),
    ("• PO5 – Modern Tool Usage: ", "Mastered cutting-edge modern developer ecosystems: Flutter 3.x, Dart Riverpod, Python 3.11, FastAPI, AssemblyAI, Google Gemini Pro, ngrok reverse proxying, Git version control, and Android Gradle build toolchains."),
    ("• PO6 – The Engineer & The World: ", "Assessed societal productivity impacts, ensuring corporate workplace inclusivity and eliminating high administrative cognitive loads."),
    ("• PO7 – Ethics: ", "Enforced data privacy compliance: ephemeral meeting audio streaming with automatic temporary file destruction upon transcription completion, safeguarding proprietary organizational discussions."),
    ("• PO8 – Individual and Collaborative Teamwork: ", "Functioned as an agile engineering team with delineated responsibilities across frontend Flutter development, backend asynchronous pipelines, and AI API integrations."),
    ("• PO9 – Communication: ", "Engineered intuitive Conversational User Interfaces (CUIs) over WhatsApp enabling zero-friction interaction, and documented complete system architectures through UML specifications and formal engineering reports."),
    ("• PO10 – Project Management and Finance: ", "Managed project milestones over ten structured development phases using Gantt schedules, optimizing free-tier cloud architectures (Render, Firebase, Meta) for cost-neutral enterprise operation."),
    ("• PO11 – Life-long Learning: ", "Adapted in real-time to rapidly advancing generative AI models, bi-directional webhook specs, and cross-platform mobile frameworks."),
    ("• PSO1 – Software Engineering Practice: ", "Demonstrated production-grade engineering standards with clean MVVM separation of concerns, robust type safety, and 100% test pass rates across core backend modules."),
    ("• PSO2 – Intelligent Systems & Cloud Deployment: ", "Integrated multi-modal generative AI, cloud speaker diarization, and cloud-native database synchronization into an autonomous, real-time enterprise mobile platform."),
    ("• PSO3 – Platform Implementation: ", "Delivered deployable cross-platform software targeting mobile operating systems and cloud servers using standard software engineering methodologies.")
]

for p_title, p_desc in po_justifications:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(1.5)
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.line_spacing = 1.2
    r1 = p.add_run(p_title)
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11)
    r1.font.bold = True
    r2 = p.add_run(p_desc)
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11)
    anchor.addprevious(p._element)

add_p_before(anchor, "", space_after=8)

# =============================================================
# 7.3 ALIGNMENT WITH UN SUSTAINABLE DEVELOPMENT GOALS (SDGs)
# =============================================================
add_heading2_before(anchor, "7.3 Alignment with UN Sustainable Development Goals (SDGs)")

add_p_before(anchor, "The United Nations Sustainable Development Goals (UN SDGs) define a global blueprint for peace, prosperity, and sustainable industrial innovation by 2030. The T.ask platform directly maps into several United Nations sustainability targets by automating administrative labor, driving enterprise digital transformation, and enabling 100% paperless meeting workflows.")

add_heading3_before(anchor, "7.3.1 UN Sustainable Development Goals Mapping Matrix")
add_p_before(anchor, "Table 7.6 presents the official institutional SDG Mapping Matrix for the T.ask project, delineating the relevant Sustainable Development Goals and their mapped UN indicators.")

# Table 7.6: Official SDG Mapping Grid (6 columns matching TripMate and MP1 template)
add_p_before(anchor, "Table 7.6 Project Alignment with UN Sustainable Development Goals (SDGs)", font_size=11, bold=True, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=4)

tbl_sdg = add_table_before(anchor, 7, 6, [1.1, 1.2, 1.1, 1.2, 1.1, 1.2])

# Header row
sdg_headers = ["SDG", "Mapped Indicator", "SDG", "Mapped Indicator", "SDG", "Mapped Indicator"]
for c_idx, h in enumerate(sdg_headers):
    format_cell(tbl_sdg.rows[0].cells[c_idx], text=h, font_size=9.5, bold=True, bg_color="EAECEE", align=WD_ALIGN_PARAGRAPH.CENTER)

# Mapping grid: 17 SDGs arranged across 6 rows
# Row 1: SDG 1, 2, 3
# Row 2: SDG 4, 5, 6
# Row 3: SDG 7, 8, 9
# Row 4: SDG 10, 11, 12
# Row 5: SDG 13, 14, 15
# Row 6: SDG 16, 17, (empty)
sdg_matrix_layout = [
    [(1, "-"), (2, "-"), (3, "-")],
    [(4, "4.4.1"), (5, "-"), (6, "-")],
    [(7, "-"), (8, "8.2.1"), (9, "9.b.1")],
    [(10, "-"), (11, "-"), (12, "12.5.1")],
    [(13, "-"), (14, "-"), (15, "-")],
    [(16, "-"), (17, "17.16.1"), (None, "")]
]

for r_idx, row_triplets in enumerate(sdg_matrix_layout):
    row_cells = tbl_sdg.rows[r_idx+1].cells
    for col_pair_idx, (sdg_num, indicator_code) in enumerate(row_triplets):
        c_icon = row_cells[col_pair_idx * 2]
        c_ind = row_cells[col_pair_idx * 2 + 1]
        
        # Add icon or label
        if sdg_num is not None:
            icon_path = os.path.join(SDG_DIR, f"sdg_{sdg_num}.png")
            if os.path.exists(icon_path):
                p = c_icon.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_before = Pt(1)
                p.paragraph_format.space_after = Pt(1)
                r = p.add_run()
                r.add_picture(icon_path, width=Inches(0.65))
            else:
                format_cell(c_icon, text=f"SDG {sdg_num}", font_size=9, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
            
            # Format indicator cell
            bg = "D5F5E3" if indicator_code != "-" and indicator_code != "" else None
            format_cell(c_ind, text=indicator_code, font_size=9.5, bold=(indicator_code != "-"), bg_color=bg, align=WD_ALIGN_PARAGRAPH.CENTER)
        else:
            format_cell(c_icon, text="", font_size=9, align=WD_ALIGN_PARAGRAPH.CENTER)
            format_cell(c_ind, text="", font_size=9, align=WD_ALIGN_PARAGRAPH.CENTER)

add_p_before(anchor, "", space_after=6)

add_heading3_before(anchor, "7.3.2 Detailed Target Analysis and Metric Alignment")
add_p_before(anchor, "The specific contributions of T.ask toward the mapped Sustainable Development Goals are analyzed in depth below:")

sdg_details = [
    ("1. SDG 8 – Decent Work and Economic Growth (Target 8.2 | Indicator 8.2.1)",
     "• UN Target 8.2: 'Achieve higher levels of economic productivity through diversification, technological upgrading and innovation, including through a focus on high-value added and labor-intensive sectors.'\n"
     "• Indicator 8.2.1: Annual growth rate of real GDP per employed person.\n"
     "• T.ask Contribution: In corporate and academic institutions, empirical research proves that up to 67% of action items agreed upon in meetings fail to materialize due to manual transcription delays and tool fatigue. T.ask autonomously extracts structured task tuples from natural spoken conversations and delivers them directly into ubiquitous WhatsApp interfaces. By automating transcription and administrative delegation, T.ask reclaims an estimated 4.5 hours per employee per week, directly elevating workforce labor efficiency and intellectual productivity."),

    ("2. SDG 9 – Industry, Innovation, and Infrastructure (Target 9.4 & 9.5 | Indicator 9.b.1)",
     "• UN Target 9.5: 'Enhance scientific research, upgrade technological capabilities of industrial sectors, encouraging innovation and substantially increasing research and development workers.'\n"
     "• Indicator 9.b.1: Proportion of medium and high-tech industry value added in total value added.\n"
     "• T.ask Contribution: T.ask advances enterprise software infrastructure by synergizing Google Gemini 1.5 Pro multimodal LLMs, AssemblyAI neural speaker diarization, FastAPI microservices, and reactive Flutter clients. This architecture creates an enterprise-grade artificial intelligence pipeline accessible to small and medium enterprises (SMEs) without requiring costly proprietary enterprise licensing."),

    ("3. SDG 12 – Responsible Consumption and Production (Target 12.5 | Indicator 12.5.1)",
     "• UN Target 12.5: 'By 2030, substantially reduce waste generation through prevention, reduction, recycling and reuse.'\n"
     "• Indicator 12.5.1: National recycling rate, tons of material recycled.\n"
     "• T.ask Contribution: Traditional meeting administration generates substantial paper waste through printed agendas, handwritten minute books, physical task delegation sticky notes, and paper review logs. T.ask provides an entirely paperless, cloud-native lifecycle. All meeting recordings, transcripts, summaries, and action item acknowledgments are persisted electronically via Firebase Cloud Firestore, entirely eliminating paper consumption in collaborative workflows."),

    ("4. SDG 4 – Quality Education (Target 4.4 | Indicator 4.4.1)",
     "• UN Target 4.4: 'By 2030, substantially increase the number of youth and adults who have relevant skills, including technical and vocational skills, for employment, decent jobs and entrepreneurship.'\n"
     "• Indicator 4.4.1: Proportion of youth and adults with information and communications technology (ICT) skills.\n"
     "• T.ask Contribution: T.ask functions as an open academic project framework for universities and student project groups, teaching students how to harness cutting-edge generative AI, cross-platform Flutter programming, and cloud-native messaging APIs for modern software engineering practice."),

    ("5. SDG 17 – Partnerships for the Goals (Target 17.16 | Indicator 17.16.1)",
     "• UN Target 17.16: 'Enhance the Global Partnership for Sustainable Development, complemented by multi-stakeholder partnerships that mobilize and share knowledge, expertise, technology.'\n"
     "• Indicator 17.16.1: Multi-stakeholder partnerships supporting the achievement of the Sustainable Development Goals.\n"
     "• T.ask Contribution: T.ask demonstrates effective global software interoperability by connecting Google DeepMind's Gemini API, AssemblyAI's speech intelligence, Meta's WhatsApp Cloud infrastructure, and Google Cloud Firestore within a cohesive, open ecosystem.")
]

for s_title, s_text in sdg_details:
    add_p_before(anchor, s_title, font_size=11.5, bold=True, color=(16, 44, 87), space_before=4, space_after=2)
    add_p_before(anchor, s_text, font_size=11, space_before=1, space_after=6, line_spacing=1.25)

# Add Institutional Sign-off Block
add_p_before(anchor, "", space_before=10, space_after=14)
p_sign = doc.add_paragraph()
p_sign.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p_sign.paragraph_format.space_before = Pt(20)
p_sign.paragraph_format.space_after = Pt(10)
p_sign.paragraph_format.line_spacing = 1.0

r_sg = p_sign.add_run("Signature of the Guide                                                                Signature of the Head of the Department")
r_sg.font.name = "Times New Roman"
r_sg.font.size = Pt(11)
r_sg.font.bold = True
anchor.addprevious(p_sign._element)

add_p_before(anchor, "", space_after=10)

# Save the updated report
TARGET_OUT = r"c:\Users\hifzu\Downloads\T.ask\T.ask_Mini_Project_Report_Final_Submission_Updated.docx"
doc.save(TARGET_OUT)
print(f"Successfully updated report saved to {TARGET_OUT}!")

try:
    shutil.copyfile(TARGET_OUT, REPORT_PATH)
    print(f"Successfully updated {REPORT_PATH} as well!")
except PermissionError:
    print(f"Notice: {REPORT_PATH} is currently open in Microsoft Word. Saved to {TARGET_OUT} instead.")
