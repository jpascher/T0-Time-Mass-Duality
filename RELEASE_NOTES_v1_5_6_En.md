# Release Notes — v1.5.6 (31 December 2026)

**DOI:** all versions [DOI 10.5281/zenodo.17390357](https://doi.org/10.5281/zenodo.17390357) — supersedes v1.5.5 ([DOI 10.5281/zenodo.25721710](https://doi.org/10.5281/zenodo.25721710))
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

v1.5.6 brings documents 431 to 435, larger additions on the strong force (Docs. 421, 422, 428,
429) and on quark mixing (Doc. 412), Lean proofs for almost all documents since 421, and the
rebuilt collected edition. ξ and T̃·m = 1 are unchanged. The status markers show which statement
is proven, computed, posited or open.

## Pure FFGFT: from T̃·m = 1 alone (Doc. 431)

An experiment beside the corpus, built only from T̃·m = 1 and the digits 0, +1, −1 [SETZUNG], with
no measured values as input. With four beats, 74 of 75 places remain, and seen from outside
7500 = 1/ξ points generally look alike [B]. That these numbers mean the same as in the corpus is a
reading [S]; the target was known while counting. Mass values do not arise inside [B].

## The particle zoo and its empty places (Docs. 432, 434)

With four digits there are 23 closed rounds of eight kinds; four can stand free, four only occur
bound, and each comes in three copies [B]. With a posited formula for the charge [SETZUNG], three
kinds match neutrinos, charged leptons and quarks. The third-integer charges are therefore not a
prediction; but it follows from them that the proton cannot decay [B]. Of the 36 empty places, only
one can stand in the vacuum [B].

## The field of the torus and handedness (Doc. 433, also 424, 427)

A common field on the inner torus [SETZUNG] gives each kind exactly one massless state in each of
the three waves [B]. All three generations would then have the same handedness. Why the left comes
as a pair and the right singly is not explained by the field. Doc. 424 reads the Higgs particle as
a separate oscillation of the common scale of the internal times [S].

## The proton (Docs. 422, 435)

Two routes now lead to the proton mass: the rule with the leptons gives 941.55 MeV [SETZUNG], [K],
and the strong force gives 964 ± 26 MeV [K]; the measured value is 938.27 MeV. Baryons are heavier
per quark than mesons because three quarks move at once; a mass of the gluon itself is not needed
for this [K]. The simple picture of three circulating waves fails for the neutron, where it gives
the wrong sign [X].

Doc. 435 asks whether heavier relatives of the proton are oscillations of its three strands. Simple
breathing would lie at 1270 MeV [B], [K]. Five strands lie at 1376 MeV without a free number, the
measured state N(1440) at 1360 to 1380 MeV [K]. The widths are not explained by this.

## The mass gap (Docs. 421, 425, 428, 429)

With massive quarks, a minimum mass is proven for states such as the pion and the proton [B], under
the stated assumptions about the lattice [SETZUNG]; it is 1 to 2 MeV, far below the measured
masses. For the pure gluon field the mass gap remains unproven, and the Millennium Problem is not
solved. The missing theorem is now named precisely: it sits almost entirely in a single step of the
triality, from 0.54 to 0.93 fm [K]. At strong coupling the condition is proven up to 6/g² = 1.50
[B]. New is the comparison with the magnet: the colour field behaves as in an inverted
superconductor, whose penetration depth does not come out [X].

## Quarks and neutrinos: mixing and CP phase (Docs. 340, 372, 411, 412, 423)

If something treats two of the three waves alike, |V_ub| = 0.00373 follows, measured
0.00376 ± 0.00009 [K]. Two shifted contributions [SETZUNG] give a CP phase of 64.6°, measured
65.7° ± 1.5° [K]. With a free choice of signs, chance would match either as well in 5 to 8 % of
cases. For the neutrinos, two global analyses are compared that disagree on the angle θ₂₃.

## Verification

About 1060 new theorems are proven in Lean 4, without open gaps and without axioms of our own [L].
In 54 older documents and 29 of the A-series, [L] now marks every proven passage. Lean does not
check posits, simulations or comparisons with measurements; the Python scripts under `2/python/`
cover those.

## Books

Part 9 of the collected edition now contains Docs. 396 to 435. Docs. 045, 186 and 254 have been
added to Parts 1 and 5. Parts 1, 3, 5, 7, 8 and 9 are as of 31 December (eBook, paperback,
hardcover, De/En).

## Withdrawn or corrected

- Doc. 340: that 11 = 13 − 2 counts moved elements is wrong; the masses are not affected.
- Doc. 011: the prefactor in the mass ratio of electron and muon is 5/12; the old derivation missed
  it by a factor of 1.44.
- Doc. 421: E = pc holds for a single gluon only at distances far below 0.3 fm.
- Doc. 426: Theorem 7 holds with sharper bounds; the earlier proof was not sufficient for A.

## What has not changed

ξ and T̃·m = 1 are unchanged. H₀ is not derived from ξ (P20, P39).
