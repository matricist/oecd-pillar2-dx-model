# Interface

## Imports

- The Profit Ownership Graph $\mathbf{X}^{\mathrm{profit}}$, $\mathbf{Y}^{\mathrm{profit}}$ from [Ownership Interest.md](<Ownership Interest.md#profit-ownership-graph>).
- The MNE Group's Allocable Share $\boldsymbol{\alpha}$ from [Ownership Interest.md](<Ownership Interest.md#mne-groups-allocable-share>).
- The Top-up Tax of each Entity, $\mathbf{tt\text{-}entt}$, from [Top-up Tax Calculation](<Top-up Tax Calculation.md>), calculated on the share $\boldsymbol{\alpha}$ of each Entity's income.
- The cut ownership function $h(\mathbf{A};\mathbf{S})$ from [Ownership Interest.md](<Ownership Interest.md#ownership-with-absorbing-parent-entities>).
- The current-year IIR payability matrix $\mathbf{Iir\text{-}payable}$ from [Taxing Rights.md](<Taxing Rights.md#iir-payability>).
- The vector $\mathbf{qiir}\in\{0,1\}^{N\times1}$ of Entities located in a jurisdiction with a Qualified IIR in force, from [Taxing Rights.md](<Taxing Rights.md>).
- The vector $\mathbf{self\text{-}payable}$ of Parent Entities paying their own Top-up Tax, from [Taxing Rights.md](<Taxing Rights.md#domestic-iir-on-the-parent-entity-itself>).

## Exports

### IIR Allocation Results

This document calculates the Gross Income Inclusion Ratio, IIR Offset, Net Income Inclusion Ratio, Article 7.4-adjusted Net Income Inclusion Ratio, and IIR Top-up Tax allocated to each Parent Entity. It also exports $\mathbf{H}$ and $\mathbf{Charged}$ to [UTPR](UTPR.md).

Each non-zero Parent-Entity-by-low-taxed-Entity cell of the result is reported as:

**IncomeInclusions**

~~~text
{
  fiscal_year,
  parent_entity_id,
  low_taxed_constituent_entity_id,
  gross_income_inclusion_ratio,
  iir_offset,
  net_income_inclusion_ratio,
  top_up_tax_payable
}
~~~

A Parent Entity that pays its own Top-up Tax is reported with itself as the low-taxed Entity. For a JV or JV Subsidiary subject to the analogous Article 6.4 calculation, low_taxed_constituent_entity_id identifies the relevant low-taxed Entity even though it is not a Constituent Entity of the MNE Group.

# Validation

## Structural Validation

- All imported vectors and matrices must use the same fiscal year and Entity ordering.

## Domain Validation

- The inputs pass the validation of [Ownership Interest.md](<Ownership Interest.md#validation>).

# Operation

$\operatorname{diag}$ retains the diagonal of a square matrix or builds a diagonal matrix from a vector. $x^{\dagger}:=1/x$ for $x>0$ and $0$ for $x=0$, applied to the diagonal entries of a diagonal matrix. $\odot$ denotes element-wise multiplication; comparisons and logical operations are element-wise.

## Unit-Diagonal Function

Define:

$$
\boxed{
g(\mathbf{A})
:=
\mathbf{A}-\operatorname{diag}(\mathbf{A})+\mathbf{I}_N
}
$$

Thus, $g$ replaces the diagonal of a square matrix with ones and leaves all off-diagonal entries unchanged.

## Imported IIR Payability

$(\mathbf{Iir\text{-}payable})_{ij}=1$ means that Parent Entity $i$ may apply the IIR to potential low-taxed Entity $j$ for the current fiscal year. Parent Entity identification, jurisdictional implementation conditions, and the top-down and split-ownership priority rules are calculated in [Taxing Rights.md](<Taxing Rights.md#iir-payability>).

## Income Inclusion Ratio

### Ownership Graph

The ratios below are read from the [Profit Ownership Graph](<Ownership Interest.md#profit-ownership-graph>), abbreviated as

$$
\boxed{
\mathbf{X}:=\mathbf{X}^{\mathrm{profit}},\qquad\mathbf{Y}:=\mathbf{Y}^{\mathrm{profit}}
}
$$

Treasury shares stay on the diagonal of $\mathbf{X}$. For example, if an Entity holds 20% of its own Profit Ownership Interests and another Entity holds the remaining 80%, $f$ treats the other holder as holding 100% of the outstanding interests.

### Net Income Inclusion Ratio

Article 2.3.2 reduces a Parent Entity's Allocable Share by the part brought into charge by a lower Parent Entity **under a Qualified IIR**. A charge under an IIR that is not qualified offsets nothing. The Parent Entities payable under a Qualified IIR are therefore the absorbing Parent Entities:

$$
\mathbf{Q}:=\operatorname{diag}(\mathbf{qiir})\times\mathbf{Iir\text{-}payable}
$$

A Parent Entity that pays its own Top-up Tax pays all of it ($\mathbf{self\text{-}payable}$). Under a Qualified IIR it absorbs at the start, and nothing of its Top-up Tax is left for the Parent Entities above it:

$$
\mathbf{u}:=\mathbf{1}_N-(\mathbf{self\text{-}payable}\land\mathbf{qiir})
$$

$$
\boxed{
\begin{aligned}
\mathbf{H}&:=h(\mathbf{X};\mathbf{Q})\\
\mathbf{Net\text{-}iir}^{Q}&:=(\mathbf{H}\odot\mathbf{Q})\times\operatorname{diag}(\mathbf{u})+\operatorname{diag}(\mathbf{1}_N-\mathbf{u})\\
\mathbf{Net\text{-}iir}&:=(\mathbf{H}\odot\mathbf{Iir\text{-}payable})\times\operatorname{diag}(\mathbf{u})+\operatorname{diag}(\mathbf{self\text{-}payable})
\end{aligned}
}
$$

$(\mathbf{H})_{ij}$ is Entity $i$'s interest in Entity $j$ that does not pass through a Parent Entity payable for $j$ under a Qualified IIR.

- A Parent Entity under a Qualified IIR is offset only by Qualified IIRs below it, and offsets the Parent Entities above it: it absorbs.
- A Parent Entity under an IIR that is not qualified is also offset only by Qualified IIRs below it, and never offsets anyone: it does not absorb.
- A Parent Entity that pays its own Top-up Tax under an IIR that is not qualified pays all of it and offsets no one: $u=1$, and only the diagonal of $\mathbf{Net\text{-}iir}$ is set.
- Where every payable Parent Entity is qualified, $\mathbf{Net\text{-}iir}=\mathbf{Net\text{-}iir}^{Q}$.

**Net Income Inclusion Ratio** is a modelling term for the portion of the Inclusion Ratio remaining after the IIR Offset Mechanism. The ratio before the offset mechanism, and the offset, are:

$$
\mathbf{Gross\text{-}iir}
:=
\mathbf{Y}
\odot
\mathbf{Iir\text{-}payable}
+
\operatorname{diag}(\mathbf{self\text{-}payable}),
\qquad
\mathbf{Iir\text{-}offset}
:=
\mathbf{Gross\text{-}iir}-\mathbf{Net\text{-}iir}.
$$

#### Iterative Reading

For each potential low-taxed Entity $j$, start one unit of unpaid interest at $j$ and pass it up the ownership structure one level per step. At a Parent Entity with $\mathbf{Q}_{ij}=1$ it is paid; everywhere else it moves on. An Entity that pays its own Top-up Tax under a Qualified IIR pays the unit before it moves:

$$
\begin{aligned}
\mathbf{Iir\text{-}paid}_0&:=\operatorname{diag}(\mathbf{1}_N-\mathbf{u}),\qquad
\mathbf{Iir\text{-}unpaid}_0:=\operatorname{diag}(\mathbf{u})\\
\mathbf{Iir\text{-}paid}_{q+1}&:=\mathbf{Iir\text{-}paid}_{q}+\left(\mathbf{X}\cdot\mathbf{Iir\text{-}unpaid}_{q}\right)\odot\mathbf{Q}\\
\mathbf{Iir\text{-}unpaid}_{q+1}&:=\left(\mathbf{X}\cdot\mathbf{Iir\text{-}unpaid}_{q}\right)\odot(\mathbf{1}_{N\times N}-\mathbf{Q})
\end{aligned}
$$

and $\lim_{q\to\infty}\mathbf{Iir\text{-}paid}_q=\mathbf{Net\text{-}iir}^{Q}$. The diagonal of $\mathbf{X}$ returns treasury shares to the unpaid interest of the same Entity, which grosses up its other holders.

#### Calculation from Y

In a column with $u_j=1$, $\mathbf{Net\text{-}iir}^{Q}=\mathbf{H}\odot\mathbf{Q}$, and $\mathbf{H}$ follows from $\mathbf{Y}$ by the [correction form](<Ownership Interest.md#correction-form>). For Entity $j$, let $\mathcal{S}_j$ be the Parent Entities with $(\mathbf{Q})_{kj}=1$ and $\mathbf{N}_j:=g(\mathbf{Y})_{\mathcal{S}_j\mathcal{S}_j}^{-1}\mathbf{Y}_{\mathcal{S}_j,:}$. Then

$$
\boxed{
\begin{aligned}
(\mathbf{Net\text{-}iir}^{Q})_{kj}&=(\mathbf{N}_j)_{kj}, && k\in\mathcal{S}_j,\\
(\mathbf{H})_{pj}&=\frac{(\mathbf{Y})_{pj}-\sum_{k\in\mathcal{S}_j}(\mathbf{Y})_{pk}(\mathbf{Net\text{-}iir}^{Q})_{kj}}{1-\sum_{k\in\mathcal{S}_j}(\mathbf{Y})_{pk}(\mathbf{N}_j)_{kp}}, && p\notin\mathcal{S}_j,\ p\ne j.
\end{aligned}
}
$$

The numerator is $p$'s Allocable Share less the part brought into charge by a Parent Entity in $\mathcal{S}_j$ below it. The denominator is 1 unless $p$ and a Parent Entity in $\mathcal{S}_j$ hold each other.

#### Circular Holdings Between Parent Entities

Where $p$ and a Parent Entity $k\in\mathcal{S}_j$ below it hold each other, part of what $k$ brings into charge reaches $k$ through $p$ itself. That part is $p$'s interest in itself, and the denominator grosses $p$'s remaining interest up by it.

For example, $p$ holds 60% of $k$, $k$ holds 50% of $p$, $p$ holds 100% of $j$, and $k$ pays under a Qualified IIR. $k$ holds 50% of $j$ through $p$, and $p$'s share of it through $k$ is $0.6\times0.5=30\%$. Every such path runs $p\to k\to p\to j$: it is $p$'s 30% interest in itself, not an interest in $j$ held by $k$ apart from $p$. So

$$
(\mathbf{H})_{pj}=\frac{1-0.6\times0.5}{1-0.6\times0.5}=100\%.
$$

## Allocation of Top-up Tax

$\mathbf{tt\text{-}entt}$ of an adjustable Investment Entity is the tax on the share $\boldsymbol{\alpha}$ of its income, and $\mathbf{Net\text{-}iir}$ is a share of its whole income. Dividing by $\boldsymbol{\alpha}$ puts both on the same base:

$$
\boxed{
\begin{aligned}
\mathbf{Adjusted\text{-}net\text{-}iir}&:=\mathbf{Net\text{-}iir}\times\operatorname{diag}(\boldsymbol{\alpha})^{\dagger}\\
\mathbf{Iir\text{-}topup\text{-}taxes}&:=\mathbf{Adjusted\text{-}net\text{-}iir}\times\operatorname{diag}(\mathbf{tt\text{-}entt})
\end{aligned}
}
$$

Where $\boldsymbol{\alpha}=1$ the two ratios are equal. Each non-zero cell supplies top_up_tax_payable for the corresponding IncomeInclusions row.

This is the adjustment of the Inclusion Ratio in the Commentary on Article 7.4.5 ¶86: a CE holds 90% of an Investment Entity, the Top-up Tax is calculated on 90 of 100 of income, and the adjusted ratio is $90\%/90\%=1$.

$\boldsymbol{\alpha}$ cancels: $\mathbf{tt\text{-}entt}$ is $\boldsymbol{\alpha}$ times the Top-up Tax on the whole income, so each Parent Entity is allocated $\mathbf{Net\text{-}iir}$ times the Top-up Tax on the whole income, as for any other Entity. The adjusted ratio exceeds 1 where a Parent Entity holds more of the Investment Entity than the UPE does, and the allocations then add up to more than $\mathbf{tt\text{-}entt}$. The UPE holds 80% of a POPE that holds 60% of an Investment Entity: $\alpha=48\%$, and the POPE is allocated $60\%/48\%=125\%$ of the Top-up Tax on 48% of the income, which is 60% of the Top-up Tax on the whole income. The same division is carried into the UTPR as $\mathbf{Charged}$:

$$
\boxed{\mathbf{Charged}:=\mathbf{Net\text{-}iir}^{Q}\times\operatorname{diag}(\boldsymbol{\alpha})^{\dagger}}
$$

$(\mathbf{Charged})_{kj}$ is the share of the Top-up Tax of Entity $j$ that Parent Entity $k$ pays under a Qualified IIR, including a Parent Entity that pays its own Top-up Tax ($\mathbf{self\text{-}payable}$ of [Taxing Rights.md](<Taxing Rights.md#domestic-iir-on-the-parent-entity-itself>)).

# Implementation Notes

### 1. Prepare the Profit Ownership Graph

Take the Profit Ownership Graph from [Ownership Interest.md](<Ownership Interest.md#profit-ownership-graph>). Treasury shares stay on the diagonal; $f$ and $h$ handle them.

### 2. Correct $\mathbf{Y}$ for Each IIR-Payable Column

Group the potential low-taxed Entities by their set $\mathcal{S}_j$. For each group, factorize $g(\mathbf{Y})_{\mathcal{S}_j\mathcal{S}_j}$ once and read $\mathbf{Net\text{-}iir}^{Q}$ and $\mathbf{H}$ from $\mathbf{Y}$ as [above](#calculation-from-y). Columns without a Parent Entity payable under a Qualified IIR equal $\mathbf{Y}$.

### 3. Allocate Top-up Tax

Divide each column of the Net Income Inclusion Ratio by $\boldsymbol{\alpha}$ and multiply it by that Entity's Top-up Tax.

# Open

- **Paths through JV Groups.** The MNE Group's Allocable Share is read from the one graph of all members, so an interest in a CE Investment Entity held through a JV counts towards it.
- **Offset by a Parent Entity paying its own Top-up Tax.** Article 2.3 speaks of an interest held through a lower Parent Entity. Treating a Parent Entity that pays its own Top-up Tax under a Qualified IIR as offsetting the Parent Entities above it is the same rule applied to the Entity itself, by analogy.
- **Deemed GloBE Income.** Where Additional Current Top-up Tax arises without Net GloBE Income, Articles 5.4.2 and 5.4.3 give each Entity a deemed GloBE Income for the IIR; not modelled.
