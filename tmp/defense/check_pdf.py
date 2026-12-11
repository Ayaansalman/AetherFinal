from pathlib import Path
import json,re
import pypdfium2 as pdfium
from PIL import Image,ImageDraw,ImageOps
from pypdf import PdfReader
import pdfplumber

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'tmp/defense/rendered'
OUT.mkdir(exist_ok=True)
path=ROOT/'output/defense/AETHER_Defense_Guide.pdf'
pdf=pdfium.PdfDocument(path)
for i,p in enumerate(pdf):
    image=p.render(scale=1.25).to_pil()
    image.save(OUT/f'page-{i+1:03}.png')

for start in range(0,len(pdf),9):
    sheet=Image.new('RGB',(1080,1590),'#dfe4e2');d=ImageDraw.Draw(sheet)
    for j in range(9):
        i=start+j
        if i>=len(pdf):break
        image=Image.open(OUT/f'page-{i+1:03}.png')
        thumb=ImageOps.contain(image,(344,493))
        x=(j%3)*360+8;y=(j//3)*530+24
        sheet.paste(thumb,(x,y));d.text((x,y-17),f'Page {i+1}',fill='black')
    sheet.save(OUT/f'contact-{start//9+1:02}.png')

reader=PdfReader(path)
text='\n'.join(p.extract_text() or '' for p in reader.pages)
checks={'pages':len(reader.pages),'has_questions':all(f'{n} ' in text for n in range(1,77)),
        'missing_placeholders':bool(re.search(r'\{\{[^}]+\}\}|TODO|PLACEHOLDER',text)),
        'empty_pages':[i+1 for i,p in enumerate(reader.pages) if len(p.extract_text() or '')<40],
        'replacement_glyphs':text.count('\ufffd'),'outlines':len(reader.outline),'margin_violations':[]}
with pdfplumber.open(path) as p:
    for i,page in enumerate(p.pages):
        for c in page.chars:
            if c['x0']<40 or c['x1']>page.width-39:
                checks['margin_violations'].append({'page':i+1,'text':c['text'],'x0':round(c['x0'],1),'x1':round(c['x1'],1)})
(ROOT/'tmp/defense/pdf_checks.json').write_text(json.dumps(checks,indent=2),encoding='utf-8')
print(json.dumps(checks,indent=2))
