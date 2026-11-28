import docx

doc = docx.Document("T.ask_Mini_Project_Report_Final_Submission.docx")
body = doc._element.body

total_drawings = sum(len(el.xpath(".//w:drawing")) for el in body)
print(f"Total drawing elements in body: {total_drawings}")

# Check images and captions in Chapter 6
for i, el in enumerate(body):
    txt = "".join(el.itertext()).strip()
    drawings = len(el.xpath(".//w:drawing"))
    if "Figure 6." in txt or drawings > 0:
        print(f"El {i:3d}: drawings={drawings} | text={txt[:60]}")

print("\nVerifying Headings:")
headings = []
for p in doc.paragraphs:
    t = p.text.strip()
    if any(t.startswith(x) for x in ["1.", "2.", "3.", "4.", "5.", "6.", "7.", "8.", "REFERENCES", "TABLE OF CONTENTS", "ABSTRACT", "DECLARATION", "CERTIFICATE", "PROJECT APPROVAL"]):
        headings.append(t[:60])

for h in headings:
    print(f" - {h}")
