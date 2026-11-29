import os
from copy import deepcopy
import docx
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

TARGET_DOCX = r"c:\Users\hifzu\Downloads\T.ask\T-ASK PROJECT REPORT FINAL.docx"
doc = docx.Document(TARGET_DOCX)

def add_fld_page_number(run):
    fld = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
    r_elem = parse_xml(r'''
        <w:r %s>
            <w:rPr>
                <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>
                <w:sz w:val="21"/>
                <w:color w:val="000000"/>
            </w:rPr>
            <w:t>1</w:t>
        </w:r>
    ''' % nsdecls('w'))
    fld.append(r_elem)
    run._r.append(fld)

# 1. Locate paragraph 107 (right before '1. INTRODUCTION')
intro_p_idx = -1
for idx, p in enumerate(doc.paragraphs):
    if p.text.strip().startswith('1. INTRODUCTION'):
        intro_p_idx = idx
        break

print(f"Found '1. INTRODUCTION' at paragraph {intro_p_idx}")
assert intro_p_idx > 0, "Could not find '1. INTRODUCTION'"

p_break = doc.paragraphs[intro_p_idx - 1]
body_sectPr = doc._element.body.sectPr
new_sectPr = deepcopy(body_sectPr)

# Clear page break run in p_break
for r in p_break._p.xpath('w:r'):
    p_break._p.remove(r)

pPr = p_break._p.get_or_add_pPr()
pPr.append(new_sectPr)

s0 = doc.sections[0]
s1 = doc.sections[1]

# Configure Section 0 (Preliminary)
s0.different_first_page_header_footer = True
s0_pgNum = s0._sectPr.xpath('w:pgNumType')
if s0_pgNum:
    s0._sectPr.remove(s0_pgNum[0])
s0._sectPr.append(parse_xml(r'<w:pgNumType %s w:fmt="upperRoman" w:start="1"/>' % nsdecls('w')))

f0 = s0.footer
f0.is_linked_to_previous = False
p_f0 = f0.paragraphs[0]
p_f0.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_f0.paragraph_format.space_before = Pt(0)
p_f0.paragraph_format.space_after = Pt(0)
p_f0.text = ""
r_f0 = p_f0.add_run()
add_fld_page_number(r_f0)

# Configure Section 1 (Body)
s1.header.is_linked_to_previous = False
s1.footer.is_linked_to_previous = False
s1.different_first_page_header_footer = False

s1_pgNum = s1._sectPr.xpath('w:pgNumType')
if s1_pgNum:
    s1._sectPr.remove(s1_pgNum[0])
s1._sectPr.append(parse_xml(r'<w:pgNumType %s w:fmt="decimal" w:start="1"/>' % nsdecls('w')))

f1 = s1.footer
p_f1 = f1.paragraphs[0]
p_f1.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_f1.paragraph_format.space_before = Pt(0)
p_f1.paragraph_format.space_after = Pt(0)
p_f1.text = ""
r_f1 = p_f1.add_run()
add_fld_page_number(r_f1)

# 2. Update Table of Contents (Table 3 and Table 4)
t3 = doc.tables[3]
t4 = doc.tables[4]

def update_cell_page(cell, new_page, bold=False):
    cell.paragraphs[0].text = ""
    r = cell.paragraphs[0].add_run(str(new_page))
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.bold = bold
    r.font.color.rgb = RGBColor(0, 0, 0)
    cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT

# Expected Table 3 updates:
# Row 23: 4 System Design -> 8 (bold=True)
# Row 24: 4.1 UML Diagrams -> 8 (bold=False)
# Row 25: 4.2 Data Flow Diagram & Architecture -> 12 (bold=False)
print("Updating Table 3...")
update_cell_page(t3.rows[23].cells[2], "8", bold=True)
update_cell_page(t3.rows[24].cells[2], "8", bold=False)
update_cell_page(t3.rows[25].cells[2], "12", bold=False)

# Expected Table 4 updates:
# Row 1: 5 Implementation -> 14 (bold=True)
# Row 2: 5.1 System Modules -> 14 (bold=False)
# Row 3: 5.2 Algorithms & Execution Pipeline -> 14 (bold=False)
# Row 4: 5.3 Backend API & Asynchronous Microservices -> 15 (bold=False)
# Row 5: 5.4 Mobile Client Engineering -> 15 (bold=False)
# Row 6: 5.5 Bi-Directional WhatsApp Webhook Integration -> 15 (bold=False)
# Row 7: 6 Testing -> 16 (bold=True)
# Row 8: 6.1 Testing Methodology -> 16 (bold=False)
# Row 9: 6.2 Test Cases & Execution Results -> 16 (bold=False)
# Row 10: 6.3 Performance & Stress Testing -> 16 (bold=False)
# Row 11: 7 Results -> 17 (bold=True)
# Row 12: 7.1 Results Obtained -> 17 (bold=False)
# Row 13: 7.2 Screenshots -> 17 (bold=False)
# Row 14: 7.3 Performance Analysis -> 20 (bold=False)
# Row 15: 7.4 Interpretation of Results -> 20 (bold=False)
# Row 16: Conclusion -> 21 (bold=True)
# Row 17: Future Enhancements -> 21 (bold=True)
# Row 18: References -> 22 (bold=True)
# Row 19: Appendix -> 23 (bold=True)
# Row 20: A. Gantt Chart -> 23 (bold=False)
# Row 21: B. Sample Code -> 24 (bold=False)
# Row 22: C. Project SDG & CO Mapping -> 25 (bold=False)
# Row 23: D. QR Code -> 27 (bold=False)
print("Updating Table 4...")
t4_data = [
    (1, "14", True),
    (2, "14", False),
    (3, "14", False),
    (4, "15", False),
    (5, "15", False),
    (6, "15", False),
    (7, "16", True),
    (8, "16", False),
    (9, "16", False),
    (10, "16", False),
    (11, "17", True),
    (12, "17", False),
    (13, "17", False),
    (14, "20", False),
    (15, "20", False),
    (16, "21", True),
    (17, "21", True),
    (18, "22", True),
    (19, "23", True),
    (20, "23", False),
    (21, "24", False),
    (22, "25", False),
    (23, "27", False)
]

for row_idx, page_val, is_bold in t4_data:
    update_cell_page(t4.rows[row_idx].cells[2], page_val, bold=is_bold)

doc.save(TARGET_DOCX)
print("Successfully updated and saved:", TARGET_DOCX)
