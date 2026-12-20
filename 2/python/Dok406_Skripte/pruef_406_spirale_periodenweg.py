#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pruef_406_spirale_periodenweg.py -- Pruefskript zu Dok. 406
(Nichtschliessung und Perioden: die FFGFT-Spirale und der Schanuel-Beweis).

Behauptungen:
  1. Der Periodenweg u(s) = exp(s*(1+2*pi*i)), 0 <= s <= 1, ist eine
     logarithmische Spirale mit ln|u| = arg(u)/(2*pi); er endet in e,
     umlaeuft den Nullpunkt genau einmal, und das Integral von du/u laengs
     des Weges ist 1 + 2*pi*i (nicht 1).                              [E]
  2. Endpunkt allein unterscheidet die Stockwerke nicht:
     exp(1) = exp(1 + 2*pi*i); erst das Wegintegral trennt sie.       [E]
  3. Die FFGFT-Spirale aus der xi-Rekursion (A050, Dok. 295) hat in
     log-Polarkoordinaten dieselbe Richtung: je Praezessionsrunde
     Delta(ln rho) -> 1, also komplexe Periode je Runde -> 1 + 2*pi*i. [K]
  4. Der kumulierte Defekt D(k) ist die Riemann-Summe von Int du/u:
     D(k) - ln(1+k/75) saettigt (beschraenkte Konstante).             [K]
  5. Eingefrorener Fall: Rotationszahl 74/75 rational,
     exp(2*pi*i*74/75) ist 75-te Einheitswurzel (sichtbare Relation). [B]
  6. Feinwert-Treffer sind Naeherungen, keine Identitaeten:
     e^pi - pi = 19,9991 (nicht 20); K_frak aus alpha 0,98650 gegen
     74/75 = 0,98667 (Abstand 1,7e-4, A040).                          [Q]/[E]
  7. Verkuerzte Halbdrehung (Lesart zu Dok. 008):
     e^(i pi 74/75) + 1 = 1 - e^(-i pi/75), Betrag 0,0419.            [B]
Nur Standardbibliothek. Aufruf aus der Repo-Wurzel:
  python3 2/python/Dok406_Skripte/pruef_406_spirale_periodenweg.py
"""
import cmath
import math

XI0 = 4.0 / 30000.0
A = 100.0
N0 = 1.0 / (A * XI0)          # 75
TWO_PI = 2.0 * math.pi

ok = 0
n = 0


def check(name, cond):
    global ok, n
    n += 1
    ok += bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


# ---------------------------------------------------------------- 1, 2
z = complex(1.0, TWO_PI)
M = 200000
integral = 0j
max_dev = 0.0
u_prev = 1 + 0j
arg_unwrapped = 0.0
for j in range(1, M + 1):
    s = j / M
    u = cmath.exp(s * z)
    # Wegintegral du/u als Summe der Logarithmen kleiner Schritte
    step = cmath.log(u / u_prev)
    integral += step
    arg_unwrapped += step.imag
    max_dev = max(max_dev, abs(math.log(abs(u)) - arg_unwrapped / TWO_PI))
    u_prev = u

check("1a Weg endet in e (|u(1) - e| < 1e-9)", abs(u_prev - math.e) < 1e-9)
check("1b ln|u| = arg(u)/(2 pi) laengs des ganzen Weges (Abw. < 1e-9)", max_dev < 1e-9)
check("1c Int du/u = 1 + 2 pi i (Abw. < 1e-9)", abs(integral - z) < 1e-9)
check("1d genau ein Umlauf: arg-Zuwachs / 2pi = 1", abs(arg_unwrapped / TWO_PI - 1.0) < 1e-9)
check("2  exp(1) = exp(1 + 2 pi i): Endpunkt trennt die Stockwerke nicht",
      abs(cmath.exp(1) - cmath.exp(z)) < 1e-12)
print("   Wegintegral = %.12f + %.12f i" % (integral.real, integral.imag))

# ---------------------------------------------------------------- 3, 4
x = XI0
D = 0.0
marks = {}
targets = (100, 1000, 10000, 100000, 1000000)
for k in range(1, 1000001):
    D += A * x
    x = x * (1 - A * x)
    if k in targets:
        marks[k] = D

print("\n   %9s %14s %14s %12s" % ("k", "D(k)", "ln(1+k/75)", "Differenz"))
diffs = []
for k in targets:
    ref = math.log(1 + k / N0)
    diffs.append(marks[k] - ref)
    print("   %9d %14.8f %14.8f %12.3e" % (k, marks[k], ref, marks[k] - ref))
check("4  D(k) - ln(1+k/75) saettigt (Aenderung letzte Dekade < 1e-4)",
      abs(diffs[-1] - diffs[-2]) < 1e-4)

# Spirale: rho = k + 75, beta = 2 pi D(k). Je Runde (Delta beta = 2 pi,
# also Delta D = 1) misst man Delta ln rho zwischen zwei Stellen mit D und D+1.
x = XI0
D = 0.0
rho_at = {}
next_level = 1
for k in range(1, 5000001):
    D += A * x
    x = x * (1 - A * x)
    if D >= next_level:
        rho_at[next_level] = k + N0
        next_level += 1
        if next_level > 10:
            break
ratios = []
for lvl in range(2, max(rho_at) + 1):
    ratios.append(math.log(rho_at[lvl] / rho_at[lvl - 1]))
print("\n   Delta ln rho je Runde:", " ".join("%.5f" % r for r in ratios))
check("3a Delta ln rho je Runde -> 1 (letzte Runde, Abw. < 1e-3)", abs(ratios[-1] - 1.0) < 1e-3)
period_per_turn = complex(ratios[-1], TWO_PI)
check("3b komplexe Periode je Runde -> 1 + 2 pi i (Abw. < 1e-3)", abs(period_per_turn - z) < 1e-3)
check("3c Selbstaehnlichkeit je Runde -> e (Abw. < 3e-3)", abs(math.exp(ratios[-1]) - math.e) < 3e-3)

# ---------------------------------------------------------------- 5
w = cmath.exp(2j * math.pi * 74 / 75)
check("5a Rotationszahl 74/75: w^75 = 1", abs(w ** 75 - 1) < 1e-9)
check("5b w^k != 1 fuer 1 <= k < 75 (primitive Einheitswurzel)",
      all(abs(w ** k - 1) > 1e-6 for k in range(1, 75)))
check("5c Schliessung nach 75 Umlaeufen: 75 * (74/75) = 74 ganz", 75 * 74 % 75 == 0)

# ---------------------------------------------------------------- 6
v = math.exp(math.pi) - math.pi
print("\n   e^pi - pi = %.10f" % v)
check("6a e^pi - pi liegt nahe 20, ist aber nicht 20 (|v-20| > 1e-4)", 1e-4 < abs(v - 20) < 1e-3)
k_alpha = 0.98650
k_frak = 74 / 75
print("   K_frak = 74/75 = %.6f, aus alpha (A040, A130) = %.5f, Abstand = %.2e"
      % (k_frak, k_alpha, k_frak - k_alpha))
check("6b Abstand K_frak - Wert aus alpha = 1,7e-4 (A040)", abs((k_frak - k_alpha) - 1.7e-4) < 1e-5)

h = abs(1 - cmath.exp(-1j * math.pi / 75))
print("   |1 - exp(-i pi/75)| = %.6f" % h)
check("7  verkuerzte Halbdrehung: e^(i pi 74/75) + 1 = 1 - e^(-i pi/75), Betrag 2 sin(pi/150) = 0,0419",
      abs(cmath.exp(1j * math.pi * 74 / 75) + 1 - (1 - cmath.exp(-1j * math.pi / 75))) < 1e-12
      and abs(h - 2 * math.sin(math.pi / 150)) < 1e-12 and abs(h - 0.0419) < 5e-5)

print("\nErgebnis: %d/%d" % (ok, n))
raise SystemExit(0 if ok == n else 1)
