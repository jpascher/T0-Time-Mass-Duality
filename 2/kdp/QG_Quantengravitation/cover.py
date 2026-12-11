from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from pathlib import Path
from math import *
import fitz, tempfile
dest=Path("2/kdp/QG_Quantengravitation/cover")
dest.mkdir(exist_ok=True,parents=True)
for font in ('Bold','Regular'):fm.registerFont(TTFont(font,'fonts/Inter-'+font+'.ttf'))
for lang in ('De','En'):
 de=lang=='De'
 name='QG_Cover_'+lang
 c=Canvas(str(dest/(name+'.pdf')),pagesize=(800,1280))
 c.setAuthor('Johann Pascher')
 c.setTitle('Quantengravitation in der FFGFT' if de else 'Quantum Gravity in FFGFT')
 c.setFillColor(HexColor('#061729'));c.rect(0,0,800,1280,fill=1,stroke=0)
 c.radialGradient(420,535,540,[HexColor('#124967'),HexColor('#061729')],extend=True)
 def line(s,y,size,b='Bold',col='#FCF8ED'):
  size=min(size,692/fm.stringWidth(s,b,1))
  c.setFillColor(HexColor(col));c.setFont(b,size);c.drawString(54,y,s)
 line('JOHANN PASCHER',1196,29,'Bold','#7FE6E1')
 c.setStrokeColor(HexColor('#568293'));c.line(54,1164,746,1164)
 line('Quantengravitation' if de else 'Quantum Gravity',1050,85)
 line('in der FFGFT' if de else 'in FFGFT',954,78,'Regular','#FFBD76')
 def xyz(u,v):
  a=278+119*cos(v);x=a*cos(u);y=a*sin(u);z=119*sin(v)
  h=.48*y+.877*z
  return 400+.906*x-.423*h,563+.423*x+.906*h,.877*y-.48*z
 polys=[]
 n,m=112,44
 for i in range(n):
  for j in range(m):
   pts=[xyz(2*pi*(i+a)/n,2*pi*(j+b)/m) for a,b in [(0,0),(1,0),(1,1),(0,1)]]
   polys.append((sum(t[2] for t in pts)/4,i,j,pts))
 for d,i,j,pts in sorted(polys):
  f=(d+400)/800
  p=c.beginPath();p.moveTo(*pts[0][:2])
  for t in pts[1:]:p.lineTo(*t[:2])
  p.close()
  c.setFillColorRGB(.012+.04*f,.08+.14*f,.14+.17*f)
  c.setStrokeColorRGB(.09+.37*f,.38+.58*f,.52+.45*f)
  c.setLineWidth(.48+.48*f);c.drawPath(p,fill=1)
  if (j-i//4)%11==0:
   c.setStrokeColor(HexColor('#FFC07A'));c.setLineWidth(2.2);c.line(*pts[0][:2],*pts[1][:2])
 c.setStrokeColor(HexColor('#568293'));c.line(54,209,746,209)
 for i,s in enumerate(['Gemeinsamer geometrischer Träger,','effektive Dynamik und','mathematische Konsistenz'] if de else ['Common Geometric Carrier,','Effective Dynamics and','Mathematical Consistency']):
  line(s,153-i*47,36,'Regular')
 c.save()
 with fitz.open(dest/(name+'.pdf')) as doc:
  doc[0].get_pixmap(matrix=fitz.Matrix(2,2)).save(dest/(name+'.jpg'),jpg_quality=96)
  doc[0].get_pixmap(matrix=fitz.Matrix(.4,.4)).save(Path(tempfile.gettempdir())/(name+'.png'))
print(tempfile.gettempdir())
