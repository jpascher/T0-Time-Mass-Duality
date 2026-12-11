import math
from math import cos,sin,pi,log,sqrt
def plot(record,de,title):
 a,b,expr=record[1:].split(';')
 a,b=float(a),float(b)
 def point(i):
  x=a+(b-a)*i/160
  # The expressions are fixed in the bilingual book source.
  return x,eval(expr,{'__builtins__':{},'sin':sin,'cos':cos,'pi':pi,'log':log,'abs':abs,'sqrt':sqrt,'x':x})
 pts=[point(i) for i in range(161)]
 lo=min(y for x,y in pts);hi=max(y for x,y in pts)
 def fmt(z):return '0' if abs(z)<1e-12 else f'{z:.5g}'
 s=r'\clearpage{\large\bfseries '+title+r'}\par\medskip'+'\n'
 s+=r'\begin{tikzpicture}[x=1cm,y=1cm,font=\footnotesize]'+'\n'
 for k in range(5):
  s+=fr'\draw[black!25] (0,{k}) -- (8,{k});\node[left] at (0,{k}) {{{fmt(lo+(hi-lo)*k/4)}}};'+'\n'
  s+=fr'\node[below] at ({2*k},0) {{{fmt(a+(b-a)*k/4)}}};'+'\n'
 s+=r'\draw (0,4.2) node[above] {$y$} -- (0,0) -- (8.3,0) node[right] {$x$};'+'\n'
 s+=r'\draw[line width=1pt] plot coordinates {'+' '.join(f'({i/20:.3f},{4*(y-lo)/(hi-lo):.5f})' for i,(x,y) in enumerate(pts))+r'};\end{tikzpicture}\par'
 s+=r'\begin{center}\small\begin{tabular}{rr}\hline $x$ & $y$\\\hline'+'\n'
 for x,y in pts[::32]:s+=fmt(x)+' & '+fmt(y)+r'\\'+'\n'
 return s+r'\hline\end{tabular}\end{center}'
