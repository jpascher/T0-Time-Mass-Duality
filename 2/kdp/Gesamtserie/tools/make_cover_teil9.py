# Kindle-Cover Teil 9 (De/En, 1600 x 2560); Motiv: Torus-Drahtgitter mit einer goldenen Linie, die sich nach einem Umlauf nicht schliesst
import cairocffi as c, math, os, sys, base64, asyncio
def motiv(ziel, N=1380):
    s=c.ImageSurface(c.FORMAT_RGB24,N,N); x=c.Context(s); x.set_source_rgb(8/255,16/255,35/255); x.paint(); x.set_line_cap(c.LINE_CAP_ROUND)
    R,r=.62,.26; el=math.radians(52); sc=N*.44
    def P(u,v):
        X=(R+r*math.cos(v))*math.cos(u);Y=(R+r*math.cos(v))*math.sin(u);Z=r*math.sin(v)
        return N/2+sc*X, N/2-sc*(Y*math.sin(el)*1+Z*math.cos(el)), Y*-math.cos(el)+Z*math.sin(el)
    def nz(u,v):
        nx,ny,nn=math.cos(v)*math.cos(u),math.cos(v)*math.sin(u),math.sin(v); return -ny*math.cos(el)+nn*math.sin(el)
    seg=[]
    for i in range(36):
        u=2*math.pi*i/36
        for k in range(72): v=2*math.pi*k/72; seg.append((u,v,u,v+2*math.pi/72,0))
    for i in range(14):
        v=2*math.pi*i/14
        for k in range(180): u=2*math.pi*k/180; seg.append((u,v,u+2*math.pi/180,v,0))
    M=2400; T=7.35; d=.0
    for k in range(M):
        a=2*math.pi*k/M*.97+1.75; b=2*math.pi*(k+1)/M*.97+1.75
        seg.append((a,(a-1.75)*T,b,(b-1.75)*T,1))
    seg.sort(key=lambda q:(nz(q[0],q[1])>0, q[4], P(q[0],q[1])[2]))
    for u,v,w,z,g in seg:
        f=nz(u,v)>0; A=P(u,v);B=P(w,z)
        if g: x.set_source_rgba(.95,.73,.24,1 if f else .28); x.set_line_width(N*(.0062 if f else .004))
        else: x.set_source_rgba(.35,.55,.75,.38 if f else .10); x.set_line_width(N*.0016)
        x.move_to(*A[:2]);x.line_to(*B[:2]);x.stroke()
    for u,v in((1.75,0),(1.75+2*math.pi*.97,2*math.pi*.97*T)):
        X,Y,_=P(u,v); x.arc(X,Y,N*.013,0,7); x.set_source_rgb(1,.85,.38); x.fill()
    s.write_to_png(ziel)
T={'De':('Fundamentale Fraktal-Geometrische<br>Feldtheorie (FFGFT)','oder T0-Theorie: Zeit-Masse-Dualität','Teil 9','Quantengravitation, Zeitzyklus<br>und Dunkle Materie'),
   'En':('Fundamental Fractal-Geometric<br>Field Theory (FFGFT)','or T0 Theory – Time-Mass Duality','Part 9','Quantum Gravity, the Time Cycle<br>and Dark Matter')}
async def main():
    from playwright.async_api import async_playwright
    H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','cover'); p=os.path.join(H,'_motiv.png'); motiv(p); b=base64.b64encode(open(p,'rb').read()).decode(); os.remove(p)
    async with async_playwright() as pw:
        br=await pw.chromium.launch(); pg=await br.new_page(viewport={'width':1600,'height':2560})
        for l,(a,z,n,s) in T.items():
            await pg.set_content(f'''<style>body{{margin:0;width:1600px;height:2560px;position:relative;background:#081023;font-family:"Liberation Sans",Arial,sans-serif;text-align:center}}
div{{position:absolute;left:0;right:0}} .g{{height:3px;background:#d4a537;left:60px;right:60px}} .r{{height:2px;background:#4a4f5c;left:200px;right:200px}}</style>
<div class=g style="top:60px"></div><div style="top:91px;font-size:38px;line-height:38px;color:#d4a537">{a}</div><div style="top:172px;font-size:38px;color:#d4a537">{z}</div>
<div style="top:230px;font-size:44px;font-weight:700;color:#ffd45c">{n}</div><div class=r style="top:290px"></div>
<div style="top:316px"><img src="data:image/png;base64,{b}" style="width:968px;height:968px"></div><div class=r style="top:1312px"></div>
<div style="top:1340px;font-size:54px;line-height:64px;font-weight:700;color:#fff">{s}</div>
<div class=g style="top:2360px;height:2px;left:100px;right:100px"></div><div style="top:2380px;font-size:40px;font-weight:700;color:#ffd45c">Johann Pascher</div>
<div style="top:2436px;font-size:27px;color:#c0c6d2">ORCID 0009-0000-6518-4064</div><div class=g style="top:2497px"></div>''')
            await pg.screenshot(path=os.path.join(H,f'Teil9_Cover_{l}.jpg'),type='jpeg',quality=93)
        await br.close()
if __name__=='__main__': asyncio.run(main())
