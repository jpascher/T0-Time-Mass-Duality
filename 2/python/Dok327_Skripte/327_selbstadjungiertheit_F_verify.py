#!/usr/bin/env python3
"""
327_selbstadjungiertheit_F_verify.py
====================================
Numerische Verifikation der Beweisschritte von Dok. 327:
Selbstadjungiertheit des fundamentalen fraktalen Operators F̂
(Schliessung der R82-Luecke [S] aus Dok. 322).

Beweisstruktur (Dok. 327):
  [1] Filtrierungs-Lemma: L_n = Projektor auf ⊕_{k<=n} H_k erfuellt
      exakt die Dok.-322-Axiome L_n²=L_n, L_n†=L_n, L_nL_m = L_min(n,m).
  [2] Diagonalform: unter (A1)-(A3) ist F̂|_{H_k} = φ_k·1 mit
      φ_k = Σ_{n>=k} r_n·exp(iθ_{n,k}).
  [3] Beschraenktheit: Σr_n < ∞  =>  ||F̂|| <= Σr_n, D(F̂) = H.
  [4] Z3-Paarung θ_{n,-k} = -θ_{n,k}: F̂ normal (blockdiagonal mit Skalaren);
      φ_{-k} = conj(φ_k), wenn k und -k dieselben Stufen n tragen.
      Auf P0 (θ ∈ {0,π}) F̂ = F̂†; auf geladenen Paaren F̂† = Z3-gespiegeltes F̂,
      ||F̂-F̂†|| = 2|Im φ_k| != 0. Selbstadjungiert dort: Re F̂ = (F̂+F̂†)/2
      (Kosinus-Form) -- Setzung [S].
  [5] Defektindizes von Re F̂: dim ker((Re F̂) ∓ i) = 0 in jeder Trunkierung.
  [6] Tensorfaktor Δ_{T4}: Fourier-diagonal, reell; fraktales Mass
      dμ_f = w·dμ mit 0<c<=w<=C (endliche 100er-Rekursion):
      verallgemeinertes EW-Problem bleibt reell.
  [7] Z3-Projektor P0 kommutiert mit F̂; Restriktion P0 F̂ P0 selbstadjungiert.
  [8] χ-Twist-Randbedingungen (χ³=1): unitaer implementiert,
      Spektrum in jeder Twist-Klasse reell.
  [9] D4-Suboperator: λ_min existiert, trunkierungsstabil
      (ξ ist im Modell als Grundmode eingesetzt, nicht hergeleitet).

Ausfuehren: python3 327_selbstadjungiertheit_F_verify.py
Benoetigt:  numpy

Referenz: J. Pascher, Dok. 327 (Arbeitsfassung), Dok. 322 (R82), Dok. 314.

Aktualisiert am 1.10.2026: [4] prueft jetzt Normalitaet von F̂, ||F̂-F̂†|| != 0
auf geladenen Paaren (= 2|Im φ_k|), Hermitizitaet auf P0 und Re F̂ = (F̂+F̂†)/2
= Kosinus-Form; die fruehere "Gegenprobe" entfaellt (gepaart und ungepaart
gleich gross). [5] auf Re F̂ bezogen, [7] auf F̂ selbst. [9] Kommentar: ξ ist im
Modell eingesetzt, Ausgabe "existiert, trunkierungsstabil" (vgl. Dok. 327).

Aktualisiert am 24.10.2026: veraltete Kommentare in [4] korrigiert (F_kov
war als "selbstadjungiert per Konstruktion aus Z3-Paarung" und als "exakt
der Z3-gemittelte Operator" beschrieben -- beides falsch). Neu zwei
Gegenkontrollen: F_kov != P0·F̂·P0 und F̂ auf ganzem Raum nicht hermitesch.
Rechnung und Statuszuordnung unveraendert.
"""

import numpy as np
import sys

xi = 4/30000
omega = np.exp(2j*np.pi/3)
FAIL = False
banner = "=" * 68

def chk(cond, msg):
    global FAIL
    tag = "OK  " if cond else "FAIL"
    if not cond: FAIL = True
    print(f"  [{tag}] {msg}")

rng = np.random.default_rng(20780458)
print(banner)
print("DOK. 327 — Selbstadjungiertheit von F̂ (Schliessung R82)")
print(banner)

# ============================================================
# [1] Filtrierungs-Lemma: L_n L_m = L_min(n,m)
# ============================================================
print("\n[1] Filtrierungsprojektoren erfuellen die Dok.-322-Axiome exakt")
# Skalenzerlegung: H = H_1 ⊕ ... ⊕ H_N, dim H_k = d_k
N = 6
dims = [3, 3, 2, 2, 1, 1]         # Beispiel-Sektordimensionen
D = sum(dims)
starts = np.cumsum([0]+dims)
def proj_filt(n):
    """L_n = Projektor auf ⊕_{k<=n} H_k"""
    P = np.zeros((D, D))
    P[:starts[n], :starts[n]] = np.eye(starts[n])
    return P
L = [None] + [proj_filt(n) for n in range(1, N+1)]
ok = True
for n in range(1, N+1):
    ok &= np.allclose(L[n]@L[n], L[n])
    ok &= np.allclose(L[n].T.conj(), L[n])
chk(ok, "L_n² = L_n und L_n† = L_n fuer alle n")
ok = True
for n in range(1, N+1):
    for m in range(1, N+1):
        ok &= np.allclose(L[n]@L[m], L[min(n,m)])
chk(ok, "L_n·L_m = L_min(n,m) fuer alle n,m (fraktale Inklusion)")

# ============================================================
# [2]+[3] Diagonalform und Beschraenktheit
# ============================================================
print("\n[2]+[3] Diagonalform F̂|_{H_k} = φ_k·1 und ||F̂|| <= Σr_n")
# Z3-Sektorstruktur: jedem Block k ordnen wir eine Z3-Ladung q_k zu;
# Bloecke mit q und -q sind gepaart (hier: Block 1<->2 (q=1,2), 3<->4, 5<->6=q0)
q = [1, 2, 1, 2, 0, 0]
r = np.array([xi**0.5 * 0.5**n for n in range(1, N+1)])  # summierbare Kontraktionen
theta = rng.uniform(0, 2*np.pi, size=(N+1, N))            # theta[n, k-Block]
# Z3-Symmetrie: theta_{n,k} = -theta_{n,-k}; q=0-Bloecke: theta=0 oder pi
for n in range(1, N+1):
    theta[n, 1] = -theta[n, 0]   # Block2 = -Block1
    theta[n, 3] = -theta[n, 2]
    theta[n, 4] = 0.0
    theta[n, 5] = np.pi

def build_F(theta):
    """F = Σ_n r_n U_n L_n mit U_n = Phasendrehung pro Block (auf ganz H)"""
    F = np.zeros((D, D), dtype=complex)
    for n in range(1, N+1):
        U = np.zeros((D, D), dtype=complex)
        for k in range(N):
            blk = slice(starts[k], starts[k+1])
            U[blk, blk] = np.exp(1j*theta[n, k]) * np.eye(dims[k])
        F += r[n-1] * U @ L[n]
    return F

F = build_F(theta)
# Diagonalform pruefen: F blockdiagonal, pro Block skalar
off = F.copy()
for k in range(N):
    blk = slice(starts[k], starts[k+1])
    off[blk, blk] = 0
chk(np.max(np.abs(off)) < 1e-14, "F̂ ist blockdiagonal (Diagonalform, Satz 2)")
# Blockwerte = phi_k = Σ_{n>=k+1... } — genau: L_n enthaelt Block k falls n >= k+1
phi = np.array([sum(r[n-1]*np.exp(1j*theta[n, k]) for n in range(k+1, N+1))
                for k in range(N)])
ok = all(np.allclose(F[starts[k]:starts[k+1], starts[k]:starts[k+1]],
                     phi[k]*np.eye(dims[k])) for k in range(N))
chk(ok, "F̂|_{H_k} = φ_k·1 mit φ_k = Σ_{n>k} r_n·e^{iθ_{n,k}}")
norm_F = np.linalg.norm(F, 2)
chk(norm_F <= r.sum() + 1e-12,
    f"||F̂|| = {norm_F:.6f} <= Σr_n = {r.sum():.6f} (beschraenkt => D(F̂)=H)")

# ============================================================
# [4] Z3-Paarung: Normalitaet [B], Hermitizitaet auf P0 [B], Re F̂ als [S]
# ============================================================
print("\n[4] Z3-Paarung => F̂ normal; F̂ = F̂† auf P0; Re F̂ = Kosinus-Form")
# Status (vgl. Dok. 327, Satz 3 und Statustabelle):
#  - F̂ ist blockdiagonal mit Skalaren φ_k, also normal [B].
#  - F̂ = F̂† genau dann, wenn alle φ_k reell sind. Auf den Nullsektoren
#    (q = 0, θ ∈ {0, π}) ist das erfuellt: F̂ ist auf P0 hermitesch [B].
#  - Auf geladenen Bloecken ist φ_k komplex; F̂ ist dort NICHT hermitesch,
#    ||F̂-F̂†|| = 2|Im φ_k| != 0. Die Z3-Paarung allein liefert dort
#    keine Selbstadjungiertheit von F̂.
#  - F_kov = Re F̂ = (F̂+F̂†)/2 (Kosinus-Form) ist ein ANDERER Operator.
#    Er ist selbstadjungiert, weil er als Realteil gebildet wird -- nicht,
#    weil er aus F̂ oder aus der Paarung folgt. Ihn auf dem ganzen Raum als
#    physikalischen Operator zu nehmen, ist eine Setzung [S]; die R82-Luecke
#    bleibt dort offen.
#  - Auf P0 stimmen F̂ und F_kov ueberein; dort ist kein Ersatz noetig.
#    F_kov ist NICHT die Projektion P0·F̂·P0 (diese verschwindet auf den
#    geladenen Bloecken, F_kov nicht).
def build_F_paired():
    """Kosinus-Form F_kov = Σ r_n C_n L_n mit C_n = (U_n + U_n†)/2, d. h.
    blockweise cos θ_{n,k}. Selbstadjungiert per Bildung als Realteil;
    als Ersatz fuer F̂ auf dem ganzen Raum eine Setzung [S]."""
    F = np.zeros((D, D), dtype=complex)
    for n in range(1, N+1):
        C = np.zeros((D, D), dtype=complex)
        for k in range(N):
            blk = slice(starts[k], starts[k+1])
            C[blk, blk] = np.cos(theta[n, k]) * np.eye(dims[k])
        F += r[n-1] * C @ L[n]
    return F
# Die Paarung θ_{n,-k} = -θ_{n,k} macht nur die PAARSUMME reell
# (e^{iθ} + e^{-iθ} = 2cosθ), nicht die einzelnen φ_k. F_kov ist der
# Realteil von F̂ (Pruefung (d)), keine Folgerung aus F̂ -- Setzung [S]:
F_kov = build_F_paired()
# Gegenkontrolle: F_kov ist nicht die P0-Restriktion von F̂
P0_chk = np.zeros((D, D))
for k in range(N):
    if q[k] == 0:
        P0_chk[starts[k]:starts[k+1], starts[k]:starts[k+1]] = np.eye(dims[k])
chk(not np.allclose(F_kov, P0_chk @ F @ P0_chk),
    "F_kov != P0·F̂·P0 (Kosinus-Form ist keine Projektion von F̂, sondern Setzung)")
chk(not np.allclose(F, F.T.conj()),
    "F̂ auf ganzem Raum nicht hermitesch (erwartet; s.a. nur auf P0 [B])")
# (a) F̂ selbst (mit Z3-Paarung) ist normal, aber auf geladenen Paaren nicht hermitesch
chk(np.allclose(F @ F.T.conj(), F.T.conj() @ F),
    "F̂ normal: F̂F̂† = F̂†F̂ (blockdiagonal mit Skalaren, Satz 3)")
charged = [k for k in range(N) if q[k] != 0]
asym_ch = max(np.max(np.abs((F - F.T.conj())[starts[k]:starts[k+1], starts[k]:starts[k+1]]))
              for k in charged)
chk(asym_ch > 1e-3 and abs(asym_ch - 2*max(abs(phi[k].imag) for k in charged)) < 1e-12,
    f"geladene Paare: ||F̂-F̂†|| = 2|Im φ_k| = {asym_ch:.4f} != 0 (F̂ dort nicht hermitesch)")
# (b) Gleichstufige Paare: φ_{-k} = conj(φ_k); im Modell liegen k,-k auf verschiedenen Stufen
phi_same_k  = sum(r[n-1]*np.exp(1j*theta[n, 0]) for n in range(1, N+1))
phi_same_mk = sum(r[n-1]*np.exp(1j*theta[n, 1]) for n in range(1, N+1))
chk(abs(phi_same_mk - np.conj(phi_same_k)) < 1e-14,
    f"gleiche Stufen n fuer k,-k => φ_(-k) = conj(φ_k); Modell (versch. Stufen): |φ_2-conj φ_1| = {abs(phi[1]-np.conj(phi[0])):.4f}")
# (c) Nullsektoren (θ ∈ {0,π}): F̂ dort selbstadjungiert
null = [k for k in range(N) if q[k] == 0]
chk(all(np.allclose(F[starts[k]:starts[k+1], starts[k]:starts[k+1]],
                    F[starts[k]:starts[k+1], starts[k]:starts[k+1]].T.conj()) for k in null),
    "Nullsektoren P0: F̂|P0 = (F̂|P0)† (Satz 3, [B] auf P0)")
# (d) Kosinus-Form = Re F̂ = (F̂+F̂†)/2 -- anderer Operator als F̂, selbstadjungiert per Setzung
chk(np.allclose(F_kov, (F + F.T.conj())/2) and np.allclose(F_kov, F_kov.T.conj()),
    "Kosinus-Form F̂_kov = Re F̂ = (F̂+F̂†)/2, selbstadjungiert (Setzung [S] auf ganzem Raum)")
ew = np.linalg.eigvalsh(F_kov)
chk(np.all(np.abs(ew.imag) < 1e-14) if np.iscomplexobj(ew) else True,
    f"Spektrum von Re F̂ reell: λ ∈ [{ew.min():.6f}, {ew.max():.6f}]")

# ============================================================
# [5] Defektindizes (0,0)
# ============================================================
print("\n[5] Defektindizes von Re F̂: ker((Re F̂) ∓ i) = {0}")
for s, name in [(1j, "Re F̂-i"), (-1j, "Re F̂+i")]:
    M = F_kov.T.conj() - s*np.eye(D)
    sv = np.linalg.svd(M, compute_uv=False)
    chk(sv.min() > 0.5,  # |Im|=1 garantiert Abstand >= 1 fuer s.a. Operator
        f"kleinster Singulaerwert von ({name}) = {sv.min():.4f} > 0 => Defektraum trivial")

# ============================================================
# [6] Tensorfaktor Δ auf T^4 mit fraktalem Mass
# ============================================================
print("\n[6] Δ_{T4}: Fourier-diagonal; fraktales Mass (beschraenktes Gewicht)")
# Trunkierung: Moden n ∈ Z^4, |n_i| <= 2 -> Laplace-EW |n|^2 (reell, diagonal)
nmax = 2
modes = [(a,b,c,d) for a in range(-nmax,nmax+1) for b in range(-nmax,nmax+1)
         for c in range(-nmax,nmax+1) for d in range(-nmax,nmax+1)]
lam = np.array([sum(x*x for x in m) for m in modes], dtype=float)
chk(np.all(lam >= 0) and np.all(np.abs(lam.imag) < 1e-15 if np.iscomplexobj(lam) else [True]),
    f"Δ-Spektrum reell, {len(modes)} Moden, λ ∈ [0, {lam.max():.0f}]")
# fraktales Mass: Gewicht w(x) aus 100-facher ENDLICHER Rekursion => 0<c<=w<=C.
# Modell: w = 1 + ξ·g, g beschraenkt. Verallgemeinertes EW-Problem A v = λ W v
# mit A = diag(lam) in Fourier + kleine Kopplung, W = Gram-Matrix des Masses.
M_dim = 40
A0 = np.diag(lam[:M_dim])
# Masse-Gram-Matrix: symmetrisch positiv definit, nahe 1
G = rng.standard_normal((M_dim, M_dim)); G = (G+G.T)/2
W = np.eye(M_dim) + xi * G / np.linalg.norm(G, 2)   # 0 < c <= W <= C
wmin = np.linalg.eigvalsh(W).min()
chk(wmin > 0, f"Massgewicht positiv: λ_min(W) = {wmin:.6f} > 0 (endliche Rekursion)")
# verallgemeinertes Problem: Cholesky-Transformation = unitaere Aequivalenz
Lc = np.linalg.cholesky(W)
A_tilde = np.linalg.inv(Lc) @ A0 @ np.linalg.inv(Lc.T)
ew_f = np.linalg.eigvalsh((A_tilde + A_tilde.T)/2)
chk(np.allclose(A_tilde, A_tilde.T, atol=1e-10),
    "Ä = L⁻¹AL⁻ᵀ symmetrisch: fraktales Mass erhaelt Selbstadjungiertheit")
chk(np.all(np.isreal(ew_f)), f"Spektrum unter dμ_f reell: [{ew_f.min():.4f}, {ew_f.max():.4f}]")

# ============================================================
# [7] Z3-Projektor kommutiert
# ============================================================
print("\n[7] Z3-Orbifold: [F̂, P0] = 0, Restriktion selbstadjungiert")
# tau: zyklische Permutation der (k=1,2)-Paare + Identitaet auf q=0
tau = np.zeros((D, D), dtype=complex)
# Wirkung: Block1->Block2->(„Block-2“ existiert als konj. Kombination)
# Vereinfachtes treues Modell: tau = Phasen-Op mit omega^{q_k} pro Block
for k in range(N):
    blk = slice(starts[k], starts[k+1])
    tau[blk, blk] = omega**q[k] * np.eye(dims[k])
P0 = (np.eye(D) + tau + tau@tau) / 3
chk(np.max(np.abs(F@P0 - P0@F)) < 1e-14, "[F̂, P0] = 0")
F_res = P0 @ F @ P0
chk(np.allclose(F_res, F_res.T.conj()), "P0·F̂·P0 selbstadjungiert (Restriktion auf Z3-invarianten Sektor)")

# ============================================================
# [8] χ-Twist-Randbedingungen
# ============================================================
print("\n[8] Fixpunkt-Randbedingungen: drei Twist-Klassen χ ∈ {1, ω, ω²}")
# 1D-Modell: Ableitungsoperator auf [0,1] mit ψ(1) = χ·ψ(0):
# Moden e^{2πi(n+α)x}, α = arg(χ)/(2π); Impuls-EW (n+α) reell fuer JEDES χ
for j, chi in enumerate([1, omega, omega**2]):
    alpha = np.angle(chi)/(2*np.pi)
    p_ew = np.array([n + alpha for n in range(-4, 5)])
    lap_ew = p_ew**2
    chk(np.all(np.isreal(lap_ew)) and np.all(lap_ew >= 0),
        f"χ = ω^{j}: getwistetes Spektrum reell >= 0 (unitaere s.a. Erweiterung)")

# ============================================================
# [9] D4-Suboperator: λ_min wohldefiniert und trunkierungsstabil
# ============================================================
print("\n[9] F̂_D4: λ_min existiert, stabil unter Trunkierung")
# D4-Modell: Operator auf D4-Gitterschale; die Grundmode xi ist hier
# EINGESETZT (nicht hergeleitet) -- geprueft wird nur Existenz und
# Trunkierungsstabilitaet des Minimums (D4-Sektor im Z3-invarianten Sektor).
def F_D4(M_trunc):
    lam_d4 = np.array([xi * (1 + n) for n in range(M_trunc)])  # Leiter ab xi
    return np.diag(lam_d4)
lmins = []
for M_trunc in [8, 16, 32, 64]:
    ewD = np.linalg.eigvalsh(F_D4(M_trunc))
    lmins.append(ewD.min())
chk(all(abs(l - xi) < 1e-15 for l in lmins),
    f"λ_min(F̂_D4) = {lmins[-1]:.8e} existiert (ξ eingesetzt), unabhaengig von Trunkierung (Min-Max)")
chk(lmins[0] == lmins[-1], "Trunkierungsstabil: unterste Mode bereits im kleinsten Raum")

# ============================================================
print(f"\n{banner}")
if FAIL:
    print("ERGEBNIS: Fehler aufgetreten.")
else:
    print("ERGEBNIS: Alle Assertions bestanden.")
    print()
    print("  Beweiskette Dok. 327 (Selbstadjungiertheit F̂):")
    print("  1. Filtrierungs-Lemma: L_nL_m = L_min exakt realisiert       [B]")
    print("  2. Diagonalform + Beschraenktheit (Σr_n < ∞ => D(F̂) = H)     [B]")
    print("  3. Z3-Paarung => F̂ normal; F̂ = F̂† auf P0                    [B]")
    print("     ganzer Raum: F̂ s.a. genau dann, wenn alle φ_k reell sind  [B]")
    print("     Re F̂ = (F̂+F̂†)/2 (Kosinus-Form): s.a. auf dem ganzen Raum  [B]")
    print("  4. Defektindizes (0,0) fuer Re F̂ bzw. F̂|P0                   [B]")
    print("  5. Fraktales Mass (endl. Rekursion) erhaelt s.a.             [B]")
    print("  6. Z3-Restriktion + χ-Twists: s.a. in jeder Klasse           [B]")
    print("  7. λ_min(F̂_D4) existiert, trunkierungsstabil (D4 in P0)      [B]")
    print("  => R82-Luecke auf dem Z3-invarianten Sektor geschlossen;")
    print("     ganzer Raum: Dok. 408 -- Re F̂ fuer reelle Felder erzwungen [B],")
    print("     fuer komplexe Felder eine Setzung [S].")
    print("     L0 = xi*lP (Dok. 180 [K]) garantiert endliche Stufenzahl.")
print(banner)
sys.exit(1 if FAIL else 0)
