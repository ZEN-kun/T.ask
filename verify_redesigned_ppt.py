import pptx, os

path = r'c:\Users\hifzu\Downloads\T.ask\T.ask_Methodist_College_Redesigned_Presentation.pptx'
prs = pptx.Presentation(path)
print('Total slides:', len(prs.slides))
size_kb = os.path.getsize(path) / 1024
print(f'File size: {size_kb:.2f} KB ({size_kb/1024:.2f} MB)')

for i, s in enumerate(prs.slides):
    pictures = [sh.name for sh in s.shapes if sh.shape_type == pptx.enum.shapes.MSO_SHAPE_TYPE.PICTURE]
    tables = [sh.name for sh in s.shapes if sh.has_table]
    titles = [sh.text.replace('\n', ' ')[:35] for sh in s.shapes if sh.has_text_frame and sh.text.strip()]
    t = titles[0] if titles else 'No Text'
    print(f'Slide {i+1:02d}: "{t}" | Pics={len(pictures)} | Tables={len(tables)}')
