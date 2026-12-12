# Release Notes — v1.5.3 (8 December 2026)

**DOI:** [10.5281/zenodo.24984823](https://doi.org/10.5281/zenodo.24984823) — supersedes v1.5.2 ([DOI 10.5281/zenodo.24561587](https://doi.org/10.5281/zenodo.24561587))
Running corrections: **[2/pdf/190_T0_Korrekturen_En.pdf](2/pdf/190_T0_Korrekturen_En.pdf)**
Changelog (German): **[001_FFGFT_Changelog_De.md](001_FFGFT_Changelog_De.md)**
Summary of the corpus: **[2/pdf/384_FFGFT_Kurzfassung_En.pdf](2/pdf/384_FFGFT_Kurzfassung_En.pdf)** (also as [HTML](2/html/384_FFGFT_Kurzfassung_En.html))

**FFGFT — Fundamental Fractal Geometric Field Theory** is first of all a ratio-based
theory. In natural units (Heaviside-Lorentz, ħ = c = ε₀ = 1) with α = 1 there is a single
dimensionless parameter **ξ = 4/30000** on a compact 4D torus T⁴/ℤ₃; the fundamental
relation is **T̃·m = 1** — intrinsic time and mass are inversely coupled. Only the
translation into SI needs a measured value as an anchor.

**Author:** Johann Pascher · ORCID 0009-0000-6518-4064

---

## Overview

v1.5.3 brings three new documents (Docs. 399, 400, 401), seven entries in the correction
register (R165–R171) and ten new Lean modules. Two lines shape this release: the
handedness of the fermions is now fixed through the action of ℤ₃ on the carrier and
checked formally, and the quantum computing sector has been recomputed, corrected and
extended by a detailed account of the deterministic single run. ξ and T̃·m = 1 are
unchanged. All Lean proofs pass in the GitHub Action.

---

## New documents

**Doc. 399 — Chord spaces as orbifolds and the orbifold T⁴/Z₃.** Music theory describes
chords as orbifolds. Triads modulo transposition form a hexagonal torus with three fixed
points; two such tori give, equivariantly, the same orbifold as T⁴/Z₃ from D4, with a
different metric [B]. The augmented triad is a fixed point only when the number of steps
is divisible by 3; in just intonation the diesis 128/125 is missing. This is the audible
counterpart of Doc. 358: exact ℤ₃ symmetry and just intonation exclude each other [B].

**Doc. 400 — Hypercharge from anomaly freedom.** From the representation content of the
carrier, the freedom from gauge anomalies and the neutrality of the neutrino states it
follows that Y = −1 for the lepton doublet and Y = −2 for the right-handed charged lepton
[B]. The fourth winding number is n₄ = 3Y and carries the colour class modulo 3; the
Higgs doublet obtains Y = +1 [B]. This closes the open bridge R146 (R168).

**Doc. 401 — Deterministic single run and quantum computing.** Starting from the
measurement rule A = sgn(z − λ) of Doc. 230, the document shows that computation through
the gates needs no averaging and that algorithms with a sharp outcome deliver their answer
in one run; for Bernstein–Vazirani this is proved in Lean. Photonically, n separate
interferometers suffice. Locally superposed phases reach at most S = 2, coupled ones 2√2.
The coupling rule (the first pole transition fixes the joint configuration) yields exactly
the quantum statistics for any number of qubits [L]/[B]; the joint configuration needs no
carrier of its own, because the translation between T⁴ and Hilbert space is bijective
(Doc. 270) [B]. Compared with the probabilistic interpretation the predictions do not
change; the Born rule corresponds to the uniform distribution of the apparatus position.
The interpretation alone saves neither error correction nor repetitions. Natural error
suppression comes from locking into degenerate minima with a growing energy barrier, which
only a four-dimensional carrier provides; on T⁴/Z₃ there are four such protected sectors
[K]. Whether laboratory qubits inherit this energetics is open [S].

## Correction register R165–R171

R165 extends the classification of the Higgs mass by the Higgs path via ξ [K]. R166
cleans up the list of bridges: muon lifetime and the falling lepton residues are closed,
gravitation is made more precise. R167 records the number 100 in K_frak = 1 − 100ξ
(equivalently the exponent 36) as a motivated postulate [SETZUNG]. R168 closes the
hypercharge of the charged leptons with Doc. 400 [B]. R169 and R170 concern chirality:
R169 aligns the status in Docs. 345 and 354–357 with Doc. 349, and R170 records the new
Theorem F in Doc. 349, by which ℤ₃ acts isoclinically and trivially on exactly one
chirality; which one is fixed by the orientation of the carrier [L]. R171 corrects the
quantum computing sector in Docs. 147, 074 and A165: the earlier T0 Hadamard was not
invertible and is replaced by the Bloch rotation, the readout follows the rule of
Doc. 230, and the field normalization of Doc. 074 is inadmissible for Bell tests [L].

Doc. 147 also carries a note on the claimed suppression of decoherence: the ξ damping is
a contraction channel and adds noise instead of suppressing it; the mechanism of natural
suppression is described in Doc. 401.

## New Lean modules

The helper module `Bruch.lean` provides exact fraction arithmetic in the proof kernel.
Building on it, `Dok338.lean`, `Dok317.lean`, `Dok158.lean`, `Dok348.lean` and
`Dok346.lean` secure the core identity 43200 and ξ = 4/30000, the winding numbers of the
leptons, the exponent ladder with q = 2/3, the trace bilinear form in GF(27), and the
arithmetic in ℤ₁₃ including the impossibility proof of Doc. 347. `Z3Chiralitaet.lean`,
`Chiralitaet3.lean` and `Chiralitaet4.lean` check the action of ℤ₃ on spinors, the
hypercharges of the 16-component spinor and the reading of T⁴ (lattice preservation,
Hodge data, anomalies). `Quantenrechner.lean` recomputes the quantum computing sector of
Docs. 147, 175, 074 and 401, including the coupling rule on the singlet. What each module
proves and what it does not is described in `2/lean/README.md`.

## Book "Quantum Mechanics is Deterministic"

Chapters 8 and 9 are adapted to the corrected T0 Hadamard, the photonic reading with n
interferometers and the coupling rule; the legend now also lists [L].

## What has not changed

ξ and T̃·m = 1 are unchanged. The corrections in the quantum computing sector concern
presentation and readout, not any prediction from ξ; the characteristic ξ deviation of
the CHSH quantity remains unresolvable with present-day hardware.
