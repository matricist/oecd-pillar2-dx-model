# Inputs

| Symbol | Type | Meaning |
| --- | --- | --- |
| $\mathbf{X}^{\mathrm{profit}},\mathbf{Y}^{\mathrm{profit}}$ | $[0,1]^{N\times N}$ | The Profit Ownership Graph, from [Ownership Interest](<Ownership Interest.md#profit-ownership-graph>) |
| $\boldsymbol{\alpha}$ | $[0,1]^{N}$ | The MNE Group's Allocable Share, from [Ownership Interest](<Ownership Interest.md#mne-groups-allocable-share>) |
| $h$, $g$ | | The cut ownership function and the unit-diagonal function, from [Ownership Interest](<Ownership Interest.md#ownership-with-absorbing-parent-entities>) |
| $\mathbf{Payable}$ | $\{0,1\}^{N\times N}$ | $(\mathbf{Payable})_{ij}=1$: Parent Entity $i$ is payable for Entity $j$; on the diagonal, Entity $j$ pays its own Top-up Tax. From [Taxing Rights](<Taxing Rights.md#iir-payability>) |
| $\mathbf{qiir}$ | $\{0,1\}^{N\times1}$ | Entities located in a jurisdiction with a Qualified IIR in force, from [Taxing Rights](<Taxing Rights.md#iir-payability>) |
| $\mathbf{tt\text{-}entt}$ | $\mathbb{R}_{\ge0}^{N}$ | Top-up Tax of each Entity, calculated on the share $\boldsymbol{\alpha}$ of its income, from [Top-up Tax Calculation](<Top-up Tax Calculation.md>) |

The results are the Gross and Net Income Inclusion Ratio, the IIR Offset and the Top-up Tax allocated to each Parent Entity for each low-taxed Entity, and $\mathbf{H}$ and $\mathbf{Charged}$ for [UTPR](UTPR.md). The low-taxed Entity may be the Parent Entity itself, a JV or a JV Subsidiary.

# Operation

$\operatorname{diag}$ retains the diagonal of a square matrix or builds a diagonal matrix from a vector. $x^{\dagger}:=1/x$ for $x>0$ and $0$ for $x=0$, applied to the diagonal entries of a diagonal matrix. $\odot$ denotes element-wise multiplication; comparisons and logical operations are element-wise.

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

Article 2.3.2 reduces a Parent Entity's Allocable Share by the part brought into charge by a lower Parent Entity **under a Qualified IIR**. A charge under an IIR that is not qualified offsets nothing. The Parent Entities payable under a Qualified IIR are therefore the absorbing Parent Entities, and a Parent Entity that pays its own Top-up Tax under one absorbs for itself:

$$
\mathbf{Q}:=\operatorname{diag}(\mathbf{qiir})\times\mathbf{Payable}
$$

$$
\boxed{
\begin{aligned}
\mathbf{H}&:=h(\mathbf{X};\mathbf{Q})\\
\mathbf{Net\text{-}iir}^{Q}&:=g(\mathbf{H})\odot\mathbf{Q}\\
\mathbf{Net\text{-}iir}&:=g(\mathbf{H})\odot\mathbf{Payable}
\end{aligned}
}
$$

$(\mathbf{H})_{ij}$ is Entity $i$'s interest in Entity $j$ that does not pass through a Parent Entity payable for $j$ under a Qualified IIR. $g$ sets its diagonal to 1: an Entity holds all of itself.

- A Parent Entity under a Qualified IIR is offset only by Qualified IIRs below it, and offsets the Parent Entities above it: it absorbs.
- A Parent Entity under an IIR that is not qualified is also offset only by Qualified IIRs below it, and never offsets anyone: it does not absorb.
- A Parent Entity that pays its own Top-up Tax pays all of it: the diagonal. Under a Qualified IIR it is in its own absorbing set. $h$ then removes its column from the graph, no path leads into it, and its column of $\mathbf{H}$ is zero: nothing is left for the Parent Entities above it. Under an IIR that is not qualified it absorbs nothing and they keep their shares.
- Where every payable Parent Entity is qualified, $\mathbf{Net\text{-}iir}=\mathbf{Net\text{-}iir}^{Q}$.

**Net Income Inclusion Ratio** is a modelling term for the portion of the Inclusion Ratio remaining after the IIR Offset Mechanism. The ratio before the offset mechanism, and the offset, are:

$$
\mathbf{Gross\text{-}iir}:=g(\mathbf{Y})\odot\mathbf{Payable},
\qquad
\mathbf{Iir\text{-}offset}:=\mathbf{Gross\text{-}iir}-\mathbf{Net\text{-}iir}.
$$

*Design note:* the offset is ratio-based, applied when Top-up Tax is allocated and not when it is paid (Commentary, Article 2.3.2, ¶40), so it does not follow a lower jurisdiction that charges a different amount; an amount-based offset on the amount actually brought into charge would generalise it and reduce to it whenever the amounts agree.

#### Iterative Reading

For each potential low-taxed Entity $j$, start one unit of unpaid interest at $j$ and pass it up the ownership structure one level per step. At a Parent Entity with $\mathbf{Q}_{ij}=1$ it is paid; everywhere else it moves on. The unit is paid before it moves where $\mathbf{Q}_{jj}=1$:

$$
\begin{aligned}
\mathbf{Iir\text{-}paid}_0&:=\mathbf{I}_N\odot\mathbf{Q},\qquad
\mathbf{Iir\text{-}unpaid}_0:=\mathbf{I}_N\odot(\mathbf{1}_{N\times N}-\mathbf{Q})\\
\mathbf{Iir\text{-}paid}_{q+1}&:=\mathbf{Iir\text{-}paid}_{q}+\left(\mathbf{X}\cdot\mathbf{Iir\text{-}unpaid}_{q}\right)\odot\mathbf{Q}\\
\mathbf{Iir\text{-}unpaid}_{q+1}&:=\left(\mathbf{X}\cdot\mathbf{Iir\text{-}unpaid}_{q}\right)\odot(\mathbf{1}_{N\times N}-\mathbf{Q})
\end{aligned}
$$

and $\lim_{q\to\infty}\mathbf{Iir\text{-}paid}_q=\mathbf{Net\text{-}iir}^{Q}$. The diagonal of $\mathbf{X}$ returns treasury shares to the unpaid interest of the same Entity, which grosses up its other holders.

#### Calculation from Y

$\mathbf{H}$ needs no second solve of the ownership graph. It follows from $\mathbf{Y}$ by the [correction form](<Ownership Interest.md#correction-form>), with the Parent Entities $k$ that have $(\mathbf{Q})_{kj}=1$ as the absorbing set of column $j$. The entries of $\mathbf{Net\text{-}iir}^{Q}$ are the first case of that form and the rows of $\mathbf{H}$ outside it the second. A column without such a Parent Entity equals that of $\mathbf{Y}$.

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

Where $\boldsymbol{\alpha}=1$ the two ratios are equal.

This is the adjustment of the Inclusion Ratio in the Commentary on Article 7.4.5 ¶86: a CE holds 90% of an Investment Entity, the Top-up Tax is calculated on 90 of 100 of income, and the adjusted ratio is $90\%/90\%=1$.

$\boldsymbol{\alpha}$ cancels: $\mathbf{tt\text{-}entt}$ is $\boldsymbol{\alpha}$ times the Top-up Tax on the whole income, so each Parent Entity is allocated $\mathbf{Net\text{-}iir}$ times the Top-up Tax on the whole income, as for any other Entity. The adjusted ratio exceeds 1 where a Parent Entity holds more of the Investment Entity than the UPE does, and the allocations then add up to more than $\mathbf{tt\text{-}entt}$. The UPE holds 80% of a POPE that holds 60% of an Investment Entity: $\alpha=48\%$, and the POPE is allocated $60\%/48\%=125\%$ of the Top-up Tax on 48% of the income, which is 60% of the Top-up Tax on the whole income. The same division is carried into the UTPR as $\mathbf{Charged}$:

$$
\boxed{\mathbf{Charged}:=\mathbf{Net\text{-}iir}^{Q}\times\operatorname{diag}(\boldsymbol{\alpha})^{\dagger}}
$$

$(\mathbf{Charged})_{kj}$ is the share of the Top-up Tax of Entity $j$ that Parent Entity $k$ pays under a Qualified IIR, including a Parent Entity that pays its [own Top-up Tax](<Taxing Rights.md#domestic-iir-on-the-parent-entity-itself>).
