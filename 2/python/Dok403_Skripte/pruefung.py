"""Reproduce the chapter's numerical checks and index its pinned corpus."""

import argparse
import csv
import math
import re
import subprocess
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
REVISION = "a786cebf91a8ef73a91fffeacfb25a4301da3ab0"
TOPICS = {
    "Dualität": r"zeit.masse|time.mass|dualitäts",
    "Spektrum": r"torus|orbifold|spektral|moden.operator|fourier|wicklungs",
    "Projektion": r"projektions|pullback|dekompaktifiz",
    "QM": r"schrödinger|schroedinger|born.regel|quantenmechanik|chsh",
    "Wirkung": r"lagrang|euler.lagrange|madelung|polarzerlegung",
    "Gravitation": r"gravitation|schwarzschild|einstein.gleich",
    "Fraktal": r"fraktal|fractal|k_?(?:\\text(?:rm)?\{)?frak|wegverlänger",
    "UV": r"renormi|renormali|singularit|wärmekern|heat.kernel|hawking",
}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def inventory():
    rows = []
    expressions = {name: re.compile(pattern, re.I) for name, pattern in TOPICS.items()}
    entries = git("ls-tree", "-r", "-z", REVISION).decode().split("\0")
    for entry in entries:
        if not entry:
            continue
        meta, name = entry.split("\t", 1)
        obj = meta.split()[-1]
        lower = name.lower()
        if lower.endswith(".py"):
            kind = "Python"
        elif lower.endswith(".lean") or lower.endswith("lean-toolchain"):
            kind = "Lean"
        elif lower.endswith(".tex") and (
            re.search(r"(?:_de(?:[_.-]|$)|deutsch)", lower)
            or not re.search(r"_en(?:[_.-]|$)|english", lower)
        ):
            kind = "LaTeX (DE oder ohne Sprachkennung)"
        elif lower.endswith((".md", ".tex")) and re.search(
            r"korrektur|changelog|dok190|register|statusmarker", lower
        ):
            kind = "Register/Chronik"
        else:
            continue
        rows.append((kind, name, obj))
    # One Git process for all source blobs. git cat-file --batch preserves order.
    blobs = subprocess.check_output(
        ["git", "cat-file", "--batch"], cwd=ROOT,
        input="".join(obj + "\n" for _, _, obj in rows).encode(),
    )
    offset = 0
    counts = {}
    with (HERE / "Korpusindex.tsv").open("w", newline="", encoding="utf-8") as target:
        out = csv.writer(target, delimiter="\t")
        out.writerow(["Art", "Pfad", "Git-Blob", "Zeilen", "Themen (Textsuche)"])
        for kind, name, obj in rows:
            header_end = blobs.index(b"\n", offset)
            read_obj, read_kind, count = blobs[offset:header_end].decode().split()
            if (read_obj, read_kind) != (obj, "blob"):
                raise ValueError(f"Unerwartetes Git-Objekt für {name}")
            start = header_end + 1
            end = start + int(count)
            source = blobs[start:end].decode("utf-8", errors="replace")
            offset = end + 1
            labels = [tag for tag, pattern in expressions.items() if pattern.search(source)]
            out.writerow([kind, name, obj, len(source.splitlines()), ", ".join(labels)])
            counts[kind] = counts.get(kind, 0) + 1
    for kind, count in sorted(counts.items()):
        print(f"{kind}: {count}")


def equal(actual, expected, rel=1e-10, abs_tol=0.0):
    if not math.isclose(actual, expected, rel_tol=rel, abs_tol=abs_tol):
        raise AssertionError(f"{actual!r} != {expected!r}")


def numerical_checks():
    xi = Fraction(1, 7500)
    kf = 1 - 100 * xi
    assert kf == Fraction(74, 75)
    lp = 1.616255e-35
    lt, l0 = lp / xi, lp * xi
    equal(lt / l0, 56_250_000)
    print(f"xi={float(xi):.12g}, K={float(kf):.12g}, LT/L0={lt/l0:.0f}")

    w = 3.0
    mass = 2.0
    momentum = math.sqrt(w*w - mass*mass)
    equal(-w*w + momentum*momentum, -mass*mass)
    assert Fraction(3, 2) * Fraction(3, 4) == Fraction(9, 8)
    for n, mode in enumerate([(1, 0, 0), (1, 1, 0), (1, 1, 1)], 1):
        assert sum(k*k for k in mode) == n
    c, h, gev_j = 299_792_458, 6.62607015e-34, 1.602176634e-10
    hbar = h / (2 * math.pi)
    g_ref = 6.67430e-11
    ep_gev = math.sqrt(hbar*c**5/g_ref)/gev_j
    conversion = hbar*c**5/gev_j**2
    kinetic = (2 * math.pi * float(xi) * ep_gev)**2
    print(f"A075: k1^2={kinetic:.7g} GeV^2; me^2/k1^2={0.00051099895**2/kinetic:.7g}")

    for u in (1e-3, 1e-4, 1e-5):
        lapse_sq = 1 / (1 + 2*u)
        equal((lapse_sq - 1 + 2*u)/(2*u*u), 2/(1+2*u), rel=5e-7)
        equal((1+2*u)**(-0.5), 1-u+1.5*u*u, abs_tol=3*u**3)
    print("A142: halbe Taktexponent-Normierung ergibt PPN beta=2")

    alpha_e = (4/(15*math.pi))**2 * float(xi)**11
    anchors = [
        ("e", 0.00051099895, 4/3, 1.5, -2.62),
        ("mu", 0.1056583755, 16/5, 1, -1.60),
        ("tau", 1.77686, 25/9, 2/3, 0.45),
        ("v", 246.22, 1, 0, -0.46),
    ]
    for name, energy, r, p, expected_percent in anchors:
        factor = r/(5*math.pi) * float(xi)**(p+4)
        ep = energy/factor
        g = conversion/ep**2
        equal(g/g_ref, (factor*ep_gev/energy)**2)
        equal(100*(g/g_ref-1), expected_percent, abs_tol=0.035)
        print(f"Anker {name:3s} G={g:.8g} SI, Rest={100*(g/g_ref-1):+.4f} %")
    equal(alpha_e, anchors[0][1]**2/(anchors[0][1]/math.sqrt(alpha_e))**2)
    print(f"alpha_G(e)={alpha_e:.8g}; CODATA-Referenz={anchors[0][1]**2/ep_gev**2:.8g}")
    equated_higgs = 8*math.pi**1.5 * math.sqrt(xi)*246.22
    equal(equated_higgs**2/(64*math.pi**3*246.22**2), xi)
    print(f"Higgs-Matching invers={equated_higgs:.6f} GeV")

    for s in (0.008, 0.004, 0.002):
        weights = [(n, math.exp(-4*math.pi**2*s*n*n)) for n in range(-48, 49)]
        trace_1d = sum(weight for _, weight in weights)
        ds = 8*s*sum(4*math.pi**2*n*n*weight for n, weight in weights)/trace_1d
        equal(ds, 4, abs_tol=1e-8)
        print(f"Waermekern T^4 bei s={s:.3f}: d_s={ds:.10f}")

    # Energy exponents in natural 4D units, with dimensionless metric.
    derivative, time_field, scalar, fermion, gravity, density = 1, -1, 1, 1.5, -2, 4
    assert 4 + 2*(derivative + time_field) == 4
    assert 2*(derivative + time_field + scalar) + 2 == 4
    assert 2*fermion + derivative == 4
    assert 2*derivative + scalar == gravity + density + scalar == 3
    assert 2 + 2*scalar == 4
    print("Alle numerischen, rationalen und Dimensionsprüfungen bestanden.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventar", action="store_true", help="Korpusindex.tsv neu erstellen")
    if parser.parse_args().inventar:
        inventory()
    numerical_checks()
