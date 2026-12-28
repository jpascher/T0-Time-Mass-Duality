# Umschlag "Das Kosmische Gehirn" / "The Cosmic Brain" aus dem bisherigen Gehirnbild (hochgerechnet)
# Aufruf: python3 umschlag.py <de|en> <pb|hc|kindle> <seiten> <zoll-je-seite> <ausgabe ohne endung>
import sys,asyncio,base64,cv2,numpy as np,pypdf
from playwright.async_api import async_playwright
T={'de':dict(l='de',t=['Das','Kosmische','Gehirn'],st='Das Kosmische Gehirn',s='Von der Quantengravitation zum Bewusstsein',f='Fundamentale Fraktalgeometrische Feldtheorie (FFGFT)',
 h='Ein fraktales Universum aus einem Parameter',
 p=['Das gesamte Universum – von Planck-Skala bis Kosmos, von Gravitation bis Bewusstsein – beschrieben durch eine einzige Zahl: <b><x>ξ</x> = 4/30000</b>.',
 'Johann Pascher präsentiert die FFGFT – eine Vereinheitlichung der Physik ohne zusätzliche Dimensionen, exotische Teilchen oder Feinabstimmung.',
 'Einzigartig: Dunkle Materie und Dunkle Energie als zwei Seiten des Zeitzyklus, keine Singularitäten, keine Inflation. Alle Konstanten, Massenhierarchien und Quantenphänomene emergieren aus <x>ξ</x>. Bewusstsein als globale Vakuum-Phasenkohärenz.',
 'In 42 Kapiteln entfaltet sich das Universum als vertiefendes kosmisches Gehirn.'],
 q='„Das Universum expandiert nicht – es vertieft sich fraktal.“',a='Permanente Archivierung:<br>zenodo.org/records/18135037'),
'en':dict(l='en',t=['The','Cosmic','Brain'],st='The Cosmic Brain',s='From Quantum Gravity to Consciousness',f='Fundamental Fractal-Geometric Field Theory (FFGFT)',
 h='A Fractal Universe from One Parameter',
 p=['The entire universe – from Planck scale to cosmos, gravity to consciousness – described by a single number: <b><x>ξ</x> = 4/30000</b>.',
 'Johann Pascher presents the FFGFT – a unification of physics without extra dimensions, exotic particles, or fine-tuning.',
 'Unique: Dark Matter and Dark Energy as two sides of the time cycle, no singularities, no inflation. All constants, mass hierarchies, and quantum phenomena emerge from <x>ξ</x>. Consciousness as global vacuum phase coherence.',
 'In 42 chapters, the universe unfolds as a deepening cosmic brain.'],
 q='“The universe is not expanding – it is deepening fractally.”',a='Permanent archive:<br>zenodo.org/records/18135037')}
S=cv2.imread('gross.png'); D=300
u=lambda im,q=95:'data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,q])[1]).decode()
fnt=''.join(f"@font-face{{font-family:Raleway;font-weight:{w};src:url(data:font/ttf;base64,{base64.b64encode(open(f'Raleway{w}.ttf','rb').read()).decode()})}}" for w in(400,500,600))
def front(w,h,mitte,oben,ppi):   # Ausschnitt; Gehirnmitte bei x = mitte Zoll, Beschnittkante oben bei y = oben Zoll, ppi = Bildpunkte je Zoll
    p=260; X=cv2.copyMakeBorder(S,p,p,p,p,cv2.BORDER_REFLECT_101); x=round(p+.501*S.shape[1]-mitte*ppi); y=round(p+162-oben*ppi)
    X=X[y:y+round(h*ppi),x:x+round(w*ppi)]; assert X.shape[:2]==(round(h*ppi),round(w*ppi))
    return cv2.resize(X,(round(w*D),round(h*D)),interpolation=cv2.INTER_AREA)
async def main(l,kind,pages,fac,out):
    t=T[l]
    if kind=='kindle': W,H,fx,fw,top,s=1600/D,2560/D,0,1600/D,0,0
    elif kind=='pb': s=(pages+pages%2)*fac; W,H,top,bx,sx,fx,fw=12.25+s,9.25,.125,.125,6.125,6.125+s,6.0
    else: s=(pages+pages%2)*.002252+.189; W,H,top,bx,sx,fx,fw=13.576+s,10.418,.709,.709,6.788,6.788+s,6.0
    trim=fx+(0 if kind!='hc' else .197); fr=(W-(0 if kind=='kindle' else .125 if kind=='pb' else .709))
    k=(fr-trim)/5.9; ppi=360 if kind=='kindle' else 315; fi=front(W-fx,H,(trim+fr)/2-fx,top,ppi)
    if kind=='hc':   # aeusserer Einschlag (0,591 in, liegt innen): Sternenhimmel statt Spiegelbild
        x0=round((fr+.05-fx)*D); n=fi.shape[1]-x0; st=cv2.resize(S[3000:3000+round(fi.shape[0]/2),20:20+n//2+1],(n,fi.shape[0])); st=cv2.GaussianBlur(st,(0,0),9)
        w=np.clip(np.arange(n)/45,0,1)[None,:,None]; fi[:,x0:]=(fi[:,x0:]*(1-w)+st*.55*w).astype(np.uint8)
    tl=''.join(f'<div>{x}</div>' for x in t['t'])
    rest=''
    if kind!='kindle':
        b=cv2.flip(fi,1); b=cv2.resize(b,(round((sx+s)*D),round(H*D))); sm=cv2.resize(b,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA); sm=cv2.GaussianBlur(sm,(0,0),7)
        b=cv2.resize(sm,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_CUBIC); b=np.clip(b*.50,0,255); b=np.clip(b+np.random.default_rng(1).normal(0,1.2,b.shape),0,255).astype(np.uint8)
        m=.60; bw=sx-bx-(.197 if kind=='hc' else 0)
        rest=f'''<img class=im style="left:0;width:{sx+s}in" src="{u(b)}"><div class=spb></div>
<div class=b><h1>{t['h']}</h1><div class=w>{''.join(f'<p>{x}</p>' for x in t['p'])}<p class=q>{t['q']}</p></div><div class=n><img src="{u(cv2.imread('foto.png'))}"><div><strong>Johann Pascher</strong><br>{t['a']}</div></div></div>
<div class=sp><b>{t['st']}</b><i>Johann Pascher</i></div>
<style>.spb{{position:absolute;left:{sx}in;top:0;width:{s}in;height:{H}in;background:rgba(5,8,20,.55)}}
.sp{{position:absolute;left:{sx+s/2}in;top:{top+4.5}in;width:7.7in;transform:translate(-50%,-50%) rotate(90deg);display:flex;justify-content:space-between;align-items:center;white-space:nowrap}}
.sp b{{font-weight:500;font-size:20pt;line-height:1}}.sp i{{font-style:normal;font-weight:500;font-size:14pt;line-height:1}}
.b{{position:absolute;left:{bx+m}in;top:{top+.62}in;width:{bw-2*m}in;height:{9-1.24}in}}
h1{{font-weight:600;font-size:18pt;line-height:1.25;margin:0 0 .24in;text-wrap:balance}}
p{{font-weight:500;font-size:11.3pt;line-height:1.5;margin:0 0 .15in}}p b{{font-weight:600;color:#ffcf8f;white-space:nowrap}}x{{font-family:'DejaVu Sans'}}.q{{font-weight:600;font-size:12pt;color:#ffcf8f;margin-top:.24in}}
.n{{position:absolute;left:0;bottom:1.0in;display:flex;gap:.16in;align-items:flex-end;font-size:9pt;line-height:1.45;font-weight:500}}.n img{{width:1.2in;height:1.2in;display:block}}.n strong{{font-weight:600;font-size:10.5pt}}</style>'''
    doc=f'''<html lang={t['l']}><meta charset=utf-8><style>{fnt}@page{{size:{W}in {H}in;margin:0}}*{{box-sizing:border-box}}html,body{{margin:0;background:#050814}}
body{{position:relative;width:{W+.02}in;height:{H+.02}in;overflow:hidden;font-family:Raleway;font-feature-settings:"lnum";color:#fff;-webkit-print-color-adjust:exact}}
.im{{position:absolute;top:0;height:{H+.02}in}}
.gr{{position:absolute;left:{fx}in;top:0;width:{W-fx+.02}in;height:{H+.02}in;background:linear-gradient(180deg,rgba(4,7,18,.72) 0,rgba(4,7,18,.5) 16%,rgba(4,7,18,0) 33%,rgba(4,7,18,0) 68%,rgba(4,7,18,.72) 86%,rgba(4,7,18,.8) 100%)}}
.f{{position:absolute;left:{trim}in;width:{fr-trim}in;top:{top}in;height:{H-2*top}in;text-align:center;text-shadow:0 0 .10in rgba(4,7,18,.9),0 0 .03in rgba(4,7,18,.8)}}
.t{{position:absolute;top:{.50*k}in;left:0;right:0;font-weight:500;font-size:{50*k}pt;line-height:1.06}}
.s{{position:absolute;bottom:{1.13*k}in;left:0;right:0;font-weight:600;font-size:{14*k}pt}}.g{{position:absolute;bottom:{.90*k}in;left:0;right:0;font-weight:500;font-size:{9.4*k}pt}}
.a{{position:absolute;bottom:{.40*k}in;left:0;right:0;font-weight:500;font-size:{20*k}pt}}</style><body>
{rest}<img class=im style="left:{fx}in;width:{W-fx+.02}in" src="{u(fi)}"><div class=gr></div>
<div class=f><div class=t><div>{t['t'][0]} {t['t'][1]}</div><div>{t['t'][2]}</div></div><div class=s>{t['s']}</div><div class=g>{t['f']}</div><div class=a>Johann Pascher</div></div></body></html>'''
    async with async_playwright() as p:
        br=await p.chromium.launch(); g=await br.new_page(viewport=dict(width=1600,height=2560)) if kind!='kindle' else await br.new_page(viewport=dict(width=512,height=820),device_scale_factor=3.125)
        await g.set_content(doc); await g.wait_for_timeout(700)
        if kind=='kindle': await g.screenshot(path=out+'.jpg',type='jpeg',quality=95,clip=dict(x=0,y=0,width=512,height=819.2))
        else: await g.pdf(path=out+'.pdf',width=f'{W}in',height=f'{H}in',print_background=True)
        await br.close()
    if kind=='kindle': cv2.imwrite(out+'.jpg',cv2.resize(cv2.imread(out+'.jpg'),(1600,2560),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,95])
    if kind!='kindle':
        r=pypdf.PdfReader(out+'.pdf'); q=r.pages[0]; y=float(q.mediabox.top); bo=pypdf.generic.RectangleObject([0,y-H*72,W*72,y])
        for n in('/MediaBox','/CropBox','/TrimBox','/BleedBox','/ArtBox'): q[pypdf.generic.NameObject(n)]=bo
        w=pypdf.PdfWriter(); w.add_page(q); w.write(out+'.pdf')
    print(out,f'{W:.4f} x {H:.4f}, Ruecken {s:.4f}, Bild {ppi} dpi')
if __name__=='__main__': a=sys.argv[1:]; asyncio.run(main(a[0],a[1],int(a[2]),float(a[3]),a[4]))
