# Inputs

All inputs are for the same $N$ Entities and $M$ jurisdictions.

| Symbol | Type | Meaning |
| --- | --- | --- |
| $\mathbf{H}$ | $[0,1]^{N\times N}$ | Ownership with the Parent Entities payable under a Qualified IIR absorbing, from [IIR](<IIR.md#net-income-inclusion-ratio>) |
| $\mathbf{Charged}$ | $\mathbb{R}_{\ge0}^{N\times N}$ | Share of each Entity's Top-up Tax that each Parent Entity pays under a Qualified IIR, from [IIR](<IIR.md#allocation-of-top-up-tax>) |
| $\mathbf{Y},\boldsymbol{\alpha}$ | $[0,1]^{N\times N}$, $[0,1]^{N}$ | Direct and indirect Profit Ownership Interests and the MNE Group's Allocable Share, from [Ownership Interest](<Ownership Interest.md#profit-ownership-graph>) |
| $\mathbf{jvmember}$ | $\{0,1\}^{N\times1}$ | JV Group members, from [Subgroups](<Subgroups.md#jv-groups>) |
| $g$ | | Unit-diagonal function, $g(\mathbf{A}):=\mathbf{A}-\operatorname{diag}(\mathbf{A})+\mathbf{I}_N$, from [Ownership Interest](<Ownership Interest.md#unit-diagonal-function>) |
| $\mathbf{Payable}$ | $\{0,1\}^{N\times N}$ | Payability, with a Parent Entity that pays its own Top-up Tax on the diagonal, from [Taxing Rights](<Taxing Rights.md#iir-payability>) |
| $\mathbf{group\text{-}upe},\mathbf{qiir}$ | $\{0,1\}^{N\times1}$ | UPEs (including a UPE that is an Excluded Entity) and Entities in a Qualified IIR jurisdiction, from [Taxing Rights](<Taxing Rights.md>) |
| $\mathbf{tt\text{-}entt}$ | $\mathbb{R}_{\ge0}^{N}$ | Top-up Tax of each Entity, from [Top-up Tax Calculation](<Top-up Tax Calculation.md>) |
| $\mathbf{ce},\mathbf{ie}$ | $\{0,1\}^{N\times1}$ | CEs and Investment Entities |
| $\mathbf{Entt\text{-}jur}$ | $\{0,1\}^{N\times M}$ | Entity-to-jurisdiction matrix |
| $\mathbf{Entt\text{-}cjur},\mathbf{fte},\mathbf{stateless}$ | | Jurisdiction of creation, Flow-through Entities and Stateless Entities, from [Location](Location.md) |
| $\mathbf{emp},\mathbf{tan}$ | $\mathbb{R}_{\ge0}^{N}$ | Number of Employees and Net Book Value of Tangible Assets of each Entity; those of a Flow-through Entity after the allocation to its PEs |
| $\mathbf{qutpr\text{-}impl}$ | $\{0,1\}^{M\times1}$ | The jurisdiction has a Qualified UTPR in force |
| $\mathbf{utpr\text{-}zero}$ | $\{0,1\}^{M\times1}$ | An amount allocated to the jurisdiction in a prior Fiscal Year has not yet been collected (Article 2.6.3) |
| $\mathit{utpr\text{-}sh}$ | Boolean | A safe harbour deems the Top-up Tax of the UPE jurisdiction to be zero for the UTPR: the Transitional UTPR Safe Harbour, or the UPE Safe Harbour where elected |
| $\mathit{art\text{-}9.3\text{-}period}$ | Boolean | The Fiscal Year starts within the five years of Article 9.3.4 |
| $\mathbf{ref\text{-}jur}$ | $\{0,1\}^{M\times1}$ | The Reference Jurisdiction of Article 9.3.3 |
| $d_{9.3}$ | $\mathbb{R}_{>0}$ | EUR 50 million, in the currency of $\mathbf{tan}$ (Article 9.3.2(b)) |

$\operatorname{diag}$ retains the diagonal of a matrix or builds a diagonal matrix from a vector. $[x]^{+}:=\max(x,0)$, and $x^{\dagger}:=1/x$ for $x>0$ and $0$ for $x=0$, applied to the diagonal entries of a diagonal matrix. $\odot$ denotes element-wise multiplication; comparisons and logical operations are element-wise, and Boolean entries are treated as 1 or 0 in arithmetic.

# Top-up Tax Left for the UTPR

The Top-up Tax of a low-taxed Entity goes to the UTPR to the extent that no Qualified IIR brings it into charge (Article 2.5).

## Charge under a Qualified IIR

Only a Qualified IIR counts. With $\mathbf{Q}:=\operatorname{diag}(\mathbf{qiir})\times\mathbf{Payable}$, $(\mathbf{Charged})_{kj}$ is the share of the Top-up Tax of Entity $j$ that Parent Entity $k$ pays under a Qualified IIR, from [IIR](<IIR.md#allocation-of-top-up-tax>). It includes a Parent Entity that pays its own Top-up Tax.

## UPE Residual

$\mathbf{Residual}$ is the part of each UPE's interest in an Entity that reaches the UPE without having been charged under a Qualified IIR. A UPE counts as holding all of itself. A UPE that is an Excluded Entity counts too: it applies no IIR, but Article 2.5.2 looks at the UPE's Ownership Interests whatever the UPE is.

$$
\boxed{\mathbf{Residual}:=\operatorname{diag}(\mathbf{group\text{-}upe})\times\left(g(\mathbf{H})\odot(\mathbf{1}_{N\times N}-\mathbf{Q})\right)}
$$

$\mathbf{H}$ already leaves out every path through a Parent Entity that pays under a Qualified IIR, so for a UPE $u$ and an Entity $j\ne u$, $(\mathbf{Residual})_{uj}=(\mathbf{H})_{uj}$ is the UPE's interest in $j$ that no Qualified IIR charges.

- A UPE that itself pays for $j$ under a Qualified IIR has no residual in $j$: the factor $\mathbf{1}_{N\times N}-\mathbf{Q}$.
- An Entity that pays its own Top-up Tax under a Qualified IIR leaves no residual to anyone: its column of $\mathbf{H}$ is zero, and its own cell has $\mathbf{Q}$.
- Paths through another UPE count, as do paths through an Excluded Entity.

## Exclusions

The Top-up Tax of an Entity is left out of the UTPR in two cases.

**Initial phase of international activity** (Article 9.3). The MNE Group has CEs in no more than six jurisdictions and Tangible Assets of no more than EUR 50 million outside its Reference Jurisdiction, in a Fiscal Year that starts within five years:

$$
\begin{aligned}
\mathit{n\text{-}jur}&:=\mathbf{1}_M^{T}\times\left[(\mathbf{Entt\text{-}jur}^{T}\times\mathbf{ce})>0\right]\\
\mathit{tan\text{-}abroad}&:=(\mathbf{1}_M-\mathbf{ref\text{-}jur})^{T}\times\mathbf{Entt\text{-}jur}^{T}\times(\mathbf{ce}\odot\mathbf{tan})\\
\mathit{art\text{-}9.3}&:=\mathit{art\text{-}9.3\text{-}period}\land(\mathit{n\text{-}jur}\le6)\land(\mathit{tan\text{-}abroad}\le d_{9.3})
\end{aligned}
$$

Stateless Entities are located nowhere and count for neither test (Commentary on Article 9.3.2 ¶19).

**Safe harbour of the UPE jurisdiction.** Under the Transitional UTPR Safe Harbour and the UPE Safe Harbour, the Top-up Tax of the Entities located in the UPE jurisdiction is deemed to be zero for the UTPR:

$$
\mathbf{upe\text{-}jur}:=(\mathbf{Entt\text{-}jur}^{T}\times\mathbf{group\text{-}upe})>0
$$

$$
\boxed{\mathbf{utpr\text{-}excluded}:=\mathit{art\text{-}9.3}\lor\left(\mathit{utpr\text{-}sh}\land(\mathbf{Entt\text{-}jur}\times\mathbf{upe\text{-}jur})\right)}
$$

Whether a safe harbour applies depends on the Fiscal Year, the tax system of the UPE jurisdiction and an election, and is given.

## UTPR Top-up Tax

The UTPR reaches the whole Top-up Tax of a CE, whatever the UPE holds of it (Article 2.5.3), but only the UPE's Allocable Share of the Top-up Tax of a JV Group member, the JV Group Top-up Tax (Articles 6.4.1(c) and 10.1):

$$
\mathbf{base}:=\neg\mathbf{jvmember}+\mathbf{jvmember}\odot\left(\operatorname{diag}(\boldsymbol{\alpha})^{\dagger}\times\mathbf{Y}^{T}\times\mathbf{group\text{-}upe}\right)
$$

$$
\begin{aligned}
\mathbf{r}&:=\mathbf{Residual}^{T}\times\mathbf{1}_N\\
\mathbf{utpr\text{-}payable}&:=\mathbf{r}>0\\
\mathbf{utpr\text{-}ratio}&:=\neg\mathbf{utpr\text{-}excluded}\odot\mathbf{utpr\text{-}payable}\odot\left[\mathbf{base}-\mathbf{Charged}^{T}\times\mathbf{1}_N\right]^{+}\\
\mathit{total}&:=\mathbf{utpr\text{-}ratio}^{T}\times\mathbf{tt\text{-}entt}
\end{aligned}
$$

- $\mathbf{r}=0$: every interest the UPEs hold in the Entity is held through Parent Entities charged under a Qualified IIR, and its Top-up Tax is reduced to zero (Article 2.5.2).
- $\mathbf{r}>0$: its Top-up Tax is reduced by the shares charged under a Qualified IIR (Article 2.5.3).
- For a JV Group member, $\mathbf{base}$ is the UPEs' interest. The UPE holds 50% of a JV that holds 80% of a JV Subsidiary, each with a Top-up Tax of 100: $\mathbf{base}$ is 50% and 40%, and the JV Group Top-up Tax is 90 (Commentary on Article 6.4.1 ¶93). For a JV Subsidiary that is an Investment Entity, $\mathbf{tt\text{-}entt}$ is calculated on the JV's share $\boldsymbol{\alpha}$, so the UPEs' interest is divided by it.
- $\mathit{total}$ is the Total UTPR Top-up Tax Amount (Article 2.5.1).

# Allocation to Jurisdictions

The Total UTPR Top-up Tax Amount is divided among the UTPR jurisdictions, half on Employees and half on Tangible Assets (Article 2.6). Whether a jurisdiction is a UTPR jurisdiction is decided by legislation alone, see [Taxing Rights](<Taxing Rights.md#utpr-taxing-rights>).

$$
\begin{aligned}
\mathbf{avail}&:=\mathbf{qutpr\text{-}impl}\land\neg\mathbf{utpr\text{-}zero}\\
\mathbf{utpr\text{-}jur}&:=\mathbf{avail}\lor\left(\mathbf{qutpr\text{-}impl}\land(\mathbf{avail}^{T}\times\mathbf{1}_M=0)\right)\\
\mathbf{Data}&:=\operatorname{diag}(\mathbf{ce}\land\neg\mathbf{ie})\times(\mathbf{emp}\;\;\mathbf{tan})\\
\mathbf{Where}&:=\mathbf{Entt\text{-}jur}+\operatorname{diag}(\mathbf{fte}\land\mathbf{stateless})\times\mathbf{Entt\text{-}cjur}\times\operatorname{diag}\left((\mathbf{Entt\text{-}jur}^{T}\times\mathbf{ce})>0\right)\\
\mathbf{Data\text{-}jur}&:=\operatorname{diag}(\mathbf{utpr\text{-}jur})\times\mathbf{Where}^{T}\times\mathbf{Data}\\
\mathbf{utpr\text{-}percentage}&:=\mathbf{Data\text{-}jur}\times\operatorname{diag}\left(\mathbf{Data\text{-}jur}^{T}\times\mathbf{1}_M\right)^{\dagger}\times\begin{pmatrix}0.5\\0.5\end{pmatrix}\\
\mathbf{utpr\text{-}amount}&:=\mathit{total}\cdot\mathbf{utpr\text{-}percentage}
\end{aligned}
$$

- $\mathbf{avail}$ marks the UTPR jurisdictions that have collected their prior-year amounts. $\mathbf{utpr\text{-}jur}$ is those, or every UTPR jurisdiction where there is none (Articles 2.6.3 and 2.6.4).
- $\mathbf{Data}$ counts CEs only, and no Investment Entities (Article 2.6.2(a)); JVs and JV Subsidiaries are not CEs.
- $\mathbf{Where}$ places the Employees and Tangible Assets of a Stateless Flow-through Entity in the jurisdiction where it was created, provided a CE is located there; otherwise they are left out (Article 2.6.2(b)).
- $\mathbf{utpr\text{-}amount}$ is the UTPR Top-up Tax Amount of each jurisdiction.

# Implementation

$\mathbf{Residual}$ is read from the UPE rows of $\mathbf{H}$, which follow from $\mathbf{Y}$ by the [correction form](<Ownership Interest.md#correction-form>).

# Not Covered

- **Article 9.3.5.** The optional provision under which the Reference Jurisdiction keeps its UTPR during the initial phase is not modelled.
- **UPEs in different jurisdictions.** In a [Multi-Parented MNE Group](<Multi-Parented MNE Groups.md>), $\mathit{utpr\text{-}sh}$ applies to the jurisdiction of every UPE alike.
- **Side-by-Side Safe Harbour.** It deems the Top-up Tax to be zero for the IIR as well as the UTPR, and is not modelled.
- **Several Fiscal Years.** Ownership, Parent Entity status, and Qualified IIR status change from year to year, so $\mathbf{Net\text{-}iir}$ is a result of one Fiscal Year. Carry-forwards move between Fiscal Years as in [Continuity Across Fiscal Years](<Group.md#continuity-across-fiscal-years>).
