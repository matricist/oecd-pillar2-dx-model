A Multi-Parented MNE Group is two or more Groups whose UPEs are joined by a Stapled Structure or a Dual-listed Arrangement (Articles 6.5 and 10.1). The model needs no separate calculation for it. This document states how the group is entered and how each formula that refers to the UPE reads when there are several.

# Input

Article 6.5.1(a) to (d) defines the group. It changes what is entered, and nothing in the formulas.

| Rule | Entered as |
| --- | --- |
| The Entities of each Group are members of one MNE Group (Article 6.5.1(a)) | One list of $N$ Entities and one pair of matrices $\mathbf{X}_0$, $\mathbf{C}_0$ |
| An Entity consolidated line by line by the combined group, or whose Controlling Interests are held by its Entities, is a CE (Article 6.5.1(b)) | $\mathbf{ce}$. An Entity that the UPEs hold 50% each is a CE, not a JV (Commentary on Article 6.5 ¶102), so it is not in $\mathbf{eqt}$ |
| The Consolidated Financial Statements are those of the Stapled Structure or Dual-listed Arrangement (Article 6.5.1(c)) | The amounts of each Entity |
| The UPEs of the Groups are the UPEs of the Multi-Parented MNE Group (Article 6.5.1(d)) | $\mathbf{group\text{-}upe}$ marks each of them |

Each UPE has no controller. An Entity whose Controlling Interests the UPEs hold only together is entered in $\mathbf{C}_0$ under one of the UPEs that holds an interest in it; which one makes no difference to any result.

**Effective Tax Rate.** The [ETR Calculation Group](<Group.md#etr-calculation-group>) of a jurisdiction is built from the one list of Entities, so the Entities of both Groups in a jurisdiction are blended. This is what Article 6.5.1(a) requires, and it follows from the input alone.

# References to the UPE

Article 6.5.1(d) reads every reference to the UPE as a reference to the UPEs. Each formula below already takes $\mathbf{group\text{-}upe}$ as a vector, and the interests of the UPEs add up.

| Rule | Formula | With several UPEs |
| --- | --- | --- |
| JV: the UPE holds at least 50% | $\mathbf{upe\text{-}ownership}:=\mathbf{Y}^{T}\times\mathbf{group\text{-}upe}$ in [Subgroups](<Subgroups.md#jv-groups>) | The UPEs together hold at least 50% |
| MOCE: the UPE holds 30% or less | $\mathbf{Ref}$ and $\mathbf{ref\text{-}ownership}$ in [Subgroups](<Subgroups.md#minority-owned-subgroups>) | The UPEs together hold 30% or less |
| MNE Group's Allocable Share of an Investment Entity | $\boldsymbol{\alpha}$ in [Ownership Interest](<Ownership Interest.md#mne-groups-allocable-share>) | The share the UPEs hold together |
| POPE: more than 20% held outside the group | $\mathbf{external}$ in [Taxing Rights](<Taxing Rights.md#identification-of-parent-entities>) | What neither UPE holds |
| Top-down rule, Article 2.1.3(a) | $\mathbf{Gap}$ in [Taxing Rights](<Taxing Rights.md#iir-payability>) | Every UPE that holds an interest in the Intermediate Parent Entity must be charged under a Qualified IIR |
| Allocable Share of each Parent Entity | $\mathbf{Net\text{-}iir}$ in [IIR](IIR.md) | Each UPE has its own row; an arrangement to share profits between the UPEs changes nothing (Commentary on Article 6.5 ¶108) |
| UTPR, Article 2.5.2 | $\mathbf{Residual}$ in [UTPR](<UTPR.md#upe-residual>) | The UTPR applies to an Entity if any UPE holds an interest in it that no Qualified IIR charges |
| A Flow-through Entity that is the UPE is located where it was created | $\mathbf{s}_0$ in [Location](<Location.md#location-state>) | Each UPE |

**Basis.** The Commentary states the combined reading for the POPE test (¶105–106) and gives the two cases behind $\mathbf{Gap}$ (¶107). For the JV test, the MOCE test, the Allocable Share and the UTPR it says only that references to the UPE are references to the UPEs (¶104). Adding the interests of the UPEs is the reading taken here, because the combined group is one MNE Group whose top is the UPEs together.

# Checked

- The examples of the Commentary on Article 6.5 ¶106 and ¶107 agree with the model, see [Published Examples](<Published Examples.md>).
- A quarter of the random groups of [verify.py](verify.py) have two UPEs. Every identity it checks holds for them.
- In 3,000 random groups with an Entity held by both UPEs, entering that Entity under one UPE or the other gave the same payability, the same Inclusion Ratios and the same UTPR ratios.

# Not Covered

- The safe harbours of the UPE jurisdiction in [UTPR](<UTPR.md#exclusions>) where the UPEs are located in different jurisdictions: $\mathit{utpr\text{-}sh}$ is one value for the group.
- Filing by several UPEs (Article 6.5.1(g)).
