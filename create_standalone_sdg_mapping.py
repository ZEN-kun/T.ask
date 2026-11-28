import shutil
import docx

SRC_TEMPLATE = r"c:\Users\hifzu\Downloads\T.ask\TripMate_Mini_Project_Mapping_corrected.docx"
DST_OUT = r"c:\Users\hifzu\Downloads\T.ask\T.ask_Mini_Project_SDG_CO_Mapping.docx"

print(f"Copying {SRC_TEMPLATE} to {DST_OUT}...")
shutil.copyfile(SRC_TEMPLATE, DST_OUT)

doc = docx.Document(DST_OUT)

# 1. Update Table 0 (Project Header)
t0 = doc.tables[0]
# R3: Name of Guide
t0.rows[3].cells[2].text = "Mrs. M. Arthik"
t0.rows[3].cells[3].text = "Mrs. M. Arthik"

# R4: Project Title
for c in t0.rows[4].cells:
    c.text = "PROJECT TITLE T.ask: AUTOMATED TASK ASSIGNER AND MANAGER"

# R7, R8, R9: Students
students = [
    ("1", "160722733155", "Mohammed Hifzan"),
    ("2", "160722733190", "Syed Najeeb Ullah Hussainy"),
    ("3", "160722733131", "Abdul Rafey Mohammed")
]
for idx, (sno, ht, name) in enumerate(students):
    row = t0.rows[7 + idx]
    row.cells[0].text = sno
    row.cells[1].text = ht
    row.cells[2].text = ht
    row.cells[3].text = name
    row.cells[4].text = name
    row.cells[5].text = name

# Format font of Table 0
for row in t0.rows:
    for cell in row.cells:
        for p in cell.paragraphs:
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_before = docx.shared.Pt(1)
            p.paragraph_format.space_after = docx.shared.Pt(1)
            for run in p.runs:
                run.font.name = "Times New Roman"
                run.font.size = docx.shared.Pt(9.5)

# 2. Update Table 5 (SDG Mapping)
t5 = doc.tables[5]
# Clear any old TripMate indicators
for r in range(1, 7):
    for c in [1, 3, 5]:
        t5.rows[r].cells[c].text = ""

# Map T.ask Indicators:
# SDG 4 (Row 2, Col 0) -> Col 1: 4.4.1
t5.rows[1].cells[1].text = "4.4.1"
# SDG 8 (Row 3, Col 2) -> Col 3: 8.2.1
t5.rows[2].cells[3].text = "8.2.1"
# SDG 9 (Row 3, Col 4) -> Col 5: 9.b.1
t5.rows[2].cells[5].text = "9.b.1"
# SDG 12 (Row 4, Col 4) -> Col 5: 12.5.1
t5.rows[3].cells[5].text = "12.5.1"
# SDG 17 (Row 6, Col 2) -> Col 3: 17.16.1
t5.rows[5].cells[3].text = "17.16.1"

# Format indicator font in Table 5
for r in range(1, 7):
    for c in [1, 3, 5]:
        cell = t5.rows[r].cells[c]
        for p in cell.paragraphs:
            p.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
            for run in p.runs:
                run.font.name = "Times New Roman"
                run.font.size = docx.shared.Pt(10)
                run.font.bold = True

doc.save(DST_OUT)
print(f"Successfully saved standalone mapping document: {DST_OUT}")
