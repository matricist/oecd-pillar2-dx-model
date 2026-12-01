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
- $\mathbf{external}$ is the share of each Entity's profits not held by the UPEs through CEs. A parent with more than 20% is a POPE; every other parent is an IPE.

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

$(\mathbf{Diff\text{-}jur})_{ij}$ is `True` when Entities $i$ and $j$ are not located in the same jurisdiction.

**Candidates**

A Parent Entity is a candidate for an Entity in which it holds an Ownership Interest if its jurisdiction has an IIR and the Entity is located elsewhere, or the IIR also applies domestically. The Entities that can be low-taxed are CEs, JVs, and JV Subsidiaries.

$$
\begin{aligned}
\mathbf{target}&:=\mathbf{ce}\lor\mathbf{jv}\lor\mathbf{jvsub}\\
\mathbf{Candidate}&:=\operatorname{diag}\bigl((\mathbf{upe}\lor\mathbf{ipe}\lor\mathbf{pope})\land\mathbf{iir}\bigr)\times\left(\mathbf{Diff\text{-}jur}\lor(\mathbf{dom\text{-}iir}\times\mathbf{1}_N^{T})\right)\times\operatorname{diag}(\mathbf{target})\\
&\quad\land\mathbf{Own}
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

$$
\boxed{\mathbf{Iir\text{-}payable}:=\mathbf{Candidate}\land\neg\left(\mathbf{Cover}^{T}\times\operatorname{diag}(\mathbf{qiir})\times\mathbf{Candidate}\right)}
$$

$(\mathbf{Cover})_{ki}$ is `True` iff Parent Entity $k$ covers Parent Entity $i$, and $(\mathbf{Iir\text{-}payable})_{ij}$ identifies Parent Entity $i$ as IIR-payable for Entity $j$. Whether Entity $j$ is low-taxed, and the Parent Entity's Income Inclusion Ratio, are determined in [IIR](IIR.md).

- The displacement is decided for each low-taxed Entity. Article 2.1 defines applying the IIR as paying the Top-up Tax of a Low-Taxed Constituent Entity, so a Parent Entity is required to apply a Qualified IIR (Article 2.1.3) for an Entity only if it is a candidate for that Entity. A covering Parent Entity whose IIR does not reach the Entity, because both are in the same jurisdiction and the IIR is not domestic, displaces no one for it.
- One pass is enough. Control and whole ownership are transitive, so a Parent Entity that displaces another and is itself displaced leaves the same result: the one above it covers both.
- A UPE or IPE and a POPE never displace each other. Where both are payable for an Entity, the overlap is resolved by the offset in [IIR](IIR.md).

## Domestic IIR on the Parent Entity Itself

Where the domestic IIR of its jurisdiction allows it, a POPE or an IPE pays 100% of its own Top-up Tax unless a Parent Entity that is payable for it blocks it:

- a Parent Entity in its own jurisdiction;
- for an IPE, also a UPE, and an IPE that controls it.

$$
\begin{aligned}
\mathbf{Block}&:=\left(\mathbf{Iir\text{-}payable}\land\neg\mathbf{Diff\text{-}jur}\right)\lor\left[\operatorname{diag}(\mathbf{upe})\times\mathbf{Iir\text{-}payable}\lor\operatorname{diag}(\mathbf{ipe})\times(\mathbf{Iir\text{-}payable}\land\mathbf{C})\right]\times\operatorname{diag}(\mathbf{ipe})\\
\mathbf{self\text{-}payable}&:=\mathbf{self\text{-}iir}\land(\mathbf{pope}\lor\mathbf{ipe})\land\neg\left(\mathbf{Block}^{T}\times\mathbf{1}_N\right)
\end{aligned}
$$

$(\mathbf{Block})_{ki}$ is `True` iff Parent Entity $k$ blocks Entity $i$ from paying its own Top-up Tax.

$\mathbf{self\text{-}payable}$ is kept apart from $\mathbf{Iir\text{-}payable}$, whose diagonal stays `False`. It enters the Net Income Inclusion Ratio of [IIR](<IIR.md#net-income-inclusion-ratio>) on the diagonal.

# Jurisdiction-Level Taxing Rights

## IIR Taxing Rights

$$
\mathbf{Iir\text{-}taxing\text{-}rights}:=\mathbf{Entt\text{-}jur}^{T}\times\left(\mathbf{Iir\text{-}payable}\lor\operatorname{diag}(\mathbf{self\text{-}payable})\right)\times\mathbf{Entt\text{-}jur}
$$

$(\mathbf{Iir\text{-}taxing\text{-}rights})_{kl}$ is `True` iff a Parent Entity in jurisdiction $k$ is IIR-payable for an Entity in jurisdiction $l$.

## UTPR Taxing Rights

Decided by legislation alone: a jurisdiction that has implemented a UTPR has UTPR taxing rights. The safe harbours and the allocation among UTPR jurisdictions are applied in [UTPR](UTPR.md). Investment Entities are excluded from UTPR collection and from the allocation key ([Model Rules, Articles 2.4.3 and 2.6.2(a)](https://www.oecd.org/content/dam/oecd/en/publications/reports/2021/12/tax-challenges-arising-from-digitalisation-of-the-economy-global-anti-base-erosion-model-rules-pillar-two_eed81a23/782bac33-en.pdf)).

## QDMTT Taxing Rights

Decided by legislation alone: a jurisdiction that has implemented a QDMTT has taxing rights over the Entities located in it.
