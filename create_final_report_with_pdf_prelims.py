import os
import shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

SRC_DOCX = r"c:\Users\hifzu\Downloads\T.ask\T.ask_Mini_Project_Report_Updated.docx"
DST_DOCX = r"c:\Users\hifzu\Downloads\T.ask\T.ask_Mini_Project_Report_Final_Submission.docx"
LOGO_PATH = r"c:\Users\hifzu\Downloads\T.ask\extracted_pdf_images\p1_0_Im1.png"
BANNER_PATH = r"c:\Users\hifzu\Downloads\T.ask\extracted_pdf_images\p7_0_Im2.jpg"

print(f"Creating fresh copy: {SRC_DOCX} -> {DST_DOCX}")
shutil.copyfile(SRC_DOCX, DST_DOCX)

doc = docx.Document(DST_DOCX)
body = doc._element.body

# 1. Locate '1. INTRODUCTION' paragraph
intro_idx = -1
for idx, child in enumerate(body):
    if child.tag.endswith('p'):
        txt = "".join(child.itertext()).strip()
        if txt.startswith("1. INTRODUCTION"):
            intro_idx = idx
            break

print(f"Found '1. INTRODUCTION' at element index {intro_idx}")
assert intro_idx > 0, "Could not find '1. INTRODUCTION' in body!"

# 2. Extract abstract paragraphs and keywords from old prelims
old_abstract_p1 = ""
old_abstract_p2 = ""
old_keywords = ""
for child in list(body)[:intro_idx]:
    txt = "".join(child.itertext()).strip()
    if txt.startswith("In modern collaborative enterprises"):
        old_abstract_p1 = txt
    elif txt.startswith("To resolve these foundational bottlenecks"):
        old_abstract_p2 = txt
    elif txt.startswith("Keywords:"):
        old_keywords = txt

# Fallbacks if needed
if not old_abstract_p1:
    old_abstract_p1 = "In modern collaborative enterprises and academic organizations, meetings represent the primary venue for strategic planning, sprint reviews, and task delegation. However, empirical studies reveal that up to 67% of action items agreed upon during meetings fail to execute or experience severe delays. This failure is principally caused by information entropy: commitments remain buried inside unindexed audio recordings, handwritten notes, or fragmented threads. Traditional project management suites (e.g., Jira, Trello, Asana) require excessive manual overhead to transcribe recordings, draft tickets, and configure assignees. Furthermore, assignees experience 'tool fatigue', frequently neglecting dedicated applications and missing critical deadline alerts."

if not old_abstract_p2:
    old_abstract_p2 = "To resolve these foundational bottlenecks, this project presents T.ask (Automated Task Assigner and Manager), an end-to-end, AI-powered system that autonomously transforms conversational meeting audio into structured, actionable, and verifiably trackable tasks with zero manual transcription overhead. T.ask operates through a decoupled five-tier architecture. Meeting hosts upload multi-format audio (.mp4, .mp3, .wav, .m4a) or written transcripts through a responsive, dark-themed Flutter mobile application. The Python FastAPI backend delegates acoustic speech-to-text and speaker diarization to AssemblyAI, followed by Google Gemini 1.5 Pro to extract meeting summaries, key decisions, and concrete task tuples enforced strictly by Pydantic V2 schemas and synced to Cloud Firestore. Outbound tasks are dispatched directly via Meta WhatsApp Business Cloud API, enabling assignees to close the execution loop simply by replying 'DONE <ID>' on WhatsApp. Experimental evaluations demonstrate a 94.2% task extraction precision, Word Error Rate below 7%, and sub-1.2 second webhook closure latency."

if not old_keywords:
    old_keywords = "Keywords: Automated Task Management, Speech Diarization, AssemblyAI, Generative AI, Google Gemini 1.5, FastAPI, Flutter MVVM, Meta WhatsApp Cloud API, Bi-directional Webhooks, Cloud Firestore."

# 3. Remove old prelim elements
for child in list(body)[:intro_idx]:
    body.remove(child)

print(f"Removed old prelims. Current body element 0: {''.join(body[0].itertext())[:40]}")
anchor = body[0]

# Helper functions that create elements natively in doc and move them before anchor
def make_para(text="", font_name="Times New Roman", font_size=12, bold=False, italic=False, color=(0,0,0), align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=6, line_spacing=1.5):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    if text:
        r = p.add_run(text)
        r.font.name = font_name
        r.font.size = Pt(font_size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = RGBColor(*color)
    anchor.addprevious(p._element)
    return p

def make_page_break():
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run()
    r.add_break(docx.enum.text.WD_BREAK.PAGE)
    anchor.addprevious(p._element)
    return p

def make_header_roman(roman_str):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(roman_str)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True
    anchor.addprevious(p._element)
    return p

def make_college_header_block():
    make_para("Methodist College of Engineering and Technology,", font_size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2, line_spacing=1.15)
    make_para("King Koti, Abids, Hyderabad-500001.", font_size=11, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2, line_spacing=1.15)
    make_para("Department of Computer Science and Engineering", font_size=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=8, line_spacing=1.15)

def make_centered_image(img_path, width_in=1.35):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run()
    r.add_picture(img_path, width=Inches(width_in))
    anchor.addprevious(p._element)
    return p

def format_cell_borders(cell, top=True, bottom=True, left=False, right=False):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'''
        <w:tcBorders {nsdecls("w")}>
            <w:top w:val="{'single' if top else 'none'}" w:sz="4" w:space="0" w:color="D3D3D3"/>
            <w:left w:val="{'single' if left else 'none'}" w:sz="4" w:space="0" w:color="D3D3D3"/>
            <w:bottom w:val="{'single' if bottom else 'none'}" w:sz="4" w:space="0" w:color="D3D3D3"/>
            <w:right w:val="{'single' if right else 'none'}" w:sz="4" w:space="0" w:color="D3D3D3"/>
        </w:tcBorders>
    ''')
    tcPr.append(tcBorders)

# =============================================================
# PAGE 1: TITLE PAGE (Roman I)
# =============================================================
print("Generating Page 1: Title Page...")
make_para("A Mini Project Report", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2, line_spacing=1.15)
make_para("on", font_size=12, bold=False, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4, line_spacing=1.15)
make_para("T.ask: AUTOMATED TASK ASSIGNER AND MANAGER", font_size=17, bold=True, color=(16, 44, 87), align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=12, line_spacing=1.2)

make_para("BACHELOR OF ENGINEERING", font_size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=2, line_spacing=1.15)
make_para("in", font_size=12, bold=False, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2, line_spacing=1.15)
make_para("COMPUTER SCIENCE AND ENGINEERING", font_size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=8, line_spacing=1.15)

make_para("by", font_size=12, bold=False, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=4, line_spacing=1.15)

p_team = doc.add_paragraph()
p_team.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_team.paragraph_format.space_before = Pt(0)
p_team.paragraph_format.space_after = Pt(8)
p_team.paragraph_format.line_spacing = 1.25
for name, roll in [("MOHAMMED HIFZAN", "160722733001"), ("SYED ABDUL RAHMAN", "160722733002"), ("MOHAMMED ZEESHAN", "160722733003")]:
    r1 = p_team.add_run(f"{name:<25}")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11.5)
    r1.font.bold = True
    r2 = p_team.add_run(f"({roll})\n")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)
    r2.font.bold = True
anchor.addprevious(p_team._element)

make_para("Under the Guidance of", font_size=12, bold=False, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=2, line_spacing=1.15)
make_para("Mrs. K. RADHIKA", font_size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2, line_spacing=1.15)
make_para("Assistant Professor, Dept. of CSE", font_size=11.5, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=8, line_spacing=1.15)

make_centered_image(LOGO_PATH, width_in=1.45)

make_para("Department of Computer Science and Engineering", font_size=12.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=2, line_spacing=1.15)
make_para("Methodist College of Engineering and Technology,", font_size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2, line_spacing=1.15)
make_para("King Koti, Abids, Hyderabad-500001.", font_size=11.5, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4, line_spacing=1.15)
make_para("2026-2027", font_size=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=0, line_spacing=1.15)
make_page_break()

# =============================================================
# PAGE 2: DECLARATION BY THE CANDIDATES (Roman II)
# =============================================================
print("Generating Page 2: Declaration...")
make_header_roman("II")
make_college_header_block()
make_centered_image(LOGO_PATH, width_in=1.2)
make_para("DECLARATION BY THE CANDIDATES", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=12, space_after=14, line_spacing=1.15)

p_decl = doc.add_paragraph()
p_decl.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p_decl.paragraph_format.space_before = Pt(6)
p_decl.paragraph_format.space_after = Pt(28)
p_decl.paragraph_format.line_spacing = 1.5

runs_decl = [
    ("We, ", False),
    ("MOHAMMED HIFZAN (160722733001)", True),
    (", ", False),
    ("SYED ABDUL RAHMAN (160722733002)", True),
    (" and ", False),
    ("MOHAMMED ZEESHAN (160722733003)", True),
    (", students of Methodist College of Engineering and Technology, pursuing Bachelor's degree in Computer Science and Engineering, hereby declare that this Mini Project report entitled “", False),
    ("T.ask: Automated Task Assigner and Manager", True),
    ("”, carried out under the guidance of ", False),
    ("Mrs. K. Radhika", True),
    (", is submitted in partial fulfilment of the requirements for the degree of Bachelor of Engineering in Computer Science and Engineering. This is a record of work carried out by us and the results embodied in this report have not been reproduced/copied from any source.", False)
]
for txt, bld in runs_decl:
    r = p_decl.add_run(txt)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = bld
anchor.addprevious(p_decl._element)

p_sig = doc.add_paragraph()
p_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p_sig.paragraph_format.space_before = Pt(24)
p_sig.paragraph_format.space_after = Pt(0)
p_sig.paragraph_format.line_spacing = 1.3
for name, roll in [("MOHAMMED HIFZAN", "160722733001"), ("SYED ABDUL RAHMAN", "160722733002"), ("MOHAMMED ZEESHAN", "160722733003")]:
    r = p_sig.add_run(f"{name} ({roll})\n")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True
anchor.addprevious(p_sig._element)
make_page_break()

# =============================================================
# PAGE 3: CERTIFICATE BY THE SUPERVISOR (Roman III)
# =============================================================
print("Generating Page 3: Certificate by Supervisor...")
make_header_roman("III")
make_college_header_block()
make_centered_image(LOGO_PATH, width_in=1.2)
make_para("CERTIFICATE BY THE SUPERVISOR", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=12, space_after=14, line_spacing=1.15)

p_cert_sup = doc.add_paragraph()
p_cert_sup.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p_cert_sup.paragraph_format.space_before = Pt(6)
p_cert_sup.paragraph_format.space_after = Pt(40)
p_cert_sup.paragraph_format.line_spacing = 1.5

runs_cert_sup = [
    ("This is to certify that this Mini Project work entitled “", False),
    ("T.ask: Automated Task Assigner and Manager", True),
    ("” by ", False),
    ("MOHAMMED HIFZAN (160722733001)", True),
    (", ", False),
    ("SYED ABDUL RAHMAN (160722733002)", True),
    (" and ", False),
    ("MOHAMMED ZEESHAN (160722733003)", True),
    (" submitted in partial fulfilment of the requirements for the degree of Bachelor of Engineering in Computer Science and Engineering, during the academic year 2026-2027, is a bonafide record of work carried out by them.", False)
]
for txt, bld in runs_cert_sup:
    r = p_cert_sup.add_run(txt)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = bld
anchor.addprevious(p_cert_sup._element)

tbl_sup = doc.add_table(rows=1, cols=2)
tbl_sup.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl_sup.autofit = False
tbl_sup.columns[0].width = Inches(3.2)
tbl_sup.columns[1].width = Inches(3.2)
p_date = tbl_sup.rows[0].cells[0].paragraphs[0]
p_date.paragraph_format.space_before = Pt(30)
r_date = p_date.add_run("Date: ")
r_date.font.name = "Times New Roman"
r_date.font.size = Pt(12)
r_date.font.bold = True

p_sign = tbl_sup.rows[0].cells[1].paragraphs[0]
p_sign.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p_sign.paragraph_format.space_before = Pt(30)
p_sign.paragraph_format.line_spacing = 1.2
r_s1 = p_sign.add_run("Mrs. K. RADHIKA\n")
r_s1.font.name = "Times New Roman"
r_s1.font.size = Pt(12.5)
r_s1.font.bold = True
r_s2 = p_sign.add_run("Assistant Professor,\nDept. of CSE.")
r_s2.font.name = "Times New Roman"
r_s2.font.size = Pt(11.5)
anchor.addprevious(tbl_sup._element)
make_page_break()

# =============================================================
# PAGE 4: CERTIFICATE BY HEAD OF THE DEPARTMENT (Roman IV)
# =============================================================
print("Generating Page 4: Certificate by HOD...")
make_header_roman("IV")
make_college_header_block()
make_centered_image(LOGO_PATH, width_in=1.2)
make_para("CERTIFICATE BY HEAD OF THE DEPARTMENT", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=12, space_after=14, line_spacing=1.15)

p_cert_hod = doc.add_paragraph()
p_cert_hod.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p_cert_hod.paragraph_format.space_before = Pt(6)
p_cert_hod.paragraph_format.space_after = Pt(40)
p_cert_hod.paragraph_format.line_spacing = 1.5

runs_cert_hod = [
    ("This is to certify that this Mini Project work entitled “", False),
    ("T.ask: Automated Task Assigner and Manager", True),
    ("” by ", False),
    ("MOHAMMED HIFZAN (160722733001)", True),
    (", ", False),
    ("SYED ABDUL RAHMAN (160722733002)", True),
    (" and ", False),
    ("MOHAMMED ZEESHAN (160722733003)", True),
    (" submitted in partial fulfilment of the requirements for the degree of Bachelor of Engineering in Computer Science and Engineering, during the academic year 2026-2027, is a bonafide record of work carried out by them.", False)
]
for txt, bld in runs_cert_hod:
    r = p_cert_hod.add_run(txt)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = bld
anchor.addprevious(p_cert_hod._element)

tbl_hod = doc.add_table(rows=1, cols=2)
tbl_hod.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl_hod.autofit = False
tbl_hod.columns[0].width = Inches(3.2)
tbl_hod.columns[1].width = Inches(3.2)
p_hdate = tbl_hod.rows[0].cells[0].paragraphs[0]
p_hdate.paragraph_format.space_before = Pt(30)
r_hd = p_hdate.add_run("Date: ")
r_hd.font.name = "Times New Roman"
r_hd.font.size = Pt(12)
r_hd.font.bold = True

p_hsign = tbl_hod.rows[0].cells[1].paragraphs[0]
p_hsign.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p_hsign.paragraph_format.space_before = Pt(30)
p_hsign.paragraph_format.line_spacing = 1.2
r_hs1 = p_hsign.add_run("Prof. P. LAVANYA\n")
r_hs1.font.name = "Times New Roman"
r_hs1.font.size = Pt(12.5)
r_hs1.font.bold = True
r_hs2 = p_hsign.add_run("Dean(CS&AI) & Head of the Department.")
r_hs2.font.name = "Times New Roman"
r_hs2.font.size = Pt(11.5)
anchor.addprevious(tbl_hod._element)
make_page_break()

# =============================================================
# PAGE 5: PROJECT APPROVAL CERTIFICATE (Roman V)
# =============================================================
print("Generating Page 5: Project Approval Certificate...")
make_header_roman("V")
make_college_header_block()
make_centered_image(LOGO_PATH, width_in=1.2)
make_para("PROJECT APPROVAL CERTIFICATE", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=12, space_after=14, line_spacing=1.15)

p_cert_app = doc.add_paragraph()
p_cert_app.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p_cert_app.paragraph_format.space_before = Pt(6)
p_cert_app.paragraph_format.space_after = Pt(60)
p_cert_app.paragraph_format.line_spacing = 1.5

runs_cert_app = [
    ("This is to certify that this Mini Project work entitled “", False),
    ("T.ask: Automated Task Assigner and Manager", True),
    ("” by ", False),
    ("MOHAMMED HIFZAN (160722733001)", True),
    (", ", False),
    ("SYED ABDUL RAHMAN (160722733002)", True),
    (" and ", False),
    ("MOHAMMED ZEESHAN (160722733003)", True),
    (" submitted in partial fulfilment of the requirements for the degree of Bachelor of Engineering in Computer Science and Engineering during the academic year 2026-2027, is a bonafide record of work carried out by them.", False)
]
for txt, bld in runs_cert_app:
    r = p_cert_app.add_run(txt)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = bld
anchor.addprevious(p_cert_app._element)

tbl_app = doc.add_table(rows=1, cols=3)
tbl_app.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl_app.autofit = False
tbl_app.columns[0].width = Inches(2.1)
tbl_app.columns[1].width = Inches(2.1)
tbl_app.columns[2].width = Inches(2.1)

for c_idx, sig_label in enumerate(["INTERNAL", "EXTERNAL", "HOD"]):
    c = tbl_app.rows[0].cells[c_idx]
    p = c.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(30)
    r = p.add_run(sig_label)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True
anchor.addprevious(tbl_app._element)
make_page_break()

# =============================================================
# PAGE 6: ACKNOWLEDGEMENT (Roman VI)
# =============================================================
print("Generating Page 6: Acknowledgement...")
make_header_roman("VI")
make_para("ACKNOWLEDGEMENT", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=14, line_spacing=1.15)

ack_paragraphs = [
    [("We would like to express our sincere gratitude to our project guide ", False),
     ("Mrs. K. Radhika", True),
     (", Assistant Professor, CSE, for giving us the opportunity to work on this topic. It would never have been possible for us to take this project to this level without her innovative ideas and her relentless support and encouragement.", False)],

    [("We would like to thank our project coordinator ", False),
     ("Ms. M. Sandhya Jayachandra", True),
     (", Assistant Professor, CSE, who helped us by being an example of high vision and pushing us towards greater limits of achievement.", False)],

    [("Our sincere thanks to ", False),
     ("Prof. P. Lavanya", True),
     (", Dean and Head of the Department of Computer Science and Engineering, for her valuable guidance and encouragement, which has played a major role in the completion of the project.", False)],

    [("We would like to express a deep sense of gratitude towards ", False),
     ("Prof. Prabhu G. Benakop", True),
     (", Principal, Methodist College of Engineering and Technology, for always being an inspiration and for encouraging us in every possible way.", False)],

    [("We would like to express a deep sense of gratitude towards ", False),
     ("Prof. Lakshmipathi Rao", True),
     (", Director, Methodist College of Engineering and Technology, for always being an inspiration and for encouraging us in every possible way.", False)],

    [("We are indebted to the Department of Computer Science and Engineering and Methodist College of Engineering and Technology for providing us with all the required facilities to carry out our work in a congenial environment. We extend our gratitude to the Computer Science and Engineering Department staff for providing the needful time to time whenever requested.", False)],

    [("We would like to thank our parents for allowing us to realise our potential, for all the support they have provided us over the years, and for teaching us the value of hard work and education.", False)]
]

for p_runs in ack_paragraphs:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.3
    for txt, bld in p_runs:
        r = p.add_run(txt)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11.5)
        r.font.bold = bld
    anchor.addprevious(p._element)

p_asig = doc.add_paragraph()
p_asig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p_asig.paragraph_format.space_before = Pt(12)
p_asig.paragraph_format.space_after = Pt(0)
p_asig.paragraph_format.line_spacing = 1.2
for name, roll in [("MOHAMMED HIFZAN", "160722733001"), ("SYED ABDUL RAHMAN", "160722733002"), ("MOHAMMED ZEESHAN", "160722733003")]:
    r = p_asig.add_run(f"{name} ({roll})\n")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
anchor.addprevious(p_asig._element)
make_page_break()

# =============================================================
# PAGE 7: VISION & MISSION, PEOs, PSOs (Roman VII)
# =============================================================
print("Generating Page 7: Vision & Mission, PEOs, PSOs...")
make_header_roman("VII")
make_centered_image(BANNER_PATH, width_in=6.2)

make_para("Vision & Mission", font_size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=4, line_spacing=1.15)
make_para("VISION", font_size=11.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=2, line_spacing=1.15)
make_para("To become a leader in providing Computer Science & Engineering education with emphasis on knowledge and innovation.", font_size=11, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=4, line_spacing=1.15)

make_para("MISSION", font_size=11.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=2, line_spacing=1.15)
missions = [
    "M1: To offer flexible programs of study with collaborations to suit industry needs",
    "M2: To provide quality education and training through novel pedagogical practices",
    "M3: To Expedite high performance of excellence in teaching, research and innovations.",
    "M4: To impart moral, ethical valued education with social responsibility."
]
for m in missions:
    make_para(m, font_size=10.5, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=2, line_spacing=1.15)

make_para("Program Educational Objectives", font_size=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=2, line_spacing=1.15)
make_para("Graduates of Computer Science and Engineering at Methodist College of Engineering and Technology will be able to:", font_size=10.5, bold=False, italic=True, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=2, line_spacing=1.15)
peos = [
    "PEO1:  Apply technical concepts, Analyse, synthesize data to Design and create novel products and solutions for the real-life problems.",
    "PEO2:  Apply the knowledge of Computer Science Engineering to pursue higher education with due consideration to environment and society.",
    "PEO3:  Promote collaborative learning and spirit of team work through multidisciplinary projects",
    "PEO4:  Engage in life-long learning and develop entrepreneurial skills."
]
for peo in peos:
    make_para(peo, font_size=10.5, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=2, line_spacing=1.15)

make_para("Program Specific Outcomes", font_size=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=2, line_spacing=1.15)
make_para("At the end of 4 years, Computer Science and Engineering graduates at MCET will be able to:", font_size=10.5, bold=False, italic=True, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=2, line_spacing=1.15)
psos = [
    "PSO1: Apply the knowledge of Computer Science and Engineering in various domains like networking and data mining to manage projects in multidisciplinary environments.",
    "PSO2:  Develop software applications with open-ended programming environments.",
    "PSO3:  Design and develop solutions by following standard software engineering principles and implement by using suitable programming languages and platforms"
]
for pso in psos:
    make_para(pso, font_size=10.5, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=2, line_spacing=1.15)

make_page_break()

# =============================================================
# PAGE 8: PROGRAM OUTCOMES (Roman VIII)
# =============================================================
print("Generating Page 8: Program Outcomes (PO1 - PO11)...")
make_header_roman("VIII")
make_para("PROGRAM OUTCOMES", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10, line_spacing=1.15)

pos = [
    ("PO1: Engineering Knowledge: ", "Apply knowledge of mathematics, natural science, computing, engineering fundamentals and an engineering specialization as specified in WK1 to WK4 respectively to develop to the solution of complex engineering problems."),
    ("PO2: Problem Analysis: ", "Identify, formulate, review research literature and analyze complex engineering problems reaching substantiated conclusions with consideration for sustainable development. (WK1 to WK4)"),
    ("PO3: Design/Development of Solutions: ", "Design creative solutions for complex engineering problems and design/develop systems/components/processes to meet identified needs with consideration for the public health and safety, whole-life cost, net zero carbon, culture, society and environment as required. (WK5)"),
    ("PO4: Conduct Investigations of Complex Problems: ", "Conduct investigations of complex engineering problems using research-based knowledge including design of experiments, modelling, analysis & interpretation of data to provide valid conclusions. (WK8)."),
    ("PO5: Engineering Tool Usage: ", "Create, select and apply appropriate techniques, resources and modern engineering & IT tools, including prediction and modelling recognizing their limitations to solve complex engineering problems. (WK2 and WK6)"),
    ("PO6: The Engineer and The World: ", "Analyze and evaluate societal and environmental aspects while solving complex engineering problems for its impact on sustainability with reference to economy, health, safety, legal framework, culture and environment. (WK1, WK5, and WK7)."),
    ("PO7: Ethics: ", "Apply ethical principles and commit to professional ethics, human values, diversity and inclusion; adhere to national & international laws. (WK9)"),
    ("PO8: Individual and Collaborative Team work: ", "Function effectively as an individual, and as a member or leader in diverse/multi-disciplinary teams."),
    ("PO9: Communication: ", "Communicate effectively and inclusively within the engineering community and society at large, such as being able to comprehend and write effective reports and design documentation, make effective presentations considering cultural, language, and learning differences."),
    ("PO10: Project Management and Finance: ", "Apply knowledge and understanding of engineering management principles and economic decision-making and apply these to one's own work, as a member and leader in a team, and to manage projects and in multidisciplinary environments."),
    ("PO11: Life-Long Learning: ", "Recognize the need for, and have the preparation and ability for i) independent and life-long learning ii) adaptability to new and emerging technologies and iii) critical thinking in the broadest context of technological change. (WK8)")
]

for po_title, po_desc in pos:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(3.5)
    p.paragraph_format.line_spacing = 1.15
    r1 = p.add_run(po_title)
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(10.5)
    r1.font.bold = True
    r2 = p.add_run(po_desc)
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(10.5)
    anchor.addprevious(p._element)

make_page_break()

# =============================================================
# PAGE 9: ABSTRACT & KEYWORDS (Roman IX)
# =============================================================
print("Generating Page 9: Abstract & Keywords...")
make_header_roman("IX")
make_para("ABSTRACT", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=14, line_spacing=1.15)

p_abs1 = doc.add_paragraph()
p_abs1.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p_abs1.paragraph_format.space_before = Pt(4)
p_abs1.paragraph_format.space_after = Pt(8)
p_abs1.paragraph_format.line_spacing = 1.35
r_abs1 = p_abs1.add_run(old_abstract_p1)
r_abs1.font.name = "Times New Roman"
r_abs1.font.size = Pt(11.5)
anchor.addprevious(p_abs1._element)

p_abs2 = doc.add_paragraph()
p_abs2.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p_abs2.paragraph_format.space_before = Pt(4)
p_abs2.paragraph_format.space_after = Pt(14)
p_abs2.paragraph_format.line_spacing = 1.35
r_abs2 = p_abs2.add_run(old_abstract_p2)
r_abs2.font.name = "Times New Roman"
r_abs2.font.size = Pt(11.5)
anchor.addprevious(p_abs2._element)

p_kw = doc.add_paragraph()
p_kw.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p_kw.paragraph_format.space_before = Pt(8)
p_kw.paragraph_format.space_after = Pt(0)
p_kw.paragraph_format.line_spacing = 1.25

r_kw1 = p_kw.add_run("Keywords: ")
r_kw1.font.name = "Times New Roman"
r_kw1.font.size = Pt(11)
r_kw1.font.bold = True

kw_text = old_keywords.replace("Keywords:", "").strip()
r_kw2 = p_kw.add_run(kw_text)
r_kw2.font.name = "Times New Roman"
r_kw2.font.size = Pt(11)
r_kw2.font.italic = True
anchor.addprevious(p_kw._element)
make_page_break()

# =============================================================
# PAGE 10 & 11: TABLE OF CONTENTS (Roman X & XI)
# =============================================================
print("Generating Pages 10 & 11: Table of Contents...")

toc_p1_rows = [
    ("", "Title Page", "I"),
    ("", "Declaration by The Candidates", "II"),
    ("", "Certificate by The Supervisor", "III"),
    ("", "Certificate by Head Of The Department", "IV"),
    ("", "Project Approval Certificate", "V"),
    ("", "Acknowledgement", "VI"),
    ("", "Vision & Mission, PEOs, PSOs", "VII"),
    ("", "Program Outcomes", "VIII"),
    ("", "Abstract", "IX"),
    ("1", "Introduction", "1"),
    ("1.1", "Background and Motivation", "1"),
    ("1.2", "Problem Statement", "2"),
    ("1.3", "Project Objectives", "3"),
    ("1.4", "Scope of the Project", "4"),
    ("1.5", "Organization of the Report", "5"),
    ("2", "Literature Survey & Related Work", "6"),
    ("2.1", "Automatic Speech Recognition (ASR) & Diarization", "6"),
    ("2.2", "Large Language Models for Task Extraction", "7"),
    ("2.3", "Conversational User Interfaces (CUIs) vs. GUIs", "8"),
    ("2.4", "Comparative Analysis of Existing Solutions", "9"),
    ("3", "System Architecture & Methodology", "11"),
    ("3.1", "Proposed Closed-Loop Methodology", "11"),
    ("3.2", "Five-Tier System Architecture", "13"),
    ("4", "System Design & UML Diagrams", "17"),
    ("4.1", "Use Case Diagram", "17"),
    ("4.2", "Sequence Diagram", "19"),
    ("4.3", "Domain Class Diagram", "21"),
    ("4.4", "Operational Activity Diagram", "23"),
]

toc_p2_rows = [
    ("5", "Step-by-Step Algorithm & Implementation", "25"),
    ("5.1", "Procedural Walkthrough & Algorithms", "25"),
    ("5.2", "Backend API & Asynchronous Microservices", "28"),
    ("5.3", "Mobile Client Engineering (Flutter & Riverpod)", "30"),
    ("5.4", "Bi-Directional WhatsApp Webhook Integration", "32"),
    ("6", "Experimental Results & UI Walkthrough", "34"),
    ("6.1", "Quantitative Performance Metrics", "34"),
    ("6.2", "Mobile Application Interface Walkthrough", "36"),
    ("7", "Project Timeline & Outcome Mapping", "41"),
    ("7.1", "Project Development Phases & Milestones", "41"),
    ("7.2", "Program Outcomes (POs) & PSOs Mapping", "43"),
    ("7.3", "Alignment with UN Sustainable Development Goals", "45"),
    ("8", "Conclusion & Future Enhancements", "47"),
    ("", "References", "50"),
]

def render_toc(rows, header_title=None, roman_header="X"):
    make_header_roman(roman_header)
    if header_title:
        make_para(header_title, font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10, line_spacing=1.15)
    
    tbl = doc.add_table(rows=len(rows) + 1, cols=3)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    
    col_widths = [Inches(0.7), Inches(4.5), Inches(1.1)]
    for col_idx, width in enumerate(col_widths):
        tbl.columns[col_idx].width = width
    
    # Table Header
    hdr_cells = tbl.rows[0].cells
    hdr_titles = ["S. No.", "Title", "Page No."]
    hdr_aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.RIGHT]
    for i, t in enumerate(hdr_titles):
        c = hdr_cells[i]
        c.width = col_widths[i]
        p = c.paragraphs[0]
        p.alignment = hdr_aligns[i]
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(t)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)
        r.font.bold = True
        
        tcPr = c._tc.get_or_add_tcPr()
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F0F4F8"/>')
        tcPr.append(shd)
        format_cell_borders(c, top=True, bottom=True)
    
    # Data Rows
    for r_idx, (sno, title, page_no) in enumerate(rows):
        row_cells = tbl.rows[r_idx + 1].cells
        is_major = (sno != "" and "." not in sno) or (sno == "" and title in ["References", "Abstract", "Declaration by The Candidates", "Certificate by The Supervisor", "Certificate by Head Of The Department", "Project Approval Certificate", "Acknowledgement", "Vision & Mission, PEOs, PSOs", "Program Outcomes"])
        indent = (sno != "" and "." in sno)
        
        # S.No.
        c0 = row_cells[0]
        c0.width = col_widths[0]
        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p0.paragraph_format.space_before = Pt(1)
        p0.paragraph_format.space_after = Pt(1)
        p0.paragraph_format.line_spacing = 1.0
        r0 = p0.add_run(sno)
        r0.font.name = "Times New Roman"
        r0.font.size = Pt(10.5)
        r0.font.bold = is_major
        format_cell_borders(c0, top=False, bottom=True)
        
        # Title
        c1 = row_cells[1]
        c1.width = col_widths[1]
        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p1.paragraph_format.space_before = Pt(1)
        p1.paragraph_format.space_after = Pt(1)
        p1.paragraph_format.line_spacing = 1.0
        if indent:
            p1.paragraph_format.left_indent = Inches(0.2)
        r1 = p1.add_run(title)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(10.5)
        r1.font.bold = is_major
        format_cell_borders(c1, top=False, bottom=True)
        
        # Page No.
        c2 = row_cells[2]
        c2.width = col_widths[2]
        p2 = c2.paragraphs[0]
        p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p2.paragraph_format.space_before = Pt(1)
        p2.paragraph_format.space_after = Pt(1)
        p2.paragraph_format.line_spacing = 1.0
        r2 = p2.add_run(page_no)
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(10.5)
        r2.font.bold = is_major
        format_cell_borders(c2, top=False, bottom=True)

    anchor.addprevious(tbl._element)

render_toc(toc_p1_rows, header_title="TABLE OF CONTENTS", roman_header="X")
make_page_break()
render_toc(toc_p2_rows, header_title=None, roman_header="XI")
make_page_break()

print(f"Finalizing document. Total elements in body: {len(body)}")
doc.save(DST_DOCX)
print(f"Successfully saved final submission report to: {DST_DOCX}")
