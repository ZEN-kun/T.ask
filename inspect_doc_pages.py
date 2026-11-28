import docx

doc = docx.Document('T.ask_Mini_Project_Report_Updated.docx')
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if any(txt.startswith(x) for x in ['1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', 'REFERENCES']):
        page_breaks = [r for r in p.runs if any(c.tag.endswith('br') and c.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}type') == 'page' for c in r._element)]
        print(f"P{i:3d} (has_pb={len(page_breaks) > 0}): {txt[:55]}")
