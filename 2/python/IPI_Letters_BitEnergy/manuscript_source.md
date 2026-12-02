---
title: "The Energy of a Bit Depends on the Scale of Its Carrier: Landauer's Bound, the Mass–Energy–Information Principle and Horizon Temperatures as Evaluations of One Relation"
---

**Johann Pascher**

Information Physics Institute, Gosport, Hampshire, UK

E-mail: johann.pascher@gmail.com · ORCID: 0009-0000-6518-4064

**Abstract**

Landauer's principle assigns to the erasure of one bit a minimum dissipated heat proportional to the temperature of the surrounding bath, and the mass–energy–information equivalence principle turns this energy into a mass carried by stored information. Both rest on one energy per bit, fixed by a temperature. This article argues that the temperature hides a choice of length scale, and that the energy of a bit is better written as the energy of one distinguishable state on a carrier of a given size: the reduced Planck constant times the speed of light, divided by that size.

Three results support this reading. First, every thermal energy per bit corresponds to exactly one carrier length, which at room temperature is about eleven micrometres and for the cosmic background radiation about one millimetre; Landauer's bound is the special case in which the carrier length equals this thermal length. Second, the three classical horizon temperatures, of Hawking for black holes, of Unruh for accelerated observers and of Gibbons and Hawking for de Sitter space, all take exactly this form, each with a carrier length of two pi times the characteristic length of the horizon. No temperature has to be posited for them; it follows from a length. Third, any quantity built on a fixed energy per bit, such as a count of bits up to a threshold, changes linearly with the chosen scale and therefore carries no universal meaning until the scale is stated.

For the mass of stored information the two readings give a sharp difference that can be tested in principle. If the mass per bit follows the bath temperature, it changes by a factor of 3.9 between room temperature and the temperature of liquid nitrogen. If it follows the carrier size, it does not change at all for the same storage medium. The absolute masses involved lie far below what present balances can resolve, so the test is stated as a criterion, not as an experiment ready to run.

The article separates three levels that are often merged: counting a distinction, which needs no energy and no scale; the energy of a distinguishable state on a carrier, which depends on its size; and the heat dissipated when a distinction is erased into a bath, which is Landauer's bound. The principle that information is physical is kept; what is refined is the claim that its energy is universal.

**Keywords:** Landauer Principle; Mass–Energy–Information Equivalence; Bit Energy; Hawking Temperature; Unruh Effect; Information Physics

# Introduction

Landauer showed that erasing one bit in contact with a bath of temperature T dissipates at least k~B~T ln 2 of heat [1], a bound confirmed experimentally with a colloidal particle in a double-well potential [2]. Vopson proposed that this energy is not only dissipated but stored, so that one bit of information at temperature T carries the mass k~B~T ln 2/c^2^ [3], and described an experimental protocol to test the idea [4]. These proposals have made the question of what a bit physically is into a quantitative one.

Both statements use one energy per bit and fix it through a temperature. A temperature, however, is not a property of a bit. Landauer's bound concerns the heat that leaves a system when a distinction is destroyed in contact with a particular bath. It says nothing about the energy that a distinction costs while it exists, and the same bit can be erased into baths at very different temperatures. This article proposes to write the energy of a bit instead as a property of its carrier, and shows that this reading reproduces Landauer's value as a special case, contains the classical horizon temperatures exactly, and leads to a testable difference for the mass of stored information.

The relation arose within a broader geometric framework of the author, where a bit is identified with a topological winding quantum and its energy with the scale of the winding [5]. That framework is not needed below. Sections 2 to 5 rely only on standard physics, and every number is reproduced by the check script described under Data Availability.

# Three levels of a bit

It helps to separate three statements that are often run together.

*Counting.* A bit is one yes-or-no distinction. As a count it is dimensionless and needs neither energy nor length; two distinguishable states are two states at any scale.

*Carrier energy.* A distinction becomes physical only on a carrier: a spin, a charge in a cell, a photon in a cavity, a domain on a disk. A state confined to a region of size L has, by the uncertainty relation, momentum of order ħ/L and hence an energy scale

$$E_{\mathrm{bit}}(L)=\frac{\hbar c}{L}.$$

The prefactor is a convention for what counts as the size of the carrier; the dependence on L is not. The same relation sets the energy of a photon of wavelength 2πL and the Compton energy of a particle of reduced Compton wavelength L.

*Erasure heat.* When a distinction is destroyed in contact with a bath of temperature T, at least k~B~T ln 2 of heat is released into the bath [1]. This is a statement about the bath and about irreversibility, not about the carrier.

The first level is universal, the second depends on the carrier's size, and the third depends on the bath. Treating the third as if it were the second is what makes a bit's energy look universal at a given temperature.

# Landauer's bound as a special case

Equating the carrier energy with the erasure heat defines one length for each temperature,

$$L_T=\frac{\hbar c}{k_B T\ln 2}.$$

At this length the two readings agree exactly. Table 1 gives the values.

**Table 1.** Carrier length at which the carrier energy of a bit equals Landauer's bound.

| Temperature | L~T~ |
|---|---|
| Cosmic background radiation, 2.7255 K | 1.21 mm |
| Liquid helium, 4.2 K | 0.79 mm |
| Liquid nitrogen, 77 K | 42.9 μm |
| Room temperature, 300 K | 11.0 μm |
| 1000 K | 3.30 μm |

Landauer's value is thus the carrier energy of a bit whose carrier has the size of a thermal photon's wavelength divided by 2π ln 2. For any carrier smaller than L~T~, which includes every modern storage element, the carrier energy is larger than the erasure bound; for a carrier of 10 nm at room temperature it is about a thousand times larger. Landauer's bound remains a valid lower limit on dissipated heat; it does not fix the energy of the bit.

# Horizon temperatures without a posited temperature

The classical horizon temperatures provide a test of whether a length rather than a temperature is the primary quantity. For a black hole of mass M and Schwarzschild radius r~s~ = 2GM/c^2^, Hawking's temperature [6] can be written exactly as

$$k_B T_H=\frac{\hbar c^{3}}{8\pi G M}=\frac{\hbar c}{4\pi r_s}.$$

For an observer with proper acceleration a, the Unruh temperature [7] is

$$k_B T_U=\frac{\hbar a}{2\pi c}=\frac{\hbar c}{2\pi c^{2}/a},$$

and for de Sitter space with Hubble rate H, the Gibbons–Hawking temperature [8] is

$$k_B T_{GH}=\frac{\hbar H}{2\pi}=\frac{\hbar c}{2\pi c/H}.$$

All three have the form of a carrier energy with L equal to 2π times the characteristic length of the horizon: the Schwarzschild radius times two, the acceleration length c^2^/a, and the Hubble length c/H. The factor 2π is the periodicity in imaginary time that defines these temperatures. The identities are exact and verified symbolically by the check script. For a black hole of one solar mass the carrier length is 3.71 × 10^4^ m and the temperature 6.17 × 10^−8^ K.

In these three cases the temperature is a consequence of a length. Nothing has to be posited about a bath; the horizon itself supplies the carrier. This is the situation that the relation of Section 2 describes in general.

# Consequences for the mass of information

The mass–energy–information principle assigns to a stored bit the mass k~B~T ln 2/c^2^ [3], which at 300 K is 3.19 × 10^−38^ kg. Read through the carrier energy, the mass of a stored bit would instead be

$$m_{\mathrm{bit}}(L)=\frac{\hbar}{cL},$$

which equals Vopson's value exactly at L = L~T~ and is 3.5 × 10^−35^ kg for a carrier of 10 nm.

The absolute values cannot yet be tested: even a large drive full of data would change its mass by an amount far below the resolution of any balance. The difference between the two readings, however, does not depend on the absolute scale. Under the temperature reading, the mass of the same stored data changes in proportion to the temperature at which it is held: between 300 K and 77 K by a factor of 3.90. Under the carrier reading it does not change, because the geometry of the storage medium does not change. Any future measurement that reaches the required sensitivity can therefore decide between the two by comparing one medium at two temperatures, without needing to know the prefactor of either relation.

A second consequence concerns quantities built on a fixed energy per bit. If the bit energy is fixed at the value belonging to one temperature, every count derived from it (for example the number of bits that fit into a given mass or energy before a threshold is reached) becomes a linear function of the carrier length once the length is allowed to vary. Such a count has a definite value only for a stated carrier scale. A number of this kind presented as universal is, on this reading, the value at one particular scale.

# Discussion

The proposal does not contradict Landauer's principle, which remains a correct lower bound on dissipated heat, nor the claim that information is physical. It changes the answer to one question: what sets the energy of a bit. On the reading presented here it is the size of the carrier, not the temperature of a bath, and the two coincide only at the thermal length L~T~.

Three points remain open and are stated as such. The prefactor of the carrier energy depends on how the size of a carrier is defined; only its scaling is fixed. Whether a stored classical bit in a real device carries an energy of this kind, rather than only the energy differences set by its potential barriers, is not settled by the argument and is exactly what the temperature test of Section 5 would decide. And the identification of the relevant length for a given device, whether a domain size, a cell size or a spacing, needs a model of that device.

The horizon temperatures show that, where a natural carrier exists, the length-based reading is not an approximation but exact. This suggests treating a bit's energy the way a resolution is treated in measurement: a distinction always has a price, and the price is set by the scale at which the distinction is made.

# Conclusions

The energy of a bit can be written as ħc/L for a carrier of size L. Landauer's bound k~B~T ln 2 is the special case at the thermal length ħc/(k~B~T ln 2), which is 11.0 μm at room temperature. The Hawking, Unruh and Gibbons–Hawking temperatures have exactly this form, with the carrier length equal to 2π times the horizon's characteristic length. For the mass of stored information the two readings differ in a way that a measurement at two temperatures could decide: a change by a factor of 3.90 between 300 K and 77 K under the temperature reading, none under the carrier reading. Counting a bit needs no scale; giving it an energy does.

# Data Availability {.unnumbered}

All numbers in this article are reproduced by the script check_bit_energy_scale.py (Python with SymPy), which verifies the three horizon identities symbolically and computes the thermal lengths, bit masses and the temperature-scaling ratio. The script is available in the public repository github.com/jpascher/T0-Time-Mass-Duality (folder 2/python/IPI_Letters_BitEnergy); the underlying documents of the author's framework are archived on Zenodo [5].

# Acknowledgments and Use of Artificial Intelligence {.unnumbered}

The relation, the results and their interpretation are the author's and are documented in his earlier archived work [5]. An AI language model (Claude, Anthropic) was used to check computations and to help draft the English text of this manuscript from the author's documents; the text was revised by the author, who takes full responsibility for its content. No figures or data were generated by artificial intelligence; all numbers come from the deterministic script described above.

# References {.unnumbered}

[1] R. Landauer, "Irreversibility and heat generation in the computing process," *IBM Journal of Research and Development*, **5**(3), 183–191, 1961. DOI: 10.1147/rd.53.0183.

[2] A. Bérut, A. Arakelyan, A. Petrosyan, S. Ciliberto, R. Dillenschneider and E. Lutz, "Experimental verification of Landauer's principle linking information and thermodynamics," *Nature*, **483**, 187–189, 2012. DOI: 10.1038/nature10872.

[3] M. M. Vopson, "The mass-energy-information equivalence principle," *AIP Advances*, **9**(9), 095206, 2019. DOI: 10.1063/1.5123794.

[4] M. M. Vopson, "Experimental protocol for testing the mass–energy–information equivalence principle," *AIP Advances*, **12**(3), 035311, 2022. DOI: 10.1063/5.0087175.

[5] J. Pascher, 2026, "FFGFT — Fundamental Fractal Geometric Field Theory: collected documents and check scripts," *Zenodo*, https://doi.org/10.5281/zenodo.23284465, accessed 2 December 2026.

[6] S. W. Hawking, "Particle creation by black holes," *Communications in Mathematical Physics*, **43**(3), 199–220, 1975. DOI: 10.1007/BF02345020.

[7] W. G. Unruh, "Notes on black-hole evaporation," *Physical Review D*, **14**(4), 870–892, 1976. DOI: 10.1103/PhysRevD.14.870.

[8] G. W. Gibbons and S. W. Hawking, "Cosmological event horizons, thermodynamics, and particle creation," *Physical Review D*, **15**(10), 2738–2751, 1977. DOI: 10.1103/PhysRevD.15.2738.
