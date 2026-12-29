# Release Notes — v1.5.5 (28 December 2026)

**DOI:** [DOI 10.5281/zenodo.25721710](https://doi.org/10.5281/zenodo.25721710) — supersedes v1.5.4 ([DOI 10.5281/zenodo.25137925](https://doi.org/10.5281/zenodo.25137925))
Running corrections: **[2/pdf/190_T0_Korrekturen_En.pdf](2/pdf/190_T0_Korrekturen_En.pdf)**
Changelog (German): **[001_FFGFT_Changelog_De.md](001_FFGFT_Changelog_De.md)**
Summary of the corpus: **[2/pdf/384_FFGFT_Kurzfassung_En.pdf](2/pdf/384_FFGFT_Kurzfassung_En.pdf)** (also as [HTML](2/html/384_FFGFT_Kurzfassung_En.html))

**FFGFT — Fundamental Fractal Geometric Field Theory** is first of all a ratio-based
theory. In natural units (ħ = c = ε₀ = 1) with geometrically normalised charge
e_geo = √(4π), i.e. α_geo = 1, there is a single dimensionless parameter
**ξ = 4/30000** on a compact 4D torus T⁴/ℤ₃; the fundamental relation is **T̃·m = 1** —
intrinsic time and mass are inversely coupled. Only the translation into SI needs a
measured value as an anchor.

**Author:** Johann Pascher · ORCID 0009-0000-6518-4064

---

## Overview

v1.5.5 brings documents 404 to 430, the rewritten Doc. 045, register entries R179 to R216
and the ninth volume of the collected edition. The main topics are the cosmic course of the
masses, dark matter as the cycle charge, the triality of the carrier, the Higgs field, the
strong force and measurement. ξ and T̃·m = 1 are unchanged. The status markers show which
statement is proven, computed, posited or open.

## The universe: course of the masses, cycle charge and common action (Docs. 404, 405, 408, 409, 414–420, 430)

In a closed space at rest the masses grow. If the law treats mass and time alike, matter and
light each have a mirror image [SETZUNG]; dark energy is the name for these terms. The course
fits the background radiation, DESI and supernovae better than the Λ model, with the same
number of free parameters [K]; weak lensing reduces the margin (Doc. 419). Dark matter is the
conserved quantity of the time cycle, the cycle charge [SETZUNG], not a particle. On this
basis the peaks of the background radiation, galaxies and the Bullet Cluster including its
gas are computed [K]; the gas comes out too cold, for a reason that is open [S].

Doc. 430 brings Gauss's law, its time part, the cycle charge and gravitational waves into one
action [B]. As mathematics it is that of Einstein and Hilbert with a field of modulus and
phase [E]. That the same amount drives the course and holds galaxies together is therefore a
consequence. The mirror images do not follow from it and their carrier is open; nine
candidates have been tested and ruled out.

## Black holes (Docs. 412, 413)

The braking function of the collapse follows from the smallest time T₀ = ξ·t_P [B], given the
posit that the rate counts only through its phase per step. This yields a smallest mass with a
horizon and a lifetime. Primordial black holes below 2.5·10²⁰ kg would have vanished by
today [K]; a single find would refute this.

## Triality, generations and neutrinos (Docs. 406, 407, 410, 411, 423)

From the D₄ lattice with the ℤ₃ action, exactly su(3) remains under triality [B]. The nine
fixed points carry three copies of the colour triplet [B]; that these are the three
generations is posited. A mass operator built from the shifts has the Koide form [B].
Doc. 423 settles on which orbit the neutrinos sit.

## Higgs field (Docs. 424, 427, also 133, 354, 385)

If even one quark or charged lepton has a mass, the vacuum must single out a direction; this
direction is the Higgs field [B], given the posit on left- and right-handed states. Doc. 385
states the Higgs route to ξ in full SI form: ξ_Higgs = 1.30·10⁻⁴, with a remainder of about
2.3 % to 4/30000.

## Strong force (Docs. 421, 422, 425, 428, 429)

The mass gap is reduced to an inequality in a single box [B], for the lattice field [SETZUNG].
Whether it holds remains open; the Millennium Problem is not solved by this. Doc. 422 derives
relations for quarks and the proton from the triality, and Doc. 429 reads colour as a phase:
three thirds make one closed turn.

## Measurement (Doc. 426)

|ψ|² results exactly when every inner state of the measuring device occurs equally often [B].
Entangled particles have their own devices and one shared table of shares. Why every state
occurs equally often is open [S].

## Verification

For Docs. 408 to 419, 149 theorems are proven in Lean 4, without open gaps and without axioms
of our own [L]; further modules accompany the re-reading of the corpus (R180–R186). Lean does
not check posits, simulations or comparisons with measurements; the Python scripts under
`2/python/` cover those.

## Books and web pages

Part 9 of the collected edition contains Docs. 396 to 430 (eBook, paperback, hardcover,
De/En). The other volumes, the individual books and the A-series complete book are updated and
typeset again, and all individual documents are checked for page breaks and language. Part 6,
Part 8 and "Dark Matter" do not yet contain the last small changes from Docs. 277, 384 and 404.
The web pages and the summary are at R216.

## Withdrawn or corrected

- The force law a = √(a_N² + a_N·a₀) is excluded as a law of nature of its own by the orbit of
  Saturn [X] (Doc. 414).
- The Friedmann equation in an early version of Docs. 408 and 409 does not follow in the closed
  space [X] (Doc. 415).
- The fixed term g in the course of the masses is not a free initial condition (Doc. 430, R216).

## What has not changed

ξ and T̃·m = 1 are unchanged. H₀ is not derived from ξ (P20, P39).
