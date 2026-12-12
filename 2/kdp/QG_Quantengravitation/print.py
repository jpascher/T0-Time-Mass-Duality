from pathlib import Path
import fitz,sys,re,io
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
base=Path(__file__).resolve().parent
src=Path(sys.argv[1])
for font in ['Regular','Bold']:
 fm.registerFont(TTFont(font,str(base.parents[2]/'fonts'/('Inter-'+font+'.ttf'))))
for lang in ['De','En']:
 de=lang=='De'
 name='Quantengravitation_'+lang
 doc=fitz.open(src/(name+'.pdf'))
 n=len(doc)
 assert all(p.rect==fitz.Rect(0,0,432,648) for p in doc)
 toc=(src/(name+'.toc')).read_text(encoding='utf8')
 entries=re.findall(r'\\contentsline \{subsection\}\{([^{}]+)\}\{(\d+)\}',toc)[-25:-4]
 # Reserved blank page for the index of worked examples: first nearly empty page after the TOC
 blank=next(i for i in range(3,20) if len(doc[i].get_text())<30)
 assert len(entries)==21
 buf=io.BytesIO()
 c=Canvas(buf,initialFontName="Regular",pagesize=(432,648))
 c.setFont('Bold',17)
 c.drawString(59,568,'Die 21 Rechenbeispiele' if de else 'The 21 worked examples')
 for i,(label,num) in enumerate(entries):
  y=530-21*i
  c.setFont('Regular',min(10.4,290/fm.stringWidth(label,'Regular',1)))
  c.drawString(59,y,label)
  c.setFont('Bold',10);c.drawRightString(385,y,num)
 c.setFont('Regular',11);c.drawCentredString(216,35,str(blank+1));c.save()

 page=doc[blank]
 for ref in page.get_contents():doc.update_stream(ref,b'')
 page.show_pdf_page(page.rect,fitz.open('pdf',buf.getvalue()),0)
 for p in doc:
  for link in p.get_links():p.delete_link(link)
 doc.set_toc([])
 front=fitz.open(base/'cover'/('QG_Cover_'+lang+'.pdf'))
 # ReportLab initializes an unused Helvetica resource before the first Inter line.
 fonts=front[0].get_fonts()
 assert all('Inter' in span['font'] for block in front[0].get_text('dict')['blocks'] for line in block.get('lines',[]) for span in line['spans'])
 regular=next(x[0] for x in fonts if 'Inter-Regular' in x[3])
 for font in fonts:
  if font[3]=='Helvetica':front.xref_copy(regular,font[0])
 for hard in [False,True]:
  kind='Hardcover' if hard else 'Paperback'
  out=base/kind/lang
  out.mkdir(exist_ok=True,parents=True)
  doc.save(out/'Interior.pdf',garbage=4,deflate=True)
  spine=n*.002252+(4.8/25.4 if hard else 0)
  side=6+(20/25.4 if hard else .125)
  W,H=(2*side+spine)*72,(9+(36/25.4 if hard else .25))*72
  c=Canvas(str(out/'Cover.pdf'),initialFontName='Regular',pagesize=(W,H))
  c.setAuthor('Johann Pascher');c.setTitle(name+' '+kind)
  c.setFillColor(HexColor('#061729'));c.rect(0,0,W,H,fill=1,stroke=0)
  x=side*72-395
  def paragraph(s,y,size,bold=False,color='#F6F4EA'):
   f='Bold' if bold else 'Regular'
   c.setFont(f,size);c.setFillColor(HexColor(color))
   for row in simpleSplit(s,f,size,322):
    c.drawString(x,y,row);y-=size*1.39
   return y-15
  y=paragraph('FFGFT     /     PHYSIK' if de else 'FFGFT     /     PHYSICS',H/2+254,11,True,'#7FE6E1')
  y=paragraph('Was verbindet eine Atomuhr mit einer Materiewelle?' if de else 'What connects an atomic clock and a matter wave?',y-14,22,True)
  for s in (['Im Gravitationsfeld ändert sich der Gang einer Uhr. Eine Materiewelle sammelt entlang ihres Weges eine Phase an. Können beide Effekte aus derselben Geometrie folgen?', 'Johann Pascher beantwortet diese Frage auf einem kompakten Torus. Er zeigt, wie die FFGFT Quantenmechanik und Gravitation aus derselben Zeit-Masse-Dualität gewinnt, ohne die Gravitation zu quantisieren, und welche prüfbaren Vorhersagen daraus folgen.', '21 Rechenbeispiele mit Diagrammen sowie Prüfungen in Python und Lean 4 machen die Argumente nachvollziehbar.'] if de else ['Gravity changes the rate of a clock. A matter wave accumulates phase along its path. Could both effects arise from the same geometry?', 'Johann Pascher answers this question on a compact torus. He shows how FFGFT obtains quantum mechanics and gravity from the same time–mass duality without quantizing gravity, and which testable predictions follow.', 'Twenty-one worked examples with graphs, Python calculations and Lean 4 proofs let readers follow the argument step by step.']):
   y=paragraph(s,y,12)
  assert y>H/2-210,y
  c.saveState();c.translate(W/2,H/2);c.rotate(-90)
  c.setFillColor(HexColor('#FFBD76'));c.setFont('Bold',9 if hard else 7.6)
  c.drawCentredString(0,-2.6,'JOHANN PASCHER      /      '+('QUANTENGRAVITATION IN DER FFGFT' if de else 'QUANTUM GRAVITY IN FFGFT'))
  c.restoreState();c.save()
  with fitz.open(out/'Cover.pdf') as wrap:
   mid=W-side*72+216+(9 if hard else 0)
   wrap[0].show_pdf_page(fitz.Rect(mid-200,H/2-320,mid+200,H/2+320),front,0)
   wrap.saveIncr()
  with fitz.open(out/'Cover.pdf') as wrap:
   wrap[0].get_pixmap(matrix=fitz.Matrix(.65,.65)).save(str(src/(kind+lang+'.png')))
  print(kind,lang,n,W/72,H/72,spine)
 doc=fitz.open(out/"Interior.pdf")
 doc[6].get_pixmap(matrix=fitz.Matrix(.8,.8)).save(str(src/(lang+'index.png')))
