import fitz, shutil, sys
from pathlib import Path
base=Path(__file__).resolve().parent
for lang in ('De','En'):
 out=base/'Kindle'/lang
 out.mkdir(parents=True,exist_ok=True)
 src=fitz.open(Path(sys.argv[1])/f'Quantengravitation_{lang}.pdf')
 doc=fitz.open(base/'Paperback'/lang/'Interior.pdf')
 assert len(doc)==len(src)
 for page in doc:doc.xref_set_key(page.xref,'Annots','[]')
 def jump(page,box,target):
  assert 0<=target<len(doc)
  page.insert_link(dict(kind=fitz.LINK_GOTO,page=target,to=fitz.Point(0,0)) | {'from':box})
 blank=next(i for i in range(3,20) if len(src[i].get_text())<30)
 for p in src:
  if p.number==blank:continue
  page=doc[p.number]
  assert page.get_text()==p.get_text()
  for link in p.get_links():
   if 'uri' in link:page.insert_link({'kind':fitz.LINK_URI,'from':link['from'],'uri':link['uri']})
   elif 'page' in link:
    b=link['from']
    if p.number==2:b=fitz.Rect(58,b.y0-2,386,b.y1+2)
    jump(page,b,link['page'])
 idx=doc[blank]
 lines=idx.get_text().splitlines()
 toc=[[1,'Inhaltsverzeichnis' if lang=='De' else 'Contents',3],[1,lines[0],blank+1]]+src.get_toc()
 assert len(lines)==44
 for i in range(21):
  label,num=lines[1+2*i:3+2*i]
  y=118+21*i
  jump(idx,fitz.Rect(55,y-13,389,y+5),int(num)-1)
  toc.insert(len(toc)-1,[2,label,int(num)])
 doc.set_toc(toc)
 pdf=out/f'QG_Kindle_{lang}.pdf'
 doc.save(pdf,garbage=4,deflate=True)
 shutil.copyfile(base/'cover'/f'QG_Cover_{lang}.jpg',out/f'QG_Kindle_Cover_{lang}.jpg')
 with fitz.open(pdf) as check:
  links=[l for p in check for l in p.get_links()]
  print(lang,len(check),len(check.get_toc()),len(check[2].get_links()),len(check[blank].get_links()),sum('uri' in l for l in links))
  assert len(check[2].get_links())==13 and len(check[blank].get_links())==21
  assert all(0<=l['page']<len(check) for l in links if 'page' in l)

