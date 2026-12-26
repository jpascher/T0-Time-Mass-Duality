#!/usr/bin/env python3
"""pruef_147_ibm_rohdaten.py -- Dok. 147, 131, 175, A165, A284.

Rechnet die IBM-Messungen vom 28. Mai 2026 aus den Rohdaten nach (Korrelatoren und
Bell-Wahrscheinlichkeiten mit Job-IDs, CSV-Dateien in diesem Ordner) und prüft,
was sie aussagen und was nicht. Nur Standardbibliothek und numpy.
Hinweis: In chsh_stage2_2026.csv steht in der Spalte S noch die zuerst falsch
kombinierte Summe; S wird hier aus den vier Korrelatoren gebildet.
"""
import csv, math, os, statistics as st
import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
T = 2 * math.sqrt(2)
XI = 4 / 30000
n_ok = n_ges = 0

def pruefe(text, ok):
    global n_ok, n_ges
    n_ges += 1; n_ok += bool(ok)
    print(('ok    ' if ok else 'FEHLER') + ' ' + text)

def lade(f):
    with open(os.path.join(HIER, f)) as h:
        return list(csv.DictReader(h))

print('1. CHSH aus den Korrelatoren')
SW = {}
for name, f, m0, se0 in (('kingston', 'chsh_stage2_2026.csv', 2.7396, 0.0071),
                         ('marrakesh', 'chsh_stage2_marrakesh_2026.csv', 2.7016, 0.0138)):
    E = [[float(r[k]) for k in ('E_ab', 'E_abp', 'E_apb', 'E_apbp')] for r in lade(f)]
    S = [a + b + c - d for a, b, c, d in E]
    m, se = st.mean(S), st.stdev(S) / math.sqrt(len(S))
    SW[name] = (S, E)
    pruefe(f'{name}: {len(S)} Messungen, S = {m:.4f} +- {se:.4f}, {100*m/T:.1f} % von 2 Wurzel 2, '
           f'{(m-2)/se:.0f} sigma ueber 2', abs(m - m0) < 6e-5 and abs(se - se0) < 6e-5)
alle = SW['kingston'][0] + SW['marrakesh'][0]
pruefe(f'gepoolt: {st.mean(alle):.4f} +- {st.stdev(alle)/5:.4f}', abs(st.mean(alle) - 2.7244) < 6e-5)
d = st.mean(SW['kingston'][0]) - st.mean(SW['marrakesh'][0])
v = [st.variance(SW[k][0]) / len(SW[k][0]) for k in SW]
pruefe(f'Unterschied der Geraete {d:.3f}, Welch t = {d/math.sqrt(sum(v)):.2f}', abs(d / math.sqrt(sum(v)) - 2.46) < 0.01)

print('2. Woher die Luecke kommt')
B = lade('bell_repeatability_2026.csv')
F = st.mean(float(r['bell_fidelity']) for r in B)
z = 2 * F - 1
pruefe(f'50 Laeufe, Bell-Treue {F:.4f}: Kontrast {z:.4f}, bei gleichem Kontrast in X S = {z*T:.3f} (Luecke {100*(1-z):.1f} %)',
       abs(z - 0.9752) < 1e-4)
Em = [st.mean(x) for x in zip(*SW['kingston'][1])]
cz, cx = (Em[0] + Em[1]) / math.sqrt(2), (Em[2] - Em[3]) / math.sqrt(2)
pruefe(f'CHSH-Laeufe: Kontrast in Z {cz:.3f}, in X {cx:.3f} -- beide Achsen gleich stark gedaempft', abs(cz - cx) < 0.01)
pruefe(f'gemessene Luecke {100*(1-st.mean(SW["kingston"][0])/T):.2f} %, davon {100*(1-z):.1f} % schon im Bell-Lauf',
       st.mean(SW['kingston'][0]) < z * T)
vp = st.variance([float(r['P00']) for r in B])
pruefe(f'Streuung von P(00) zu Schrotrauschen: {vp/(0.25/2048):.2f}', abs(vp / (0.25 / 2048) - 1.023) < 1e-3)

print('3. xi-Effekt bei zwei Qubits')
g = T * XI * math.log(2) / (3 - XI)
luecke = T - st.mean(SW['kingston'][0])
pruefe(f'Delta S = {g:.2e} ({g/T:.1e} relativ): Luecke {luecke/g:.0f}-mal, Geraeteunterschied {d/g:.0f}-mal groesser',
       900 < luecke / g < 1100 and 420 < d / g < 450)
g2 = T * (XI + XI * math.log(2) / 3)
pruefe(f'mit dem Faktor (1 - xi f): Delta S = {g2:.2e}, Luecke {luecke/g2:.0f}-mal groesser', 180 < luecke / g2 < 200)

print('4. Was der Chip zur Verzoegerung xi d/c sagt: nichts')
dt = XI * 1e-3 / 2.998e8
pruefe(f'Abstand 1 mm: xi d/c = {dt:.1e} s, Auslesung rund 1e-6 s', dt < 1e-15)

print('5. Verzoegerung gegen Messungen ueber grosse Strecken')
pruefe(f'xi d/c entspricht {1/XI:.0f} c; fuer 1000 km {XI*1e6/2.99792458e8*1e9:.1f} ns', abs(XI * 1e6 / 2.99792458e8 - 444.75e-9) < 1e-11)
rho = 6.84e-6; s = (1 / 1.38e4 - rho) / 1e-3          # Yin 2013: 1,38e4 c bei beta = 1e-3
grenze = lambda b: 1 / (rho + s * b)
pruefe(f'Yin 2013 auf das Ruhsystem der Hintergrundstrahlung (beta = 1,33e-3) umgerechnet: {grenze(1.33e-3):.0f} c', grenze(1.33e-3) > 1 / XI)
b7 = (XI - rho) / s
pruefe(f'diese Messung schliesst 7500 c aus, solange das ausgezeichnete System langsamer als {b7*299792:.0f} km/s ist', 550 < b7 * 299792 < 600)
pruefe('Labormessung 2023 im Ruhsystem der Hintergrundstrahlung: 3,3e4 c > 7500 c', 3.3e4 > 1 / XI)

print('6. GHZ-Zustand: Paare allein verletzen nicht')
X, Y, Z, I = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]), np.eye(2)
def kron(L):
    r = np.eye(1)
    for a in L: r = np.kron(r, a)
    return r
def smax(R): return 2 * math.sqrt(sum(sorted(np.linalg.svd(R)[1] ** 2)[-2:]))
for n in (3, 6):
    psi = np.zeros(2 ** n); psi[0] = psi[-1] = 1 / math.sqrt(2)
    paar = np.array([[np.real(psi @ kron([p, q] + [I] * (n - 2)) @ psi) for q in (X, Y, Z)] for p in (X, Y, Z)])
    sort = np.array([[np.real(psi @ kron([p, q] + [X if p is q and p is not Z else I] * (n - 2)) @ psi)
                      for q in (X, Y, Z)] for p in (X, Y, Z)])
    pruefe(f'n = {n}: Paar allein S <= {smax(paar):.4f}; uebrige Qubits in X gemessen, nach Paritaet sortiert: {smax(sort):.4f}',
           abs(smax(paar) - 2) < 1e-9 and abs(smax(sort) - T) < 1e-9)

print(f'\nErgebnis: {n_ok}/{n_ges}')
raise SystemExit(n_ok != n_ges)
