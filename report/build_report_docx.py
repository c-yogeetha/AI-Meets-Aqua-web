from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image, ImageDraw, ImageFont
import json, os

ROOT=Path('/data/workspace/AI-Meets-Aqua-web')
E=ROOT/'report/evidence'
OUT=ROOT/'report'
DOCX=OUT/'AI_Meets_Aqua_STQA_Activity_Report.docx'
NAVY='123447'; TEAL='0B7F87'; AQUA='22A6A1'; PALE='EAF4F4'; LIGHT='F2F6F8'; DARK='233746'; GREY='617684'; WHITE='FFFFFF'; GOLD='D58A30'; RED='B74B4B'; GREEN='23795B'

# ---------- Original figures for the report ----------
def font(size,bold=False):
    candidates=[
      '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
      '/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf']
    for f in candidates:
        if Path(f).exists(): return ImageFont.truetype(f,size)
    return ImageFont.load_default()

def rounded(draw, box, fill, outline=NAVY, radius=18, width=3):
    draw.rounded_rectangle(box, radius=radius, fill='#'+fill, outline='#'+outline, width=width)

def arrow(draw, start, end, fill=NAVY, width=5):
    draw.line([start,end], fill='#'+fill, width=width)
    import math
    a=math.atan2(end[1]-start[1], end[0]-start[0])
    l=18
    p1=(end[0]-l*math.cos(a-0.45), end[1]-l*math.sin(a-0.45))
    p2=(end[0]-l*math.cos(a+0.45), end[1]-l*math.sin(a+0.45))
    draw.polygon([end,p1,p2], fill='#'+fill)

def make_arch():
    w,h=1800,980
    im=Image.new('RGB',(w,h),'#F6FAFB'); d=ImageDraw.Draw(im)
    d.text((80,42),'AI MEETS AQUA | APPLICATION ARCHITECTURE',font=font(34,True),fill='#'+NAVY)
    d.text((80,96),'Video-based fish tracking and behavioural-indicator workflow',font=font(22),fill='#'+GREY)
    boxes=[
      ((70,200,370,355),'WEB CLIENT','Next.js 15\nBrowser / mobile UI','DCEEF0',TEAL),
      ((470,200,780,355),'API LAYER','FastAPI REST\nOpenAPI 3.1','E7EFF8',NAVY),
      ((890,200,1200,355),'INGEST & JOBS','Upload validation\nSingle-worker queue','F4EFE2',GOLD),
      ((1320,155,1690,335),'BASELINE CV','MOG2 + hue cues\nWatershed / tracking','E6F4EA',GREEN),
      ((1320,385,1690,565),'LEARNED ADAPTER','ONNX / external adapter\nGated until evaluation','F9EDED',RED),
      ((890,610,1200,785),'FEATURES','Tracks + kinematics\nQuality / reliability','E7EFF8',NAVY),
      ((470,610,780,785),'RULES ENGINE','YAML weights / thresholds\nIndicative project score','DCEEF0',TEAL),
      ((70,610,370,785),'OUTPUTS','Annotated MP4 / PDF\nHistory / recommendations','EAF4F4',AQUA)
    ]
    for box,title,body,fill,accent in boxes:
        rounded(d,box,fill,accent,20,4)
        x1,y1,x2,y2=box
        d.rounded_rectangle((x1,y1,x2,y1+46),radius=18,fill='#'+accent)
        d.rectangle((x1,y1+27,x2,y1+46),fill='#'+accent)
        d.text((x1+18,y1+9),title,font=font(19,True),fill='white')
        for j,line in enumerate(body.split('\n')):
            d.text((x1+18,y1+70+j*36),line,font=font(18),fill='#'+DARK)
    arrow(d,(370,278),(470,278)); arrow(d,(780,278),(890,278)); arrow(d,(1200,260),(1320,245))
    arrow(d,(1200,305),(1320,465)); arrow(d,(1505,335),(1505,385))
    arrow(d,(1320,505),(1200,675)); arrow(d,(1320,270),(1200,675))
    arrow(d,(890,695),(780,695)); arrow(d,(470,695),(370,695))
    d.text((70,855),'Data persistence: SQLite (metadata) + local filesystem (uploaded video, annotated output and reports).',font=font(18),fill='#'+GREY)
    d.text((70,895),'Current application mode: classical baseline. ONNX weights were absent and the learned detector was not eligible in this run.',font=font(17,True),fill='#'+RED)
    p=E/'project-architecture.png'; im.save(p); return p

def make_lifecycle():
    w,h=1800,760
    im=Image.new('RGB',(w,h),'#F6FAFB'); d=ImageDraw.Draw(im)
    d.text((80,42),'MODULE 4 | SOFTWARE QUALITY ASSURANCE LIFE CYCLE',font=font(34,True),fill='#'+NAVY)
    phases=[
      ('1. REQUIREMENTS','Use cases, supported footage,\nacceptance and risk limits',TEAL),
      ('2. DESIGN','API contracts, data flow,\nprivacy and model gates',NAVY),
      ('3. IMPLEMENT','Frontend, backend,\nCV pipeline and scoring',GOLD),
      ('4. VERIFY','Unit, API, browser,\nvideo fixtures and regression',GREEN),
      ('5. RELEASE','Versioned artifacts,\nreview and rollback plan',AQUA),
      ('6. OPERATE','Monitor, collect feedback,\nre-evaluate and improve',RED)]
    x0=55; bw=255; gap=38; y=205
    for i,(title,body,colour) in enumerate(phases):
        x=x0+i*(bw+gap)
        rounded(d,(x,y,x+bw,y+230),'FFFFFF',colour,22,4)
        d.rounded_rectangle((x,y,x+bw,y+62),radius=20,fill='#'+colour)
        d.rectangle((x,y+35,x+bw,y+62),fill='#'+colour)
        d.text((x+16,y+18),title,font=font(18,True),fill='white')
        for j,line in enumerate(body.split('\n')):
            d.text((x+15,y+100+j*39),line,font=font(16),fill='#'+DARK)
        if i<len(phases)-1: arrow(d,(x+bw+3,y+115),(x+bw+gap-6,y+115),NAVY,5)
    d.rounded_rectangle((180,535,1620,665),radius=20,fill='#E8F3F4',outline='#0B7F87',width=3)
    d.text((215,565),'CONTINUOUS QUALITY CONTROLS',font=font(21,True),fill='#'+TEAL)
    d.text((215,605),'Traceability  •  secure handling  •  repeatable tests  •  versioned data/model  •  measured acceptance  •  human review',font=font(18),fill='#'+DARK)
    p=E/'sqa-lifecycle.png'; im.save(p); return p

arch=make_arch(); life=make_lifecycle()

# ---------- DOCX utilities ----------
doc=Document()
sec=doc.sections[0]
sec.page_width=Inches(8.27); sec.page_height=Inches(11.69)
sec.top_margin=Inches(.62); sec.bottom_margin=Inches(.62); sec.left_margin=Inches(.68); sec.right_margin=Inches(.68)
sec.header_distance=Inches(.28); sec.footer_distance=Inches(.28)
sec.different_first_page_header_footer=True

styles=doc.styles
normal=styles['Normal']; normal.font.name='Aptos'; normal.font.size=Pt(9.5); normal.font.color.rgb=RGBColor.from_string(DARK)
normal.paragraph_format.space_after=Pt(5); normal.paragraph_format.line_spacing=1.08
for style_name,size,color in [('Title',30,NAVY),('Heading 1',19,NAVY),('Heading 2',13,TEAL),('Heading 3',10,DARK)]:
    st=styles[style_name]; st.font.name='Aptos Display'; st.font.size=Pt(size); st.font.bold=True; st.font.color.rgb=RGBColor.from_string(color)
    st.paragraph_format.space_before=Pt(7); st.paragraph_format.space_after=Pt(5); st.paragraph_format.keep_with_next=True

def set_cell_shading(cell, fill):
    tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),fill); tcPr.append(shd)

def set_cell_border(cell, **kwargs):
    tc=cell._tc; tcPr=tc.get_or_add_tcPr(); borders=tcPr.first_child_found_in('w:tcBorders')
    if borders is None: borders=OxmlElement('w:tcBorders'); tcPr.append(borders)
    for edge in ('top','left','bottom','right','insideH','insideV'):
        if edge in kwargs:
            tag='w:{}'.format(edge); element=borders.find(qn(tag))
            if element is None: element=OxmlElement(tag); borders.append(element)
            for key,val in kwargs[edge].items(): element.set(qn('w:'+key),str(val))

def set_repeat_table_header(row):
    trPr=row._tr.get_or_add_trPr(); tblHeader=OxmlElement('w:tblHeader'); tblHeader.set(qn('w:val'),'true'); trPr.append(tblHeader)

def field(paragraph, code):
    r=paragraph.add_run()
    fldChar1=OxmlElement('w:fldChar'); fldChar1.set(qn('w:fldCharType'),'begin')
    instr=OxmlElement('w:instrText'); instr.set(qn('xml:space'),'preserve'); instr.text=code
    fldChar2=OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'),'end')
    r._r.append(fldChar1); r._r.append(instr); r._r.append(fldChar2)

# Header/footer moved to the second section after the cover page.

def para(text='',bold_prefix=None,style=None,align=None,italic=False):
    p=doc.add_paragraph(style=style)
    if align is not None: p.alignment=align
    if bold_prefix and text.startswith(bold_prefix):
        r=p.add_run(bold_prefix); r.bold=True
        p.add_run(text[len(bold_prefix):])
    else:
        r=p.add_run(text); r.italic=italic
    return p

def heading(text,level=1):
    return doc.add_heading(text,level=level)

def bullets(items):
    for item in items:
        p=doc.add_paragraph(style='List Bullet'); p.paragraph_format.space_after=Pt(2); p.add_run(item)

def numbered(items):
    for item in items:
        p=doc.add_paragraph(style='List Number'); p.paragraph_format.space_after=Pt(2); p.add_run(item)

def table(headers,rows,widths=None,font_size=8.0):
    t=doc.add_table(rows=1,cols=len(headers)); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
    t.style='Table Grid'
    if widths:
        for col,w in zip(t.columns,widths): col.width=Inches(w)
    for i,h in enumerate(headers):
        c=t.rows[0].cells[i]; set_cell_shading(c,NAVY); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
        p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(1); rr=p.add_run(h); rr.bold=True; rr.font.size=Pt(font_size); rr.font.color.rgb=RGBColor(255,255,255)
    set_repeat_table_header(t.rows[0])
    for ridx,row in enumerate(rows):
        cells=t.add_row().cells
        trPr=t.rows[-1]._tr.get_or_add_trPr(); cant=OxmlElement('w:cantSplit'); trPr.append(cant)
        for i,val in enumerate(row):
            c=cells[i]; c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            if widths: c.width=Inches(widths[i])
            if ridx%2==1: set_cell_shading(c,LIGHT)
            p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(1); p.paragraph_format.line_spacing=1.0
            rr=p.add_run(str(val)); rr.font.size=Pt(font_size); rr.font.color.rgb=RGBColor.from_string(DARK)
            if i==0: rr.bold=True
        for c in cells: set_cell_border(c,top={'val':'single','sz':'3','color':'D6E3E8'},bottom={'val':'single','sz':'3','color':'D6E3E8'},left={'val':'single','sz':'3','color':'D6E3E8'},right={'val':'single','sz':'3','color':'D6E3E8'})
    doc.add_paragraph().paragraph_format.space_after=Pt(1)
    return t

def picture(path,width=6.8):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(2); p.paragraph_format.keep_together=True; p.paragraph_format.keep_with_next=True
    p.add_run().add_picture(str(path),width=Inches(width))
    return p

def caption(text):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(5)
    r=p.add_run(text); r.italic=True; r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(GREY); p.paragraph_format.keep_together=True; p.paragraph_format.keep_with_next=False
    return p

def page_title(kicker,title,subtitle=None):
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(2)
    r=p.add_run(kicker.upper()); r.bold=True; r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(TEAL)
    heading(title,1)
    if subtitle:
        p=doc.add_paragraph(subtitle); p.paragraph_format.space_after=Pt(8)
        for rr in p.runs: rr.italic=True; rr.font.size=Pt(9); rr.font.color.rgb=RGBColor.from_string(GREY)

def small_note(text):
    p=doc.add_paragraph(); p.paragraph_format.left_indent=Inches(.12); p.paragraph_format.right_indent=Inches(.12); p.paragraph_format.space_before=Pt(4); p.paragraph_format.space_after=Pt(5)
    r=p.add_run(text); r.italic=True; r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(GREY)

# ---------- Page 1: reference-matched Atria cover ----------
# The first section is cover-only: no running header/footer, with a fine page border.
sec.top_margin=Inches(.48); sec.bottom_margin=Inches(.48); sec.left_margin=Inches(.58); sec.right_margin=Inches(.58)
sec.header_distance=Inches(.18); sec.footer_distance=Inches(.18)
sec.different_first_page_header_footer=True
first_h=sec.first_page_header; first_h.is_linked_to_previous=False; first_h.paragraphs[0].clear()
first_f=sec.first_page_footer; first_f.is_linked_to_previous=False; first_f.paragraphs[0].clear()
pgBorders=OxmlElement('w:pgBorders'); pgBorders.set(qn('w:offsetFrom'),'page')
for edge in ('top','left','bottom','right'):
    el=OxmlElement('w:'+edge); el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'7'); el.set(qn('w:space'),'18'); el.set(qn('w:color'),'777777'); pgBorders.append(el)
sec._sectPr.append(pgBorders)

def cover_line(text,size,bold=False,before=0,after=3):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before=Pt(before); p.paragraph_format.space_after=Pt(after)
    p.paragraph_format.keep_together=True
    r=p.add_run(text); r.font.name='Times New Roman'; r.font.size=Pt(size); r.bold=bold
    r.font.color.rgb=RGBColor(0,0,0)
    return p

p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before=Pt(10); p.paragraph_format.space_after=Pt(16)
# Atria / Silver Jubilee masthead following the reference hierarchy.
t=doc.add_table(rows=1,cols=2); t.alignment=WD_TABLE_ALIGNMENT.CENTER
t.columns[0].width=Inches(4.75); t.columns[1].width=Inches(2.05)
tpr=t._tbl.tblPr; borders=OxmlElement('w:tblBorders')
for edge in ('top','left','bottom','right','insideH','insideV'):
    b=OxmlElement('w:'+edge); b.set(qn('w:val'),'nil'); borders.append(b)
tpr.append(borders)
left=t.cell(0,0); right=t.cell(0,1)
p=left.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.LEFT; p.paragraph_format.space_after=Pt(0)
r=p.add_run('ATRIA'); r.bold=True; r.font.name='Arial'; r.font.size=Pt(26); r.font.color.rgb=RGBColor.from_string('9E1B32')
p=left.add_paragraph(); p.paragraph_format.space_after=Pt(0)
r=p.add_run('INSTITUTE OF TECHNOLOGY'); r.bold=True; r.font.name='Arial'; r.font.size=Pt(11); r.font.color.rgb=RGBColor.from_string('9E1B32')
p=left.add_paragraph(); p.paragraph_format.space_after=Pt(0)
r=p.add_run('(AN AUTONOMOUS INSTITUTION) | BENGALURU | ESTD. 2000'); r.font.name='Arial'; r.font.size=Pt(7); r.font.color.rgb=RGBColor.from_string('555555')
p=right.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.RIGHT; p.paragraph_format.space_after=Pt(0)
r=p.add_run('25'); r.bold=True; r.font.name='Arial'; r.font.size=Pt(27); r.font.color.rgb=RGBColor.from_string('9E1B32')
p=right.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.RIGHT; p.paragraph_format.space_after=Pt(0)
r=p.add_run('SILVER JUBILEE'); r.bold=True; r.font.name='Arial'; r.font.size=Pt(9); r.font.color.rgb=RGBColor.from_string('9E1B32')
p=right.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.RIGHT; p.paragraph_format.space_after=Pt(0)
r=p.add_run('2000–2025'); r.font.name='Arial'; r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string('555555')

cover_line('ACTIVITY REPORT FOR SOFTWARE TESTING AND',18,True,0,1)
cover_line('QUALITY ASSURANCE (BSTQB515)',18,True,0,16)
cover_line('On',15,True,0,14)
cover_line('AI Meets Aqua - Video-Based Fish Behaviour Tracking',16,True,0,1)
cover_line('and Behavioural Indicator Decision Support',16,True,0,25)
cover_line('Submitted by',14,True,0,8)
cover_line('C Yogeetha',16,True,0,2)
cover_line('1AT24CS045',14,True,0,2)
cover_line('V Semester - CSE A',14,True,0,22)
cover_line('Under the Guidance of',14,False,0,5)
cover_line('Mrs. Jyothi Narayanamurthy',15,True,0,3)
cover_line('Department of CSE',13,False,0,10)

p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before=Pt(8); p.paragraph_format.space_after=Pt(1); p.paragraph_format.keep_together=True
p.add_run().add_picture(str(OUT/'atria-crest.jpg'),width=Inches(1.25))
cover_line('DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING',13,True,0,2)
cover_line('ATRIA INSTITUTE OF TECHNOLOGY',13,True,0,2)
cover_line('BENGALURU - 560024',12,True,0,5)
cover_line('Academic Year 2026-27',11,False,0,1)
cover_line('Submission deadline: 21 December 2026',11,False,0,0)

# Body starts in a new section so its running header/footer cannot drift onto the cover.
sec2=doc.add_section(WD_SECTION.NEW_PAGE)
sec2.page_width=Inches(8.27); sec2.page_height=Inches(11.69)
sec2.top_margin=Inches(.72); sec2.bottom_margin=Inches(.78); sec2.left_margin=Inches(.68); sec2.right_margin=Inches(.68)
sec2.header_distance=Inches(.28); sec2.footer_distance=Inches(.34)
sec2.different_first_page_header_footer=False
sec2.header.is_linked_to_previous=False; sec2.footer.is_linked_to_previous=False
# Apply a single consistent page frame to every body page; the cover is framed in the PDF export.
body_borders=OxmlElement('w:pgBorders'); body_borders.set(qn('w:offsetFrom'),'page')
for edge in ('top','left','bottom','right'):
    el=OxmlElement('w:'+edge); el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'7'); el.set(qn('w:space'),'16'); el.set(qn('w:color'),'777777'); body_borders.append(el)
sec2._sectPr.append(body_borders)
header=sec2.header
ht=header.add_table(rows=1,cols=2,width=Inches(6.9)); ht.alignment=WD_TABLE_ALIGNMENT.CENTER
ht.columns[0].width=Inches(3.7); ht.columns[1].width=Inches(3.2)
for cell in ht.rows[0].cells: set_cell_border(cell,bottom={'val':'single','sz':'10','color':TEAL})
p=ht.cell(0,0).paragraphs[0]; p.paragraph_format.space_after=Pt(2); r=p.add_run('AI MEETS AQUA'); r.bold=True; r.font.size=Pt(9); r.font.color.rgb=RGBColor.from_string(NAVY)
p=ht.cell(0,1).paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.RIGHT; p.paragraph_format.space_after=Pt(2); r=p.add_run('STQA  |  BSTQB515  |  2026-27'); r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(GREY)
footer=sec2.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
footer.paragraph_format.space_before=Pt(2); footer.paragraph_format.space_after=Pt(0)
r=footer.add_run('C Yogeetha  |  1AT24CS045   |   Atria Institute of Technology')
r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(GREY)

# ---------- Page 2: abstract and navigation ----------
page_title('Report overview','Abstract and Course Alignment')
para('This report records four Software Testing and Quality Assurance activities completed or examined through the AI Meets Aqua fish-behaviour analysis project. The report uses an independent, student-authored description of the project and its actual software behaviour. It covers black-box testing of the public OrangeHRM demonstration system, testing of the AI Meets Aqua video-analysis workflow, REST API verification using a Postman-compatible collection executed with Newman, and a Module 4 discussion of software quality assurance architecture and life-cycle controls.')
para('AI Meets Aqua accepts aquarium video and applies a classical computer-vision baseline to detect and track fish, extract movement and position indicators, and calculate a configurable behavioural score. The score is an indicative software output; it is not clinically validated and must not be interpreted as a veterinary diagnosis. The learned ONNX detector is not currently eligible in the application because a validated model artifact and independent goldfish hold-out evaluation are not yet available.')
heading('Report contents',2)
table(['Section','Topic','Page'],[
('1','HRMS page testing - OrangeHRM public demo','3'),
('2','AI testing - AI Meets Aqua baseline video analysis','7'),
('3','API testing - application REST API with Newman','10'),
('4','Module 4 seminar - SQA architecture and life cycle','12-13'),
('5','Conclusion and references','14'),
('Appendix A','HRMS browser screenshots','4-6'),
('Appendix B','AI analysis and fish key-frame evidence','8-9'),
('Appendix C','Newman API execution evidence','11'),
('Appendix D','AI Meets Aqua application interface captures','15'),
('Appendix E','Faculty interaction photograph','16')
],widths=[.8,4.9,1.2],font_size=7.6)
heading('Course outcome alignment',2)
table(['Outcome','Application in this report'],[
('CO2','Black-box and white-box test design, expected results, negative cases, API assertions and evidence-based status reporting.'),
('CO3','Web application and REST API testing, browser automation, upload workflow checks and response validation.'),
('CO4','SQA architecture, life-cycle stages, quality attributes, release gates, risk ownership and continuous improvement.')
],widths=[.85,6.05],font_size=8.1)
heading('Evidence convention',2)
para('PASS means the stated check was executed in the recorded environment and its expected result was observed. PENDING means the required evidence or acceptance gate is not yet available. A successful workflow demonstration does not establish detector accuracy. Synthetic video fixtures, public demo tests and the separate Kaggle dataset-preparation output are identified as such; they are not presented as owner-footage validation.')
doc.add_page_break()

# ---------- Page 3: HRMS testing ----------
page_title('Activity 1','HRMS Page Testing - OrangeHRM')
heading('Aim and test environment',2)
para('The objective was to apply black-box functional testing to a Human Resource Management System (HRMS) login workflow. The OrangeHRM public demonstration site was accessed using Chromium browser automation through Playwright on the InstaBox workstation. No employee records were edited or deleted. The test set covers page loading, password masking, required-field validation, invalid credentials, successful authentication and logout/session protection.')
heading('Test cases and observed results',2)
table(['ID','Test scenario','Expected result','Observed result','Status'],[
('HR-01','Open login URL','Login page and controls render','Login heading and form rendered','PASS'),
('HR-02','Password masking','Entered characters are hidden','Input type is password','PASS'),
('HR-03','Submit empty form','Required-field validation appears','Required validation displayed','PASS'),
('HR-04','Incorrect password','Authentication is rejected','Invalid credentials message displayed','PASS'),
('HR-05','Valid published demo login','Dashboard loads after authentication','Dashboard heading rendered','PASS'),
('HR-06','Logout and revisit dashboard URL','Session ends; protected page redirects','Login page shown after logout and protected URL revisit','PASS')
],widths=[.58,1.55,1.7,2.35,.65],font_size=7.2)
heading('Result and testing interpretation',2)
para('All six browser test cases passed (6/6). The tests combine positive testing (valid demo credentials), negative testing (incorrect password), boundary/validation testing (empty fields), control inspection (password masking) and session-state testing (logout followed by direct protected-page access). The result applies only to the public OrangeHRM demo and the test session recorded on 16 December 2026.')
small_note('Evidence: Appendix A contains the original Playwright browser screenshots captured in the InstaBox workstation session.')
doc.add_page_break()

# ---------- Pages 4-5: HRMS evidence ----------
page_title('Appendix A','OrangeHRM Browser Evidence (1 of 2)','Screenshots are original browser captures from the 16 December 2026 test session.')
picture(E/'orangehrm-01-login.png',6.55); caption('Figure A1. HR-01 - OrangeHRM login page and visible form controls.')
picture(E/'orangehrm-02-password.png',6.55); caption('Figure A2. HR-02 - Password field verified as a masked password input.')
doc.add_page_break()
page_title('Appendix A','OrangeHRM Browser Evidence (2 of 2)','Negative and authenticated-session cases.')
picture(E/'orangehrm-03-empty.png',6.55); caption('Figure A3. HR-03 - Required-field validation after submitting an empty login form.')
picture(E/'orangehrm-04-invalid.png',6.55); caption('Figure A4. HR-04 - Invalid credentials are rejected.')
doc.add_page_break()
page_title('Appendix A','OrangeHRM Browser Evidence (continued)','Successful authentication and logout/session checks.')
picture(E/'orangehrm-05-dashboard.png',5.25); caption('Figure A5. HR-05 - Dashboard shown after using the published demo credentials.')
picture(E/'orangehrm-06-logout.png',5.25); caption('Figure A6. HR-06 - Login page after logout and protected dashboard URL revisit.')
doc.add_page_break()

# ---------- Page 7: AI testing ----------
page_title('Activity 2','AI Testing - AI Meets Aqua Video Analysis')
heading('Project scope and execution boundary',2)
para('AI Meets Aqua is a video-based fish tracking and caretaker decision-support prototype. The current application mode exercised here was the classical CV baseline (MOG2/background subtraction with hue-based grouping and tracking, followed by kinematic feature extraction and YAML-configured rule scoring). The application is deliberately modular: an ONNX or external detector can be connected through an adapter, but the learned detector is gated and is not selected unless its independent evaluation record meets the project acceptance thresholds.')
heading('Execution environment',2)
bullets([
'InstaBox Linux workstation; Python 3.13.5; FastAPI backend; Next.js 15.5.29 frontend; Chromium browser.',
'Backend launched with ANALYZER=baseline. SQLite stores tank, video and job metadata; uploaded and rendered files are stored on the local filesystem.',
'Two repository sample fixtures, samples/calm.mp4 and samples/stressed_one.mp4, were uploaded through the real REST workflow. The repository identifies them as deterministic/synthetic test fixtures, not as independent field recordings.'
])
heading('AI test cases and evidence status',2)
table(['ID','Test scenario','Observed result','Status'],[
('AI-01','Read health, system status and scoring configuration','HTTP 200. Baseline mode active; ONNX ineligible because goldfish.onnx is absent.','PASS'),
('AI-02','Upload stressed_one.mp4 and poll job','Job completed (100%). 20 s, 640x360, 15 fps; 3 tracks; indicative tank score 45 (Moderate); one individual flagged.','PASS - workflow'),
('AI-03','Upload calm.mp4 and poll job','Job completed (100%). 3 tracks; indicative tank score 15 (Normal); zero stressed individuals.','PASS - workflow'),
('AI-04','Retrieve annotated video and key frames','Annotated MP4 and six key-frame images returned for the completed analysis.','PASS'),
('AI-05','Load an eligible learned ONNX model','Not met: the goldfish.onnx weights file and independent evaluation record were not present.','PENDING'),
('AI-06','Measure model precision, recall and mAP on owner-labelled hold-out footage','No independently labelled owner goldfish hold-out clips are recorded in the repository.','PENDING')
],widths=[.58,1.75,3.9,.8],font_size=7.1)
heading('Separate dataset-preparation milestone',2)
para('The separate Kaggle dataset-preparation run completed and retained 3,877 images from 5,863 hashed images. Its output includes a source-imbalance warning: one source contributes approximately 72% of the training images. This preparation result is not a trained model, and it is not the model used in the baseline application tests above.')
small_note('Interpretation: the AI test PASS statuses mean that the software workflow processed the fixtures and returned the expected output structures. They do not certify real-world detector performance or clinical validity.')
doc.add_page_break()

# ---------- Page 8: analysis result ----------
page_title('Appendix B','AI Baseline Analysis Evidence','Actual result page from the application for the 20-second stressed_one.mp4 test fixture.')
picture(E/'ai-result-summary.png',6.7)
caption('Figure B1. AI Meets Aqua result page: baseline mode, three tracked fish, indicative tank score 45 (Moderate), one flagged individual, and the not-validated detector notice.')
heading('Recorded run details',2)
table(['Field','Observed value'],[
('Analyzer mode','baseline (classical CV)'),
('Job status','done; progress 100%'),
('Processing time','3.65 seconds for stressed_one.mp4'),
('Video','20.0 seconds; 640x360; 15 fps; side view'),
('Fish tracks','3 tracks; Fish_1 flagged in stressed_one.mp4'),
('Indicative outputs','stressed_one.mp4: 45 / Moderate; calm.mp4: 15 / Normal'),
('Validation flag','not_validated - scores labelled indicative')
],widths=[1.65,5.1],font_size=8)
small_note('The application itself displays the warning: “Detector not validated for this footage type. The score is indicative and should not be treated as a validated measurement.”')
doc.add_page_break()

# ---------- Page 9: fish key frames ----------
page_title('Appendix B','Fish Tracking Key-Frame Evidence','The following images were returned by the baseline analysis job for samples/stressed_one.mp4.')
picture(E/'fish-baseline-keyframes-contact.jpg',6.65)
caption('Figure B2. Six key frames saved by the baseline video-analysis pipeline. These are application output frames, not Kaggle-trained model predictions.')
para('For the recorded clip, the baseline pipeline returned six key moments for Fish_1 and an annotated MP4. The generated result described surface-position occupancy, direction changes and isolation as rule-engine inputs. The values and the project-selected thresholds are indicative. Independent expert-labelled footage is required before treating the outputs as accurate fish-behaviour measurements.')
doc.add_page_break()

# ---------- Page 10: API tests ----------
page_title('Activity 3','REST API Testing - Postman and Newman')
heading('Aim and procedure',2)
para('The objective was to verify the AI Meets Aqua FastAPI contract using a Postman v2.1-compatible collection executed with Newman. The tests use read-only GET requests against the local application, plus one deliberate negative lookup. Assertions check HTTP status, JSON structure, key response fields, the active analyzer mode, the ONNX eligibility gate and the published OpenAPI schema.')
heading('Executed API cases',2)
table(['ID','Method / endpoint','Expected result','Observed result','Status'],[
('API-01','GET /api/v1/health','200; status=ok','200; status=ok','PASS'),
('API-02','GET /api/v1/system/status','200; baseline active; ONNX not eligible','200; baseline; onnx_eligible=false','PASS'),
('API-03','GET /api/v1/config/scoring','200; threshold and rule map present','200; threshold=35; rules object present','PASS'),
('API-04','GET /api/v1/overview','200; JSON object','200; JSON object','PASS'),
('API-05','GET /api/openapi.json','200; OpenAPI 3.1; video upload route documented','200; OpenAPI 3.1; /api/v1/videos present','PASS'),
('API-06','GET /api/v1/jobs/{unknown-id}','404 structured error','404 with error envelope','PASS')
],widths=[.58,2.15,1.8,1.9,.55],font_size=7.1)
heading('Run summary',2)
table(['Metric','Result'],[
('Requests executed','6'),
('Assertions executed','15'),
('Failed requests / assertions','0 / 0'),
('Average response time','5 ms (min 2 ms; max 13 ms)'),
('Expected negative case','API-06 returned HTTP 404 and passed its assertion')
],widths=[2.3,4.55],font_size=8)
para('The collection was executed on the InstaBox workstation against the locally running FastAPI service. No production API, customer account or production record was accessed or modified.')
doc.add_page_break()

# ---------- Page 11: API evidence ----------
page_title('Appendix C','Newman API Execution Evidence','Postman-compatible collection run against the local AI Meets Aqua REST API.')
picture(E/'api-newman-summary.png',6.6)
caption('Figure C1. Newman execution summary showing six requests, fifteen assertions and zero failures.')
para('The collection and raw JSON result are retained with the report evidence package. The missing-job request is intentionally expected to return 404; it is a passing negative test, not an unexpected failure.')
doc.add_page_break()

# ---------- Page 12: SQA architecture ----------
page_title('Activity 4','Module 4 Seminar - SQA Architecture for AI Meets Aqua')
para('Software quality assurance is planned across the full application rather than added only after implementation. AI Meets Aqua separates browser interaction, REST/API handling, video-job orchestration, computer-vision analysis, scoring and output generation. This separation allows each layer to be tested against explicit contracts and allows a detector to be changed without silently changing the scoring and reporting interfaces.')
picture(arch,6.8)
caption('Figure 1. Student-authored architecture diagram based on the current repository modules and runtime configuration.')
heading('SQA controls by component',2)
table(['Component','Quality concern','Verification / control'],[
('Next.js web client','Responsive layout, clear status, upload feedback, result interpretation','TypeScript, ESLint, production build, browser route checks and Playwright workflows.'),
('FastAPI REST layer','Stable schemas, status codes, error envelopes and API compatibility','OpenAPI schema, Newman assertions, backend API tests and input-validation tests.'),
('Upload and job queue','File integrity, resource limits, job state and error recovery','Format/size/duration tests, job lifecycle tests and upload-to-result smoke tests.'),
('Classical CV pipeline','Track continuity, plausible kinematics and video-quality sensitivity','Synthetic sample fixtures, algorithm regression tests, plausibility checks and visible reliability warnings.'),
('Rules and recommendations','Traceable thresholds and safe interpretation','Version-controlled YAML configuration, unit tests and explicit non-diagnostic disclaimer.'),
('Persistence and reports','Owner separation, retention and output integrity','SQLite tests, storage tests, PDF-generation checks and retention/deletion tests.')
],widths=[1.35,2.3,3.15],font_size=7.2)
doc.add_page_break()

# ---------- Page 13: SQA life cycle ----------
page_title('Module 4','SQA Life Cycle, Standards and Release Readiness')
picture(life,6.8)
caption('Figure 2. Iterative quality life cycle and continuous control points.')
heading('Quality attributes and reference frameworks',2)
table(['Quality dimension','Project application'],[
('Functional suitability','The user can register a tank, upload supported video, monitor analysis and review returned indicators and reports.'),
('Reliability','Job status, failure handling, queue behaviour, retention and repeatable video fixtures are covered by automated tests.'),
('Performance efficiency','The run records processing time, upload limits, duration limits, queue size and resource usage.'),
('Usability and accessibility','Responsive pages, clear upload/result states, readable warnings and reduced-motion support are included in the web UI.'),
('Security and privacy','Owner-scoped records, local storage, upload validation and safe error handling are tested; production deployment settings require separate review.'),
('Maintainability','Layered API/analysis modules, YAML-configured scoring, a detector adapter boundary and versioned test evidence support change control.')
],widths=[1.55,5.2],font_size=7.5)
heading('Standards and responsibilities',2)
para('ISO/IEC 25010 is used as a product-quality reference, ISO/IEC/IEEE 29119 as a software-testing reference, and ISO/IEC/IEEE 12207 as a software life-cycle reference. These are alignment references for the discussion; no formal certification or compliance audit is claimed.')
bullets([
'Project owner / student: maintain requirements, test evidence, risk register and release decision.',
'Frontend and backend contributors: preserve API contracts, validation behaviour, accessibility and regression checks.',
'AI/CV contributor: maintain dataset provenance, clip-level separation, detector measurements and documented eligibility gates.',
'Reviewer / caretaker: assess whether displayed indicators are understandable and seek expert review before using them for animal-care decisions.'
])
heading('Proposed release gates',2)
bullets([
'No unresolved critical defects in upload, analysis, data ownership, report download or deletion.',
'Regression, API contract and browser tests pass in the release candidate environment.',
'Any learned detector remains disabled until it meets the independently labelled hold-out thresholds documented in the repository.',
'Release notes, test outputs, model/data provenance and rollback instructions are recorded.'
])
doc.add_page_break()

# ---------- Page 14: conclusion ----------
page_title('Summary','Conclusion and References')
heading('Conclusion',2)
para('The four activities connect software-testing techniques to a practical fish-video analysis application. The OrangeHRM exercise completed six browser-based functional cases. The AI Meets Aqua baseline processed both calm and stressed synthetic video fixtures, generated track-level indicators, an annotated video and key frames, and exposed its validation limitations. The application API collection completed six requests and fifteen assertions without failures. The backend regression suite passed 152 tests, skipped one and failed none, with 89.02% line coverage. Frontend TypeScript, lint and production build checks completed successfully; lint reported three existing image-optimisation warnings.')
para('The evidence supports the tested software workflows and the repeatability of the current baseline pipeline. It does not establish field accuracy, veterinary validity or a trained detector result. The learned ONNX path remains ineligible until model weights, reviewed labels and independent clip-level hold-out evidence satisfy the project gate.')
heading('Key limitations and next work',2)
bullets([
'The two video outputs in this report use repository test fixtures. They are not independent owner-recorded aquarium videos.',
'Kaggle Notebook 1 prepared a dataset successfully, but model training and export are not reported as completed here. The source mix also has a 71.9% training-source concentration warning.',
'Collect representative owner footage and expert labels; split by source clip; review pseudo-label quality; then report precision, recall, mAP and hold-out frame hit rate.',
'Validate the score thresholds and recommendations with an aquatic animal-care expert before making operational or welfare claims.'
])
heading('References',2)
refs=[
'1. Atria Institute of Technology, BSTQB515 - Software Testing and Quality Assurance course materials and Module 4 learning outcomes.',
'2. D. Galin, Software Quality Assurance: From Theory to Implementation, Pearson Education.',
'3. OrangeHRM Open Source demo: https://opensource-demo.orangehrmlive.com/web/index.php/auth/login (accessed 16 December 2026).',
'4. Postman Echo / Newman documentation: https://postman-echo.com/ and https://www.postman.com/ (test collection executed 16 December 2026).',
'5. AI Meets Aqua project repository, branch fix/stream-large-video-uploads, commit e5fc8bb233aba5f099b1ee28edc74cac8beaeee3; docs/ARCHITECTURE.md, docs/API.md, docs/TEST_REPORT.md, docs/MODEL_EVAL.md, docs/TRAINING_RECIPE.md and docs/KNOWN_LIMITATIONS.md.',
'6. Kaggle Notebook 1, Sundu dataset, successful preparation version 383133997 (dataset preparation output; not model training evidence).',
'7. ISO/IEC 25010 - Systems and software engineering: product quality model; ISO/IEC/IEEE 29119 - Software testing; ISO/IEC/IEEE 12207 - Systems and software engineering life cycle processes.'
]
for x in refs:
    p=doc.add_paragraph(); p.paragraph_format.left_indent=Inches(.15); p.paragraph_format.first_line_indent=Inches(-.15); p.paragraph_format.space_after=Pt(4); p.add_run(x)
doc.add_page_break()

# ---------- Page 15: project UI evidence ----------
page_title('Appendix D','AI Meets Aqua Application Interface Evidence','Original screenshots captured from the InstaBox Chromium session on 16 December 2026.')
picture(E/'project-ui-contact.jpg',6.7)
caption('Figure D1. Landing page, architecture/workflow explanation, behavioural-science page, validation page, video-analysis input, and application views.')
small_note('The page checks returned HTTP 200 for the landing, how-it-works, science, validation, analyse, history and insights routes. The Playwright browser capture recorded no page-level JavaScript errors.')

# ---------- Page 16: faculty interaction photo ----------
doc.add_page_break()
page_title('Appendix E','Faculty Interaction','Photograph recorded during the project discussion at Atria Institute of Technology.')
picture(E/'faculty-presentation.jpg',6.6)
caption('Figure E1. Faculty interaction during the AI Meets Aqua project review.')

# Set document properties
doc.core_properties.title='AI Meets Aqua - STQA Activity Report'
doc.core_properties.subject='Software Testing and Quality Assurance (BSTQB515)'
doc.core_properties.author='C Yogeetha'
doc.core_properties.keywords='AI Meets Aqua, fish behaviour tracking, STQA, Atria Institute of Technology'
doc.save(DOCX)
print('DOCX_CREATED',DOCX,DOCX.stat().st_size)
print('PAGES_WITH_MANUAL_BREAKS',15)
