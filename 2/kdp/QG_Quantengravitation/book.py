from pathlib import Path
from charts import plot
import re,sys,shutil,textwrap
root=Path(__file__).resolve().parents[3]
chdir=root/'2/Sources/ch'
wrdir=root/'2/Sources/wr_standalone_A4'
scripts=root/'2/python/Dok403_Skripte'
leanfile=root/'2/lean/Dok339_Pilot/FfgftPilot/Quantengravitation.lean'
base=Path(__file__).parent
tmp=Path(sys.argv[1]).resolve()
tmp.mkdir(exist_ok=True,parents=True)
for lang in ['De','En']:
 de=lang=='De'
 def tr(a,b):return a if de else b
 def source(n):
  p=wrdir/('403_'+n+'.tex') if n=='Quantengravitation_'+lang else chdir/(('403_' if n.startswith('Quantengravitation') else '403_Quantengravitation_')+n+'.tex')
  return p.read_text(encoding='utf-8-sig')
 for n in ('T0_preamble_'+lang,'T0_preamble_patches','T0_preamble_book_appendixfix'):
  shutil.copy(root/'2/Sources/pri-end'/(n+'.tex'),tmp)
 leg='000_Statusmarker_Legende_'+lang+'_ch'
 shutil.copy(root/'2/Sources/ch'/(leg+'.tex'),tmp)
 main='Quantengravitation_'+lang
 title=source(main).split(r'\title{')[1].split(r'\author')[0].strip()[:-1].split(r'\\[3pt]')
 book=r'''\documentclass[12pt,openany,twoside]{book}
\usepackage[paperwidth=6in,paperheight=9in,inner=.82in,outer=.65in,top=.88in,bottom=.88in,headheight=17pt,headsep=13pt,footskip=28pt]{geometry}
\input{T0_preamble_XX}
\input{T0_preamble_patches}
\input{T0_preamble_book_appendixfix}
\usepackage{adjustbox}
\usepackage{fancyvrb}
'''.replace('XX',lang)+source('Quantengravitation_Makros')+r'''
\hypersetup{hidelinks,pdfauthor={Johann Pascher},pdftitle={'''+title[0]+r'''}}
\begin{document}
\pagestyle{fancy}\fancyhf{}\fancyhead[LE,RO]{\small FFGFT}
\fancyhead[LO,RE]{\small Johann Pascher}\fancyfoot[C]{\thepage}
\renewcommand{\thesection}{\arabic{section}}
\renewcommand{\thesubsection}{\thesection.\arabic{subsection}}
\renewcommand{\theequation}{\arabic{equation}}
\setcounter{tocdepth}{1}
\setlength{\emergencystretch}{3em}
\raggedbottom\raggedright
\setlength{\parskip}{5pt}
\linespread{1.13}\selectfont
\thispagestyle{empty}
{\Large Johann Pascher}\par\vspace{22mm}
{\huge\bfseries '''+title[0]+r'''\par}\bigskip
{'''+title[1]+r'''\par}
\vfill\hrule\bigskip
FFGFT \quad / \quad 2026
\clearpage\thispagestyle{empty}
'''+tr('Erste Buchausgabe · Dezember 2026','First book edition · December 2026')+r'''\par
Johann Pascher\par
'''+tr('Grundlage ist der Forschungsbeitrag Dok. 403 aus dem FFGFT-Korpus. Die Buchfassung ergänzt Rechenbeispiele, Diagramme und einen kommentierten Prüfanhang.','Based on the research contribution Doc. 403 to the FFGFT corpus. This edition adds worked examples, diagrams and a guide to the verification code.')+r'''\par
\bigskip
'''+tr('Quellenstand','Source snapshot')+r''' \texttt{2e4ea4ba} \par
'''+tr('Begleitdateien','Companion files')+r''' \texttt{bd5a7ff0}\par
\url{https://github.com/jpascher/T0-Time-Mass-Duality}\par
\vfill
'''+tr('Text, Übersetzung und Satz sind mit Unterstützung von KI-Werkzeugen entstanden. Die Modellrechnungen sind von experimentellen Befunden zu unterscheiden.','Text, translation and typesetting were produced with the assistance of AI tools. Model calculations are distinct from experimental findings.')+r'''
\clearpage
{\small\tableofcontents}
\clearpage
'''
 body=source(main+'_ch')
 for n in ('Komplettierung_'+lang+'_ch','Gemeinsame_Wirkung_'+lang+'_ch','Realisierung_'+lang+'_ch','Quantengravitation_Literatur_En'):
  k='403_'+n if n.startswith('Quantengravitation') else '403_Quantengravitation_'+n
  if '\\input{../ch/'+k+'}' in body:body=body.replace('\\input{../ch/'+k+'}',source(n))
 body=body.replace('../ch/','').replace(r'\begin{abstract}',r'\section*{'+tr('Zusammenfassung','Abstract')+'}').replace(r'\end{abstract}','')
 body=body.replace(r'\section',r'\clearpage\section')
 body=body.replace(r'\begin{align}',r'\[\begin{aligned}').replace(r'\end{align}',r'\end{aligned}\]')
 body=re.sub(r'\\\[(.*?)\\\]',lambda m:r'\par\smallskip\noindent\makebox[\linewidth]{\adjustbox{max width=\linewidth}{$\displaystyle '+m[1].strip()+r'$}}\par\smallskip',body,flags=re.S)
 book+=body+r'\renewcommand{\thesection}{\arabic{section}}\renewcommand{\thesubsection}{\thesection.\arabic{subsection}}'
 if (base/'cases.txt').exists():
  book+='\n'+r'\clearpage\section{'+tr('Rechenwerkstatt','Worked examples')+'}\n'
  for block in (base/'cases.txt').read_text(encoding='utf-8-sig').strip().split('\n\n'):
   for line in block.splitlines():
    if '|' in line:line=line.split('|')[0 if de else 1]
    if line.startswith('@'):line=plot(line,de,heading)
    if line.startswith('#'):heading=line[1:];line=r'\clearpage\subsection{'+line[1:]+'}'
    book+=line+'\n\n'
 book+=r'\clearpage\section{'+tr('Prüfprotokolle','Verification notebooks')+'}\n'+tr('Die Listings zeigen den Quellstand des Beitrags. Lange Zeilen sind für den Druck umbrochen. Zum Ausführen die Originaldateien aus dem angegebenen Commit verwenden.','These listings reproduce the companion code. Long lines wrap in print. Run the original files from the indicated commit. Comments in the source retain their original language.')
 for n,caption in zip(('pruefung.py','pruefung_symbolisch.py','pruefung_komplettierung.py','Quantengravitation.lean'),tr(['Inventar und Zahlenwerte','Symbolische Identitäten','Numerische Modelle','Formale Algebra'],['Inventory and numerical checks','Symbolic identities','Numerical models','Formal algebra'])):
  book+=r'\clearpage\subsection{'+caption+r'}\texttt{'+n.replace('_',r'\_')+'}\n'
  if (base/(n+'.txt')).exists():book+=(base/(n+'.txt')).read_text(encoding='utf-8-sig').split('|')[0 if de else 1]+'\n'
  book+=r'\begin{Verbatim}[fontsize=\small,baselinestretch=1.08]'+'\n'
  for l in (leanfile if n.endswith('.lean') else scripts/n).read_text(encoding='utf-8-sig').splitlines():
   book+='\n'.join(textwrap.wrap(l,46,subsequent_indent='   ',replace_whitespace=False,break_on_hyphens=False) or [''])+'\n'
  book+='\\end{Verbatim}\n'
 (tmp/(main+'.tex')).write_text(book+'\n\\end{document}\n',encoding='utf8')
