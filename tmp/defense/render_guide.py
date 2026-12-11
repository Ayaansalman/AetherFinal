from pathlib import Path
import re, html, json
from reportlab.pdfgen import canvas
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak, LongTable, TableStyle, Preformatted, KeepTogether
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'output/defense'
FONT=Path('C:/Windows/Fonts')
for name,file in [('Body','arial.ttf'),('Bold','arialbd.ttf'),('Italic','ariali.ttf'),('Mono','consola.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(FONT/file)))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='Bold',italic='Italic',boldItalic='Bold')
W,H=A4; M=43; WIDTH=W-2*M
INK=colors.HexColor('#14272D'); ACC=colors.HexColor('#236B61'); MUTED=colors.HexColor('#5A6B70')
STYLES={
'body':ParagraphStyle('BodyText',fontName='Body',fontSize=10.1,leading=14.1,textColor=INK,spaceAfter=7.2,splitLongWords=True),
'h1':ParagraphStyle('Title',fontName='Bold',fontSize=27,leading=33,textColor=colors.black,spaceAfter=20),
'h2':ParagraphStyle('Chapter',fontName='Bold',fontSize=18,leading=23,textColor=INK,spaceBefore=18,spaceAfter=13,keepWithNext=True),
'h3':ParagraphStyle('Subhead',fontName='Bold',fontSize=12,leading=16,textColor=ACC,spaceBefore=11,spaceAfter=6,keepWithNext=True),
'q':ParagraphStyle('Question',fontName='Bold',fontSize=10.5,leading=14.2,textColor=INK,spaceBefore=8,spaceAfter=5,keepWithNext=True),
'path':ParagraphStyle('File',fontName='Bold',fontSize=9,leading=12,textColor=ACC,spaceBefore=8,spaceAfter=4,keepWithNext=True,splitLongWords=True),
'small':ParagraphStyle('Small',fontName='Body',fontSize=8.5,leading=11.5,textColor=MUTED,spaceAfter=6,splitLongWords=True),
'bullet':ParagraphStyle('BulletText',fontName='Body',fontSize=10.1,leading=14.1,textColor=INK,leftIndent=12,firstLineIndent=-9,spaceAfter=5,splitLongWords=True),
'cell':ParagraphStyle('Cell',fontName='Body',fontSize=8.5,leading=11.3,textColor=INK,splitLongWords=True,spaceAfter=0),
'headcell':ParagraphStyle('HeadCell',fontName='Bold',fontSize=8.6,leading=11.4,textColor=colors.white,splitLongWords=True),
'code':ParagraphStyle('Code',fontName='Mono',fontSize=7.4,leading=10.1,textColor=INK,spaceBefore=5,spaceAfter=8),
}

def normalize(s):
    return s.replace('\u2011','-').replace('\u2013','-').replace('\u2014','-').replace('\u00a0',' ')

def inline(s):
    s=html.escape(normalize(s))
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'`([^`]+)`',r'<font name="Mono">\1</font>',s)
    s=re.sub(r'(https://[^\s<]+)',lambda m:f'<link href="{m[1]}" color="#236B61">{m[1]}</link>',s)
    return s

class Guide(BaseDocTemplate):
    def __init__(self,filename):
        super().__init__(str(filename),pagesize=A4,leftMargin=M,rightMargin=M,topMargin=44,bottomMargin=42,
            title='AETHER Technical Defense Preparation Guide',author='Prepared for Muhammad Ayaan Salman and Zain Ul Hassan')
        self.addPageTemplates(PageTemplate(id='normal',frames=[Frame(M,42,WIDTH,H-86,id='content',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=self.decorate))
        self.hcount=0;self.current='';self.seen=[]
    def beforeDocument(self):
        self.hcount=0;self.current='';self.seen=[]
    def decorate(self,c,doc):
        c.saveState()
        if doc.page>1:
            c.setFont('Body',8);c.setFillColor(MUTED)
            c.drawString(M,H-26,'AETHER  /  Technical defense preparation')
            c.drawRightString(W-M,25,str(doc.page))
            c.drawString(M,25,'Code snapshot 22 October 2026')
        c.restoreState()
    def afterFlowable(self,f):
        if isinstance(f,Paragraph) and f.style.name=='Chapter':
            txt=f.getPlainText();key=f'chapter-{self.hcount}';self.hcount+=1
            self.canv.bookmarkPage(key);self.canv.addOutlineEntry(txt,key,0,False)
            self.notify('TOCEntry',(0,txt,self.page,key));self.seen.append({'title':txt,'page':self.page})

def table(rows):
    n=len(rows[0])
    if n==2: ratios=[.35,.65]
    elif n==3:ratios=[.26,.30,.44]
    elif n==4:ratios=[.22,.17,.24,.37]
    else:ratios=[1/n]*n
    data=[]
    for i,row in enumerate(rows):
        data.append([Paragraph(inline(x),STYLES['headcell' if i==0 else 'cell']) for x in row])
    t=LongTable(data,colWidths=[WIDTH*x for x in ratios],repeatRows=1,hAlign='LEFT',splitByRow=1)
    t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),ACC),('VALIGN',(0,0),(-1,-1),'TOP'),
        ('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),
        ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#F0F5F3'),colors.white]),
        ('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#D5E1DC')),
    ]))
    return t

source=(OUT/'AETHER_Defense_Guide.md').read_text(encoding='utf-8')
lines=source.splitlines();story=[]
story+=[Spacer(1,76),Paragraph('AETHER',STYLES['h1']),Paragraph('Technical Defense<br/>Preparation Guide',STYLES['h1']),Spacer(1,18),
    Paragraph('Muhammad Ayaan Salman and Zain Ul Hassan',STYLES['body']),
    Paragraph('60 percent implementation defense<br/>23 October 2026',STYLES['body']),Spacer(1,27),
    Paragraph('Code grounded explanations, failure scenarios, documentation corrections, a file catalog and 76 evaluator questions with defensible answers.',STYLES['body']),Spacer(1,20),
    Paragraph('Read the system explanation first. Use the question bank to rehearse and the companion code atlas to locate the exact implementation.',STYLES['small']),
    Paragraph('Audited 22 October 2026. Current checks: 315 backend tests, 38 frontend behavior tests, build and lint passed. Three saved samples passed separate Chromium QA. Fresh provider reliability was not remeasured.',STYLES['small']),PageBreak()]
toc=TableOfContents();toc.levelStyles=[ParagraphStyle('TOC0',fontName='Body',fontSize=9.5,leading=11.5,textColor=INK,leftIndent=0,firstLineIndent=0,spaceBefore=1.5)]
contents_style=ParagraphStyle('ContentsTitle',parent=STYLES['h2'])
story += [Paragraph('Contents',contents_style),toc,PageBreak()]
i=1
while i<len(lines) and not lines[i].startswith('## '):i+=1
while i<len(lines):
    line=lines[i].strip()
    if not line:i+=1;continue
    if line.startswith('## '):
        if re.match(r'^## (25 |28 |31 )',line) and story and not isinstance(story[-1],PageBreak):story.append(PageBreak())
        story.append(Paragraph(inline(line[3:]),STYLES['h2']));i+=1;continue
    if line.startswith('### '):story.append(Paragraph(inline(line[4:]),STYLES['h3']));i+=1;continue
    if line.startswith('```'):
        code=[];i+=1
        while i<len(lines) and not lines[i].startswith('```'):code.append(normalize(lines[i]));i+=1
        story.append(Preformatted('\n'.join(code),STYLES['code']));i+=1;continue
    if line.startswith('|'):
        rows=[]
        while i<len(lines) and lines[i].strip().startswith('|'):
            row=[x.strip() for x in lines[i].strip().strip('|').split('|')]
            if not all(re.fullmatch(r'[: -]+',x) for x in row):rows.append(row)
            i+=1
        story += [table(rows),Spacer(1,9)];continue
    if line.startswith('- ') or re.match(r'^\d+\. ',line):
        s='- '+line[2:] if line.startswith('- ') else line
        story.append(Paragraph(inline(s),STYLES['bullet']));i+=1;continue
    if re.fullmatch(r'\*\*.+\*\*',line):
        style='path' if ('aether-' in line or line.startswith('**scripts/')) else 'q'
        story.append(Paragraph(inline(line[2:-2]),STYLES[style]));i+=1;continue
    parts=[line];i+=1
    while i<len(lines) and lines[i].strip() and not re.match(r'^(#|\||```|- |\d+\. |\*\*)',lines[i].strip()):
        parts.append(lines[i].strip());i+=1
    story.append(Paragraph(inline(' '.join(parts)),STYLES['body']))

doc=Guide(OUT/'AETHER_Defense_Guide.pdf')
doc.multiBuild(story)
(ROOT/'tmp/defense/pdf_contents.json').write_text(json.dumps(doc.seen,indent=2),encoding='utf-8')
print(f'PDF created with {doc.page} pages')
