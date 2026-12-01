# Inputs

All inputs are for the same $N$ Entities, the same $M$ jurisdictions, and the same [effective period](<Ownership Interest.md#effective-periods>).

| Symbol | Type | Meaning |
| --- | --- | --- |
| $\mathbf{Y}$ | $[0,1]^{N\times N}$ | Direct and indirect Ownership Interest within the group, $\mathbf{Y}^{\mathrm{group}}$ of [Ownership Interest](<Ownership Interest.md#group-ownership-graph>) |
| $\mathbf{C}$ | $\{0,1\}^{N\times N}$ | Direct and indirect Controlling Interest matrix, from [Ownership Interest](<Ownership Interest.md#model-matrices>) |
| $\mathbf{jv},\mathbf{jvsub}$ | $\{0,1\}^{N\times1}$ | Top-level JVs and JV Subsidiaries, from [Subgroups](<Subgroups.md#jv-groups>) |
| $\mathbf{X}_0^{\mathrm{profit}}$ | $[0,1]^{N\times N}$ | [Direct Profit Ownership Interest matrix](<Ownership Interest.md#direct-ownership-matrix>) |
| $\mathbf{group\text{-}upe},\mathbf{ce},\mathbf{ee},\mathbf{pe},\mathbf{ie}$ | $\{0,1\}^{N\times1}$ | The group's UPEs, CEs, Excluded Entities, PEs, and Investment Entities |
| $\mathbf{Entt\text{-}jur}$ | $\{0,1\}^{N\times M}$ | Entity-to-jurisdiction matrix, from [Location](<Location.md#fixed-point>); the row of a Stateless Entity is all `False`. [Location](<Location.md#required-to-apply-an-iir>) also evaluates this document once with every Flow-through Entity at its jurisdiction of creation |
| $\mathbf{iir\text{-}impl}$ | $\{0,1\}^{M\times1}$ | The jurisdiction has implemented an IIR |
| $\mathbf{qiir\text{-}impl}$ | $\{0,1\}^{M\times1}$ | Its IIR has qualified status |
| $\mathbf{dom\text{-}iir\text{-}impl}$ | $\{0,1\}^{M\times1}$ | Its IIR also applies to low-taxed Entities in the jurisdiction itself |
| $\mathbf{self\text{-}iir\text{-}impl}$ | $\{0,1\}^{M\times1}$ | Its domestic IIR lets a Parent Entity pay its own Top-up Tax |

$f$ is the [Ownership Interest method](<Ownership Interest.md#direct-method>). $\operatorname{diag}(\mathbf{v})$ is the diagonal matrix of a vector, so that $\operatorname{diag}(\mathbf{v})\times\mathbf{A}$ keeps the rows of $\mathbf{A}$ at which $\mathbf{v}$ is `True` and $\mathbf{A}\times\operatorname{diag}(\mathbf{v})$ keeps the columns. Comparisons and logical operations are element-wise. A product of Boolean matrices or vectors is taken over the Boolean semiring, $\lor$ in place of $+$ and $\land$ in place of $\times$, so an entry is `True` where some term is. In a product with a real matrix, Boolean entries are 1 or 0.

# Validation

$$
\mathbf{self\text{-}iir\text{-}impl}\le\mathbf{dom\text{-}iir\text{-}impl}\le\mathbf{iir\text{-}impl},\qquad
\mathbf{qiir\text{-}impl}\le\mathbf{iir\text{-}impl}
$$

# Identification of Parent Entities

$$
\begin{aligned}
\mathbf{upe}&:=\mathbf{group\text{-}upe}\land\neg\mathbf{ee}\\
\mathbf{Own}&:=(\mathbf{Y}>0)\land\neg\mathbf{I}_N\\
\mathbf{parent}&:=\mathbf{ce}\land(\mathbf{Own}\times\mathbf{ce})\\
&\quad\land\neg(\mathbf{upe}\lor\mathbf{pe}\lor\mathbf{ie}\lor\mathbf{ee}\lor\mathbf{jv}\lor\mathbf{jvsub})\\
\mathbf{Y}^{\mathrm{profit,ce}}&:=f\left(\operatorname{diag}(\mathbf{ce})\times\mathbf{X}_0^{\mathrm{profit}}\times\operatorname{diag}(\mathbf{ce})\right)\\
\mathbf{external}&:=\mathbf{1}_N-(\mathbf{Y}^{\mathrm{profit,ce}})^{T}\times\mathbf{upe}\\
\mathbf{pope}&:=\mathbf{parent}\land(\mathbf{external}>0.2)\\
\mathbf{ipe}&:=\mathbf{parent}\land\neg\mathbf{pope}
\end{aligned}
$$

- $\mathbf{Own}$ marks the Entities in which each Entity holds a direct or indirect Ownership Interest within the group: paths run through CEs and Excluded Entities, and through a JV Group only to its own members. A CE that reaches another CE only through a JV is not a Parent Entity.
- $\mathbf{parent}$ identifies the CEs that own another CE and can therefore be a POPE or an IPE.
- $\mathbf{external}$ is the share of each Entity's profits not held by the UPEs through CEs. A parent with more than 20% is a POPE; every other parent is an IPE. An Excluded Entity is not a Constituent Entity (Article 1.3.3), so what is held through one counts as held by persons that are not Constituent Entities (Article 10.1), and every parent below a UPE that is an Excluded Entity is a POPE. This follows the text of the Model Rules and departs from the Commentary on Article 2.1.3 ¶18, which has an Intermediate Parent Entity below such a UPE.

# IIR Payability

**Jurisdiction status of each Entity**

$$
\begin{aligned}
\mathbf{iir}&:=\mathbf{Entt\text{-}jur}\times\mathbf{iir\text{-}impl}\\
\mathbf{qiir}&:=\mathbf{Entt\text{-}jur}\times\mathbf{qiir\text{-}impl}\\
\mathbf{dom\text{-}iir}&:=\mathbf{Entt\text{-}jur}\times\mathbf{dom\text{-}iir\text{-}impl}\\
\mathbf{self\text{-}iir}&:=\mathbf{Entt\text{-}jur}\times\mathbf{self\text{-}iir\text{-}impl}\\
\mathbf{Diff\text{-}jur}&:=\neg(\mathbf{Entt\text{-}jur}\times\mathbf{Entt\text{-}jur}^{T})
\end{aligned}
$$

Each status of a jurisdiction becomes a status of the Entities located in it. $(\mathbf{Diff\text{-}jur})_{ij}$ is `True` when Entities $i$ and $j$ are not located in the same jurisdiction.

**Candidates**

A Parent Entity is a candidate for an Entity in which it holds an Ownership Interest if its jurisdiction has an IIR and the Entity is located elsewhere, or the IIR also applies domestically. Where that domestic IIR lets it pay its own Top-up Tax, it is also a candidate for [itself](#domestic-iir-on-the-parent-entity-itself). The Entities that can be low-taxed are CEs, JVs, and JV Subsidiaries.

$$
\begin{aligned}
\mathbf{target}&:=\mathbf{ce}\lor\mathbf{jv}\lor\mathbf{jvsub}\\
\mathbf{payer}&:=\mathbf{upe}\lor\mathbf{ipe}\lor\mathbf{pope}\\
\mathbf{Candidate}&:=\operatorname{diag}(\mathbf{payer}\land\mathbf{iir})\times\left(\mathbf{Diff\text{-}jur}\lor(\mathbf{dom\text{-}iir}\times\mathbf{1}_N^{T})\right)\times\operatorname{diag}(\mathbf{target})\land\mathbf{Own}\\
&\quad\lor\operatorname{diag}(\mathbf{payer}\land\mathbf{self\text{-}iir})
\end{aligned}
$$

**Priority**

A candidate is displaced by a Parent Entity that covers it and is a candidate for the same Entity under a Qualified IIR. A UPE or IPE is covered by a UPE or IPE that controls it (the top-down rule, Article 2.1.3); a POPE only by a POPE that wholly owns it (the split-ownership rule, Articles 2.1.4 and 2.1.5).

$$
\begin{aligned}
\mathbf{Wholly\text{-}own}&:=(\mathbf{Y}=1)\\
\mathbf{Cover}&:=\operatorname{diag}(\mathbf{upe}\lor\mathbf{ipe})\times\mathbf{C}\times\operatorname{diag}(\mathbf{upe}\lor\mathbf{ipe})\;\lor\;\operatorname{diag}(\mathbf{pope})\times\mathbf{Wholly\text{-}own}\times\operatorname{diag}(\mathbf{pope})
\end{aligned}
$$

A UPE displaces only where every UPE of the group that holds an interest in the Parent Entity is charged for the same Entity under a Qualified IIR:

$$
\begin{aligned}
\mathbf{Charge}&:=\operatorname{diag}(\mathbf{qiir})\times\mathbf{Candidate}\\
\mathbf{Gap}&:=\left(\operatorname{diag}(\mathbf{group\text{-}upe})\times\mathbf{Own}\right)^{T}\times\neg\mathbf{Charge}
\end{aligned}
$$

$$
\boxed{
\mathbf{Payable}:=\mathbf{Candidate}\land\neg\left(\left(\operatorname{diag}(\neg\mathbf{upe})\times\mathbf{Cover}\right)^{T}\times\mathbf{Charge}\right)\land\neg\left(\left(\operatorname{diag}(\mathbf{upe})\times\mathbf{Cover}\right)^{T}\times\mathbf{Charge}\land\neg\mathbf{Gap}\right)
}
$$

$(\mathbf{Gap})_{ij}$ is `True` iff some UPE that holds an interest in Entity $i$ is not charged for Entity $j$ under a Qualified IIR. In a group with one UPE it is never `True` where that UPE displaces, and the formula is

$$
\mathbf{Payable}=\mathbf{Candidate}\land\neg\left(\mathbf{Cover}^{T}\times\mathbf{Charge}\right).
$$

$(\mathbf{Cover})_{ki}$ is `True` iff Parent Entity $k$ covers Parent Entity $i$. $(\mathbf{Payable})_{ij}$ identifies Parent Entity $i$ as payable for Entity $j$; the diagonal identifies the Parent Entities that pay their own Top-up Tax. Whether Entity $j$ is low-taxed, and the Parent Entity's Income Inclusion Ratio, are determined in [IIR](IIR.md).

- The displacement is decided for each low-taxed Entity. Article 2.1 defines applying the IIR as paying the Top-up Tax of a Low-Taxed Constituent Entity, so a Parent Entity is required to apply a Qualified IIR (Article 2.1.3) for an Entity only if it is a candidate for that Entity. A covering Parent Entity whose IIR does not reach the Entity, because both are in the same jurisdiction and the IIR is not domestic, displaces no one for it.
- In a [Multi-Parented MNE Group](<Multi-Parented MNE Groups.md>) (Article 6.5), $\mathbf{group\text{-}upe}$ marks every UPE. Two UPEs hold 60% and 40% of an Intermediate Parent Entity. If both are under a Qualified IIR it is displaced and they pay 60% and 40%; if only one is, $\mathbf{Gap}$ keeps it payable, it pays the whole, and the offset in [IIR](IIR.md) reduces that UPE to zero (Commentary on Article 6.5 ¶106–107). The Commentary gives these two cases and no general rule. Requiring every UPE that holds an interest is the reading that covers both; a group with more than two UPEs, and a UPE whose Qualified IIR does not reach the Entity, follow from it by extension.
- One pass is enough. Control and whole ownership are transitive, so a Parent Entity that displaces another and is itself displaced leaves the same result: the one above it covers both.
- A UPE or IPE and a POPE never displace each other. Where both are payable for an Entity, the overlap is resolved by the offset in [IIR](IIR.md).

## Domestic IIR on the Parent Entity Itself

A jurisdiction may extend its IIR to the Top-up Tax that would be allocated to the Parent Entity itself. The tax is then the one that would be imposed had the Parent Entity held 100% of the Ownership Interests in itself, and it stays subject to the top-down and split-ownership rules (Commentary on Article 2.1.6 ¶24–26). So the Parent Entity is a candidate for itself, on the diagonal of $\mathbf{Candidate}$, and one formula decides both whom it pays for and whether it pays for itself.

- Any Parent Entity can pay its own Top-up Tax, a UPE included. An Entity that is not a Parent Entity cannot: that would be a domestic minimum top-up tax.
- It is displaced as for any other Entity: by a Parent Entity that covers it and is a candidate for it under a Qualified IIR. In the Commentary's example a UPE in jurisdiction A holds B Co 1, which holds B Sub 1, both in jurisdiction B. If A has a Qualified IIR, only the UPE is payable, for both; if A has no IIR, B Co 1 is payable for B Sub 1 and for itself.
- A Parent Entity that holds an interest in it without covering it does not displace it. Both are payable, and the offset in [IIR](<IIR.md#net-income-inclusion-ratio>) leaves the upper Parent Entity nothing where the lower one pays under a Qualified IIR.

Two limits apply. This rule is the Commentary's: the Model Rules apply the IIR only to Entities in other jurisdictions (Article 2.1.6), and the legislation of a jurisdiction may set other conditions; $\mathbf{self\text{-}iir\text{-}impl}$ states that a jurisdiction applies the rule as the Commentary describes it. And the Commentary speaks of a Qualified IIR; a Parent Entity paying its own Top-up Tax under an IIR that is not qualified is treated by analogy with the rest of the model: it is payable, and it neither displaces nor offsets.

# Jurisdiction-Level Taxing Rights

## IIR Taxing Rights

$$
\mathbf{Iir\text{-}taxing\text{-}rights}:=\mathbf{Entt\text{-}jur}^{T}\times\mathbf{Payable}\times\mathbf{Entt\text{-}jur}
$$

$(\mathbf{Iir\text{-}taxing\text{-}rights})_{kl}$ is `True` iff a Parent Entity in jurisdiction $k$ is payable for an Entity in jurisdiction $l$, itself included.

## UTPR Taxing Rights

Decided by legislation alone: a jurisdiction that has implemented a UTPR has UTPR taxing rights. The safe harbours and the allocation among UTPR jurisdictions are applied in [UTPR](UTPR.md). Investment Entities are excluded from UTPR collection and from the allocation key ([Model Rules, Articles 2.4.3 and 2.6.2(a)](https://www.oecd.org/content/dam/oecd/en/publications/reports/2021/12/tax-challenges-arising-from-digitalisation-of-the-economy-global-anti-base-erosion-model-rules-pillar-two_eed81a23/782bac33-en.pdf)).

## QDMTT Taxing Rights

Decided by legislation alone: a jurisdiction that has implemented a QDMTT has taxing rights over the Entities located in it.
