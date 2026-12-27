#!/usr/bin/env python3
"""Abbildungen zu Dok. 426 (De/En).
  426_ein_geraet    links der Grat bei zwei Ausgaengen, rechts die Teilung bei drei Ausgaengen
  426_tafel         die Tafel des Rechenbeispiels und die beiden Geraete
  426_reihenfolge   dieselben Lagen, einmal A zuerst, einmal B zuerst
Die Grate sind gezeichnet mit der Gleichung aus Dok. 230: Hoehe V(z) mit V' = -(z-lam)(1-z^2). Zahlen wie in pruef_426_zwei_geraete.py.
Aufruf: python3 abb_426_bilder.py [Zielordner] [Endung]"""
import os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
T = {"De": dict(k=",", zwei="Zwei Ausgänge", drei="Drei Ausgänge", grat="Grat", kugel="Teilchen", t1="Tal +", t2="Tal $-$", hier="Grat liegt hier: es kommt +", dort="hier: $-$", ger="Gerät", tl="Teilchen", aus="Ausgang",
                tafel="Tafel des Paars", summe="Summe", ga="Gerät bei A", gb="Gerät bei B", vor="vor As\nAbschluss", nach="danach", za="Zeilensummen 50 : 50", zb="Zeile + : 40 zu 10",
                za1="A schließt zuerst ab", zb1="B schließt zuerst ab", xa="Lage des Geräts bei A", xb="Lage des Geräts bei B", lauf="derselbe Lauf"),
     "En": dict(k=".", zwei="Two outcomes", drei="Three outcomes", grat="ridge", kugel="particle", t1="valley +", t2="valley $-$", hier="ridge lies here: + occurs", dort="here: $-$", ger="device", tl="particle", aus="Outcome",
                tafel="Table of the pair", summe="sum", ga="Device at A", gb="Device at B", vor="before A\ncloses", nach="afterwards", za="Row sums 50 : 50", zb="Row + : 40 to 10",
                za1="A closes first", zb1="B closes first", xa="position of the device at A", xb="position of the device at B", lauf="the same run")}
STIL = {"font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans", "font.size": 7.5, "axes.labelsize": 7.8, "xtick.labelsize": 7, "ytick.labelsize": 7, "pdf.fonttype": 42, "axes.linewidth": .7}
BL, OR, GR, DU = "#1f4e9c", "#b4540f", "#5f5f5f", "#222222"
HB, HO, HB2, HO2 = "#a9bfe2", "#f0c19b", "#dbe5f4", "#fae6d6"
def V(z, l): return -(z**2/2-l*z-z**4/4+l*z**3/3)
def huegel(ax, l, r=1.22):
    z = np.linspace(-r, r, 500); h = V(z, l); s = 1/(V(l, l)-min(V(-1, l), V(1, l))); f = lambda a: (V(a, l)-V(l, l))*s     # Grat auf Hoehe 0, tiefstes Tal bei -1
    ax.plot(z, f(z), color=GR, lw=1.4, zorder=2); ax.fill_between(z, f(z), -1.55, color="#ececec", lw=0, zorder=0); ax.set(xlim=(-r, r), ylim=(-1.55, .62)); ax.axis("off"); return f
def kugel(ax, f, z, farbe, voll=True, d=.105): ax.plot([z], [f(z)+d], "o", ms=8.5, mfc=farbe if voll else "white", mec=farbe, mew=1.1, zorder=4)
def rollt(ax, f, a, b, farbe):
    w = np.linspace(a, b, 60); ax.plot(w[:-4], f(w[:-4])+.27, color=farbe, lw=1.1, zorder=3); ax.annotate("", (b, f(b)+.27), (w[-5], f(w[-5])+.27), arrowprops=dict(arrowstyle="-|>", color=farbe, lw=.4, shrinkA=0, shrinkB=0, mutation_scale=8), zorder=3)
def ein_geraet(t):
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.3, 2.35), gridspec_kw=dict(width_ratios=(1.2, 1), left=.01, right=.99, bottom=.02, top=.9, wspace=.08))
    l, z = -.25, .4; f = huegel(a, l); a.set_ylim(-1.95, .62); kugel(a, f, z, BL); rollt(a, f, z+.14, .93, BL); a.plot([l, l], [f(l), f(l)+.12], color=OR, lw=1.4)
    a.text(l, f(l)+.17, t["grat"]+" $\\lambda$", color=OR, ha="center", va="bottom", fontsize=8.2); a.text(z+.05, f(z)+.33, t["kugel"]+" $z$", color=BL, ha="left", va="bottom", fontsize=8.2)
    a.text(1, f(1)-.13, t["t1"], ha="center", va="top", color=DU); a.text(-1, f(-1)-.13, t["t2"], ha="center", va="top", color=DU); fig.text(.27, .985, t["zwei"], fontsize=8.5, color=DU, ha="center", va="top"); fig.text(.775, .985, t["drei"], fontsize=8.5, color=DU, ha="center", va="top")
    a.fill_between([-1.3, 1.3], -1.95, -1.42, color="white", zorder=1, lw=0)                    # Leiste unter dem Bild: Laenge = Anteil
    a.add_patch(Rectangle((-1, -1.75), 1.4, .26, fc=HB, ec="white", zorder=3)); a.add_patch(Rectangle((.4, -1.75), .6, .26, fc=HO2, ec="white", zorder=3))
    a.text(-.3, -1.62, t["hier"], ha="center", va="center", fontsize=7.2, color=DU, zorder=5); a.text(.7, -1.62, t["dort"], ha="center", va="center", fontsize=7.2, color=DU, zorder=5)
    a.text(-1.03, -1.62, "$-1$", ha="right", va="center", fontsize=7, color=GR, zorder=5); a.text(1.03, -1.62, "$+1$", ha="left", va="center", fontsize=7, color=GR, zorder=5); a.plot([z, z], [-1.49, f(z)], color=BL, lw=.7, ls=(0, (3, 2)), zorder=1)
    E = np.array([[0, 0], [1, 0], [.5, np.sqrt(3)/2]]); p = np.array([.5, .3, .2]); P = p@E; q = np.array([.16, .30, .54])@E
    for i, c in enumerate((HB, HO, "#d9d9d9")):
        o = [E[j] for j in range(3) if j != i]; b.add_patch(Polygon([P, *o], closed=True, fc=c, ec="white", lw=1.2, zorder=1)); n = f"{t['aus']} {i+1}"+("\n" if i < 2 else ": ")+f"{100*p[i]:.0f} %"
        if i == 1: b.annotate(n, (.37, .47), (-.06, .73), ha="center", va="center", fontsize=7.4, color=DU, linespacing=1.15, arrowprops=dict(arrowstyle="-", color=GR, lw=.7, shrinkB=0), zorder=5)
        else: b.text(*((.63, .27), None, (.5, .045))[i], n, ha="center", va="center", fontsize=7.4, color=DU, zorder=3, linespacing=1.15)
    b.add_patch(Polygon(E, closed=True, fill=False, ec=GR, lw=1.1, zorder=4)); b.plot(*P, "o", ms=6.5, color=BL, zorder=5); b.annotate(t["tl"], P, (P[0]-.72, P[1]+.17), color=BL, fontsize=8, ha="left", va="center", arrowprops=dict(arrowstyle="-", color=BL, lw=.7, shrinkB=4))
    b.plot(*q, "x", ms=6.5, mew=1.7, color=OR, zorder=5); b.annotate(t["ger"], q, (q[0]+.33, q[1]+.17), color=OR, fontsize=8, ha="left", va="center", arrowprops=dict(arrowstyle="-", color=OR, lw=.7, shrinkB=4))
    b.set(xlim=(-.34, 1.16), ylim=(-.03, .90), aspect="equal"); b.axis("off"); return fig
def tafel(t):
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(6.3, 2.0), gridspec_kw=dict(width_ratios=(1.02, 1, 1), left=.01, right=.99, bottom=.02, top=.88, wspace=.07))
    W = ((40, 10), (5, 45)); fa = lambda w: plt.matplotlib.colors.to_hex(np.array([1, 1, 1])*(1-w/62)+np.array(matplotlib.colors.to_rgb(HB))*(w/62))
    for i in (0, 1):
        a.text(-.12, 1.5-i, "A: "+("+", "$-$")[i], ha="right", va="center", fontsize=8.2); a.text(i+.5, 2.13, "B: "+("+", "$-$")[i], ha="center", va="bottom", fontsize=8.2)
        a.text(2.42, 1.5-i, f"{sum(W[i])} %", ha="center", va="center", color=GR, fontsize=7.6); a.text(i+.5, -.14, f"{W[0][i]+W[1][i]} %", ha="center", va="top", color=GR, fontsize=7.6)
        for j in (0, 1): a.add_patch(Rectangle((j, 1-i), 1, 1, fc=fa(W[i][j]), ec="white", lw=1.4)); a.text(j+.5, 1.5-i, f"{W[i][j]} %", ha="center", va="center", fontsize=9, color=DU)
    a.add_patch(Rectangle((-.02, .99), 2.04, 1.02, fill=False, ec=OR, lw=1.6, zorder=4)); a.text(2.42, 2.13, t["summe"], ha="center", va="bottom", color=GR, fontsize=7.6); a.text(-.12, -.14, t["summe"], ha="right", va="top", color=GR, fontsize=7.6)
    a.set(xlim=(-.78, 2.78), ylim=(-.5, 2.5)); a.axis("off"); a.set_title(t["tafel"], fontsize=8.5, color=DU)
    for ax, l, z, ti, un in ((b, -.4, 0., t["ga"], t["za"]), (c, .4, .6, t["gb"], t["zb"])):
        f = huegel(ax, l); kugel(ax, f, z, BL); rollt(ax, f, z+.13, .93, BL); ax.text(l, f(l)+.13, t["grat"], color=OR, ha="center", va="bottom", fontsize=8); ax.plot([l, l], [f(l), f(l)+.1], color=OR, lw=1.4)
        ax.text(1, f(1)-.14, "+", ha="center", va="top", fontsize=9); ax.text(-1, f(-1)-.14, "$-$", ha="center", va="top", fontsize=9); ax.set_title(ti, fontsize=8.5, color=DU); ax.text(0, -1.52, un, ha="center", va="bottom", fontsize=7.4, color=DU)
        if ax is c: kugel(ax, f, -.1, BL, False); ax.text(-.33, f(-.1)+.16, t["vor"], color=BL, ha="right", va="center", fontsize=7.2, linespacing=1.1); ax.text(1.2, f(.6)+.34, t["nach"], color=BL, ha="right", va="bottom", fontsize=7.2)
    return fig
def reihenfolge(t):
    fig, ax = plt.subplots(1, 2, figsize=(6.3, 2.95), gridspec_kw=dict(left=.075, right=.985, bottom=.135, top=.92, wspace=.22)); r = lambda a: f"{a:g}".replace(".", t["k"])
    A = ((0, 0, .5, .8, HB, "+ +", "40 %", 0), (0, .8, .5, .2, HB2, "+ $-$", "10 %", 0), (.5, 0, .5, .1, HO2, "$-$ +", "5 %", 1), (.5, .1, .5, .9, HO, "$-$ $-$", "45 %", 0))
    B = ((0, 0, 40/45, .45, HB, "+ +", "40 %", 0), (40/45, 0, 5/45, .45, HO2, "$-$ +", "5 %", 2), (0, .45, 10/55, .55, HB2, "+ $-$", "10 %", 0), (10/55, .45, 45/55, .55, HO, "$-$ $-$", "45 %", 0))
    for x, F, ti in ((ax[0], A, t["za1"]), (ax[1], B, t["zb1"])):
        for u, v, b, h, c, n, w, art in F:
            x.add_patch(Rectangle((u, v), b, h, fc=c, ec="white", lw=1.3)); x.text(u+b/2, v+h/2, n+("\n" if art == 0 else "   ")+w, ha="center", va="center", fontsize=8.2 if art == 0 else 7.2, color=DU, rotation=90 if art == 2 else 0, linespacing=1.25)
        x.plot([.3], [.7], "o", ms=6, color=OR, zorder=5, mec="white", mew=.8); x.text(.25 if x is ax[0] else .36, .61, t["lauf"], color=OR, fontsize=7.6, va="center", ha="center"); x.set(xlim=(0, 1), ylim=(0, 1), aspect="equal", xticks=[0, .5, 1], yticks=[0, .5, 1], xlabel=t["xa"], ylabel=t["xb"])
        x.set_xticklabels([r(k) for k in (0, .5, 1)]); x.set_yticklabels([r(k) for k in (0, .5, 1)]); x.set_title(ti, fontsize=8.5, color=DU); x.tick_params(length=2.5)
        for s in x.spines.values(): s.set_color(GR)
    return fig
if __name__ == "__main__":
    ziel = sys.argv[1] if len(sys.argv) > 1 else "."; end = sys.argv[2] if len(sys.argv) > 2 else "pdf"
    with plt.rc_context(STIL):
        for l, t in T.items():
            for n, g in (("ein_geraet", ein_geraet), ("tafel", tafel), ("reihenfolge", reihenfolge)): f = g(t); f.savefig(os.path.join(ziel, f"426_{n}_{l}.{end}"), dpi=200); plt.close(f)
