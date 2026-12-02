# Viewer Extension

The other documents of the Taxing Rights Model assume that every jurisdiction computes the same Top-up Tax for each Entity. This document drops that assumption. Each jurisdiction, the *viewer*, computes the Top-up Tax under its own law and reading of the GloBE Rules, and the IIR is applied with what each Parent Entity's own jurisdiction computes. The result is a correction $\boldsymbol{\Delta}$ to the Net Income Inclusion Ratio of the base model, which stays a ratio.

The assumption fails most often for a jurisdiction that has a QDMTT to which the QDMTT Safe Harbour does not apply. Each viewer then computes the Top-up Tax of that jurisdiction under its own rules and deducts the QDMTT, and the QDMTT and the viewers' own computations seldom match exactly, so the amount left differs from viewer to viewer.

Indices are written as words: $[\text{viewer},\text{payer},\text{ltce}]$ is the viewer jurisdiction, the Parent Entity that pays, and the low-taxed Entity.

# Inputs

| Symbol | Type | Meaning |
| --- | --- | --- |
| $\mathbf{Tt\text{-}view}$ | $\mathbb{R}_{\ge0}^{M\times N}$ | $(\mathbf{Tt\text{-}view})_{\text{viewer},\text{ltce}}$: the Top-up Tax of each Entity as the viewer computes it, on the same base as $\mathbf{tt\text{-}entt}$ of [Top-up Tax Calculation](<Top-up Tax Calculation.md>) |
| $\mathbf{Entt\text{-}jur}$ | $\{0,1\}^{N\times M}$ | Entity-to-jurisdiction matrix, from [Location](<Location.md#fixed-point>) |
| $\mathbf{Candidate}$, $\mathbf{qiir}$ | | From [Taxing Rights](<Taxing Rights.md#iir-payability>) |
| $\mathbf{X}$, $\mathbf{Y}$, $h$, $g$, $\boldsymbol{\alpha}$, $\mathbf{Net\text{-}iir}$ | | From [IIR](IIR.md) |
| $\mathbf{base}$, $\mathbf{utpr\text{-}excluded}$, $\mathbf{utpr\text{-}percentage}$ | | From [UTPR](UTPR.md) |

The base model is the case in which every row of $\mathbf{Tt\text{-}view}$ equals $\mathbf{tt\text{-}entt}^{T}$. Only the columns of the Entities on which the viewers differ need to be filled by viewer.

**Source of the rows.** Row $\text{viewer}$ is the $\mathbf{tt\text{-}entt}$ of [Top-up Tax Calculation](<Top-up Tax Calculation.md>) run with that viewer's reading, such as whether a tax is a Covered Tax. The QDMTT payable is not a reading: it is the amount the charging jurisdiction computes, the same for every viewer. For a jurisdiction outside the QDMTT Safe Harbour,

$$
(\mathbf{Tt\text{-}view})_{\text{viewer},\text{ltce}}=\text{the viewer's Top-up Tax before the QDMTT}-\text{the QDMTT charged},
$$

floored at zero and allocated to Entities as Article 5.2 provides.

# Reading Rule

> **A fact is read from the actor's own jurisdiction; a judgment is made in the viewer's.**

Whether a Parent Entity actually charges Top-up Tax for an Entity, and how much, is decided by the law of the jurisdiction where that Parent Entity is located. Every other jurisdiction takes it as a fact:

- **Displacement (top-down, Article 2.1.3).** A lower Parent Entity is displaced only if the upper Parent Entity actually charges, as its own jurisdiction computes. In practice the upper Parent Entity notifies that it does not.
- **Offset (bottom-up, Article 2.3.2).** An upper Parent Entity reduces its Allocable Share by what the lower Parent Entity actually brings into charge, as the lower Parent Entity's jurisdiction computes, measured against its own amount. The reduction is made when Top-up Tax is allocated, not when it is paid (Commentary on Article 2.3.2 ¶40), and is limited to the upper Parent Entity's own share (¶39).
- **UTPR (Article 2.5).** A UTPR jurisdiction reduces the Top-up Tax it computes by what the Parent Entities actually charge under a Qualified IIR.

Whether a Parent Entity charges is read from its amount before any offset, so the facts do not depend on one another. The amount each Parent Entity's own jurisdiction computes is

$$
\boxed{\mathbf{Tt\text{-}own}:=\mathbf{Entt\text{-}jur}\times\mathbf{Tt\text{-}view}}
$$

$(\mathbf{Tt\text{-}own})_{\text{payer},\text{ltce}}$ is the Top-up Tax of the low-taxed Entity under the payer's own law.

# Taxing Rights

## Charge Mask

A jurisdiction that sees no Top-up Tax for an Entity, where another jurisdiction sees some, leaves its Parent Entities with nothing to charge for that Entity:

$$
\begin{aligned}
\mathbf{seen}&:=\mathbf{1}_M^{T}\times(\mathbf{Tt\text{-}view}>0)\\
\mathbf{Gap\text{-}view}&:=(\mathbf{Tt\text{-}view}=0)\land(\mathbf{1}_M\times\mathbf{seen})\\
\mathbf{A}&:=\neg\left(\mathbf{Entt\text{-}jur}\times\mathbf{Gap\text{-}view}\right)
\end{aligned}
$$

$(\mathbf{A})_{\text{payer},\text{ltce}}$ is `False` only where the payer's own jurisdiction sees no Top-up Tax and some other jurisdiction does. Everywhere else it is `True`, so an Entity that no jurisdiction sees as low-taxed is left to the base model, and the mask changes nothing where the viewers agree.

## Payability

The mask enters before displacement, so a Parent Entity that does not actually charge displaces no one:

$$
\boxed{
\begin{aligned}
\mathbf{Candidate}^{\ast}&:=\mathbf{Candidate}\land\mathbf{A}\\
\mathbf{Iir\text{-}taxing\text{-}rights}^{\ast}&:=\mathbf{Entt\text{-}jur}^{T}\times\mathbf{Payable}^{\ast}\times\mathbf{Entt\text{-}jur}
\end{aligned}
}
$$

$\mathbf{Charge}$, $\mathbf{Gap}$ and $\mathbf{Payable}$ are calculated as in [Taxing Rights](<Taxing Rights.md#iir-payability>) with $\mathbf{Candidate}^{\ast}$ in place of $\mathbf{Candidate}$, giving $\mathbf{Payable}^{\ast}$. Masking $\mathbf{Payable}$ after displacement would instead leave the lower Parent Entity displaced by a Parent Entity that pays nothing, and the Top-up Tax uncharged.

The mask needs no viewer axis: whether a payer charges anything is a fact of its own jurisdiction, the same for every viewer. Displacement is all or nothing. It asks only whether the upper Parent Entity's amount is above zero, not how large it is.

# IIR

## Offset Ratio

Each viewer measures what a payer brings into charge against its own amount:

$$
\boxed{
\boldsymbol{\rho}[\text{viewer},\text{payer},\text{ltce}]:=\min\left(1,\ \frac{(\mathbf{Tt\text{-}own})_{\text{payer},\text{ltce}}}{(\mathbf{Tt\text{-}view})_{\text{viewer},\text{ltce}}}\right)
}
$$

with $\boldsymbol{\rho}:=1$ where the denominator is 0, since the viewer then has nothing to allocate.

- $\boldsymbol{\rho}\ge0$: Top-up Tax is never negative, after the QDMTT included.
- $\boldsymbol{\rho}\le1$: the limit of Article 2.3.2. A lower Parent Entity that charges more than the viewer computes takes all of the viewer's amount and no more, so no Parent Entity pays more than its share of what its own jurisdiction computes.
- $\boldsymbol{\rho}=0$ exactly where $\mathbf{A}$ is `False` and the viewer sees Top-up Tax. Such a payer is already out of $\mathbf{Payable}^{\ast}$, so only the size of $\boldsymbol{\rho}$ depends on the viewer.
- A payer seen by its own jurisdiction has $\boldsymbol{\rho}=1$.

## Partial Absorption

In the base model a Parent Entity under a Qualified IIR absorbs all of an interest that reaches it. Here it absorbs the part $\boldsymbol{\rho}$ and passes $1-\boldsymbol{\rho}$ up. Along one chain the absorbed parts do not add: each Parent Entity charges its own amount less what is already charged below, so what has been charged below a Parent Entity is the largest amount on the chain beneath it. Per unit of interest, a Parent Entity keeps

$$
1-\max_{\text{absorbing payers below it on the path}}\boldsymbol{\rho}.
$$

The maximum is not linear. It is taken apart by layers. For a threshold $t\in(0,1]$, let the Parent Entities with $\boldsymbol{\rho}\ge t$ absorb fully and the others not at all. That is a base model, and a path is left open in it exactly when its maximum is below $t$. With $\mathbf{Q}^{\ast}:=\operatorname{diag}(\mathbf{qiir})\times\mathbf{Payable}^{\ast}$, the absorbing Parent Entities of a low-taxed Entity at threshold $t$ are

$$
\mathcal{S}:=\left\{\text{payer}:\ (\mathbf{Q}^{\ast})_{\text{payer},\text{ltce}}\land\boldsymbol{\rho}[\text{viewer},\text{payer},\text{ltce}]\ge t\right\}
$$

and column $\text{ltce}$ of the layer is

$$
\boxed{
\begin{aligned}
\widehat{\mathbf{G}}&:=g(\mathbf{Y})-\mathbf{Y}_{:,\mathcal{S}}\;g(\mathbf{Y})_{\mathcal{S}\mathcal{S}}^{-1}\;g(\mathbf{Y})_{\mathcal{S},:}\\
\mathbf{G}^{(\text{viewer})}(t)_{:,\text{ltce}}&:=\left(\operatorname{diag}(\widehat{\mathbf{G}})^{-1}\times\widehat{\mathbf{G}}\right)_{:,\text{ltce}}\odot(\mathbf{Payable}^{\ast})_{:,\text{ltce}}\\
\mathbf{Net\text{-}iir}^{(\text{viewer})}&:=\int_0^1\mathbf{G}^{(\text{viewer})}(t)\,dt
\end{aligned}
}
$$

- $\mathbf{Y}_{:,\mathcal{S}}\,g(\mathbf{Y})_{\mathcal{S}\mathcal{S}}^{-1}\,g(\mathbf{Y})_{\mathcal{S},:}$ is the interest that passes through an absorbing Parent Entity. $g(\mathbf{Y})_{\mathcal{S}\mathcal{S}}^{-1}$ takes out what the absorbing Parent Entities hold in one another, so that each path is counted once, at the last of them.
- $\operatorname{diag}(\widehat{\mathbf{G}})^{-1}$ takes out what an Entity holds in itself through an absorbing Parent Entity. Cutting removes that holding, and it grosses up the Entity's other interests as treasury shares do.
- The expression is $g\bigl(h(\mathbf{X};\cdot)\bigr)$ of the [correction form](<Ownership Interest.md#correction-form>), written as one expression for every row. It holds with circular holdings, treasury shares, absorbing Parent Entities that hold one another, and a Parent Entity that absorbs for itself. $\mathbf{Y}$ is computed once; each layer solves only the $|\mathcal{S}|\times|\mathcal{S}|$ matrix.

Integrating over $t$ gives $1-\max$ on every path. The extended IIR is a weighted average of base models.

## Delta

$\mathbf{G}^{(\text{viewer})}$ changes only at the values of $\boldsymbol{\rho}[\text{viewer},:,:]$. Let $0<t_1<\dots<t_L=1$ be its distinct positive values. Every payer in $\mathbf{Q}^{\ast}$ has $\boldsymbol{\rho}>0$, so up to $t_1$ all of them absorb, for every viewer:

$$
\mathbf{G}^{(\text{viewer})}(t_1)=g\bigl(h(\mathbf{X};\mathbf{Q}^{\ast})\bigr)\odot\mathbf{Payable}^{\ast}=:\mathbf{Net\text{-}iir}^{0},
$$

the base model on $\mathbf{Payable}^{\ast}$. Summed by parts, the integral is the base ratio and two corrections:

$$
\boxed{
\begin{aligned}
\boldsymbol{\Delta}^{\mathrm{disp}}&:=\mathbf{Net\text{-}iir}^{0}-\mathbf{Net\text{-}iir}\\
\boldsymbol{\Delta}^{\mathrm{off}}[\text{viewer},:,:]&:=\sum_{\ell=1}^{L-1}(1-t_\ell)\left(\mathbf{G}^{(\text{viewer})}(t_{\ell+1})-\mathbf{G}^{(\text{viewer})}(t_\ell)\right)\\
\mathbf{Net\text{-}iir}^{(\text{viewer})}&=\mathbf{Net\text{-}iir}+\boldsymbol{\Delta}^{\mathrm{disp}}+\boldsymbol{\Delta}^{\mathrm{off}}[\text{viewer},:,:]
\end{aligned}
}
$$

- $\boldsymbol{\Delta}^{\mathrm{disp}}$ is the change in who is payable, and has no viewer axis. It is negative on the rows of the Parent Entities that drop out by $\mathbf{A}$ and positive on the rows of those they no longer displace or offset.
- $\boldsymbol{\Delta}^{\mathrm{off}}$ is what lower Parent Entities release by charging less than the viewer computes. $\mathbf{G}^{(\text{viewer})}(t_{\ell+1})-\mathbf{G}^{(\text{viewer})}(t_\ell)$ is the ratio opened when the Parent Entities with $\boldsymbol{\rho}=t_\ell$ stop absorbing, and $1-t_\ell$ is the part of the viewer's amount they leave. Every term is non-negative.
- $\mathbf{0}\le\mathbf{Net\text{-}iir}^{(\text{viewer})}\le g(\mathbf{Y})\odot\mathbf{Payable}^{\ast}$.
- The base model is run once for each value of $\boldsymbol{\rho}$, at most $M$ for each viewer and low-taxed Entity.
- Where every viewer computes the same amounts, $\mathbf{A}$ is all `True`, $\boldsymbol{\rho}$ is 1 throughout, and both corrections are zero.

## Result

Each payer is taxed under its own law only, so it reads its own viewer's page:

$$
\boxed{
\begin{aligned}
\mathbf{Net\text{-}iir}^{\ast}&:=\sum_{\text{viewer}}\operatorname{diag}\bigl((\mathbf{Entt\text{-}jur})_{:,\text{viewer}}\bigr)\times\mathbf{Net\text{-}iir}^{(\text{viewer})}\\
\boldsymbol{\Delta}&:=\mathbf{Net\text{-}iir}^{\ast}-\mathbf{Net\text{-}iir}\\
\mathbf{Iir\text{-}topup\text{-}taxes}&:=\left(\mathbf{Net\text{-}iir}^{\ast}\times\operatorname{diag}(\boldsymbol{\alpha})^{\dagger}\right)\odot\mathbf{Tt\text{-}own}
\end{aligned}
}
$$

The result is two-dimensional, payer by low-taxed Entity, and $\mathbf{Net\text{-}iir}^{\ast}$ is a ratio of the payer's own amount. The third dimension is used only inside the IIR. The other pages, read for a payer under another jurisdiction's law, show where jurisdictions disagree and where double taxation or a gap would arise.

For the result alone no tensor is needed: row $\text{payer}$ uses only $\boldsymbol{\rho}[\text{own},\text{payer}',\text{ltce}]=\min\bigl(1,(\mathbf{Tt\text{-}own})_{\text{payer}',\text{ltce}}/(\mathbf{Tt\text{-}own})_{\text{payer},\text{ltce}}\bigr)$, a comparison within $\mathbf{Tt\text{-}own}$.

# UTPR

Each UTPR jurisdiction computes the Total UTPR Top-up Tax Amount under its own law and takes its own percentage of it. What the Parent Entities charge under a Qualified IIR is a fact, in amounts:

$$
\begin{aligned}
\mathbf{Charged\text{-}amount}&:=\operatorname{diag}(\mathbf{qiir})\times\mathbf{Iir\text{-}topup\text{-}taxes}\\
\mathbf{H}^{\ast}&:=h(\mathbf{X};\mathbf{Q}^{\ast})\\
\mathbf{Residual}^{\ast}&:=\operatorname{diag}(\mathbf{group\text{-}upe})\times\left(g(\mathbf{H}^{\ast})\odot(\mathbf{1}_{N\times N}-\mathbf{Q}^{\ast})\right)\\
\mathbf{r}^{\ast}&:=(\mathbf{Residual}^{\ast})^{T}\times\mathbf{1}_N
\end{aligned}
$$

$$
\boxed{
\begin{aligned}
\mathbf{Utpr\text{-}topup\text{-}view}&:=\left[\mathbf{Tt\text{-}view}\times\operatorname{diag}(\mathbf{base})-\mathbf{1}_M\times\left(\mathbf{1}_N^{T}\times\mathbf{Charged\text{-}amount}\right)\right]^{+}\times\operatorname{diag}\bigl(\neg\mathbf{utpr\text{-}excluded}\land(\mathbf{r}^{\ast}>0)\bigr)\\
\mathbf{total\text{-}view}&:=\mathbf{Utpr\text{-}topup\text{-}view}\times\mathbf{1}_N\\
\mathbf{utpr\text{-}amount}^{\ast}&:=\mathbf{total\text{-}view}\odot\mathbf{utpr\text{-}percentage}
\end{aligned}
}
$$

$(\mathbf{Utpr\text{-}topup\text{-}view})_{\text{viewer},\text{ltce}}$ is the Top-up Tax left for the UTPR as the viewer computes it, and $\mathbf{total\text{-}view}$ holds one Total UTPR Top-up Tax Amount for each jurisdiction.

- Article 2.5.2 is all or nothing, as displacement is: $\mathbf{r}^{\ast}=0$ where every interest the UPEs hold in the Entity is held through Parent Entities in $\mathbf{Q}^{\ast}$, whatever amounts they charge. A Parent Entity that drops out by $\mathbf{A}$ is not one of them.
- Article 2.5.3 follows amounts. It reduces the Top-up Tax by the Allocable Shares brought into charge, taken together and not path by path, so the reduction stops only at zero.
- The amounts of the jurisdictions need not add up to any one jurisdiction's total.
- Where every viewer computes the same amounts, $\mathbf{Charged\text{-}amount}=\mathbf{Charged}\times\operatorname{diag}(\mathbf{tt\text{-}entt})$ and every entry of $\mathbf{total\text{-}view}$ is $\mathit{total}$.

# Location

A Flow-through Entity is required to apply an IIR when, located in its jurisdiction of creation, it would actually charge: it is payable for an Entity for which that jurisdiction computes Top-up Tax. The Top-up Tax depends on the location state $\mathbf{s}$ through the ETR Calculation Groups, so write $\mathbf{Tt\text{-}view}(\mathbf{s})$. With $\mathbf{E}^{c}:=\mathbf{Entt\text{-}jur}(\mathbf{s}_0\land\neg\mathbf{fte})$ of [Location](<Location.md#required-to-apply-an-iir>):

$$
\boxed{
\begin{aligned}
\mathbf{Tt\text{-}own}^{c}(\mathbf{s})&:=\mathbf{E}^{c}\times\mathbf{Tt\text{-}view}(\mathbf{s})\\
\mathbf{required}^{\ast}(\mathbf{s})&:=\left(\mathbf{Payable}^{c\ast}(\mathbf{s})\land(\mathbf{Tt\text{-}own}^{c}(\mathbf{s})>0)\right)\times\mathbf{1}_N
\end{aligned}
}
$$

$\mathbf{Payable}^{c\ast}(\mathbf{s})$ is $\mathbf{Payable}^{\ast}$ evaluated with $\mathbf{E}^{c}$ and with the mask $\mathbf{A}$ of $\mathbf{Tt\text{-}view}(\mathbf{s})$. The [fixed point](<Location.md#fixed-point>) is taken with $\mathbf{required}^{\ast}$ in place of $\mathbf{required}$, and gives the $\mathbf{Entt\text{-}jur}$ used above. Unlike $\mathbf{Payable}^{c}$, $\mathbf{Payable}^{c\ast}$ depends on the location state through the mask and is evaluated in each step.

# Periods

Everything above, and every other document of the Taxing Rights Model, is for one period: a part of the Fiscal Year during which no direct Ownership or Controlling Interest changes. Where one changes, the year is split at the change date, and one more index is written in front: $[\text{period},\text{viewer},\text{payer},\text{ltce}]$.

| Input | By period |
| --- | --- |
| Ownership and control, and what follows from them ($\mathbf{X}$, $\mathbf{Y}$, $\boldsymbol{\alpha}$, $\mathbf{Candidate}$) | Yes |
| $\mathbf{W}\in\mathbb{R}_{\ge0}^{P\times N}$, $\mathbf{1}_P^{T}\times\mathbf{W}=\mathbf{1}_N^{T}$ | The allocation key: $(\mathbf{W})_{\text{period},\text{ltce}}$ is the part of the Entity's Top-up Tax of the year that belongs to the period |
| $\mathbf{Tt\text{-}view}$ | No: the Top-up Tax of the year, as the viewer computes it |
| $\mathbf{Entt\text{-}jur}$ | No: an Entity that changes its location during the Fiscal Year is located where it was at the beginning of the year (Article 10.3.6) |
| Legislation ($\mathbf{qiir}$) and the UTPR percentage | No |

The Top-up Tax is calculated for the year and allocated to the periods on a reasonable basis. The basis is a parameter, $\mathbf{W}$, the same for every viewer:

$$
\boxed{
\mathbf{Tt\text{-}view}_{\text{period}}:=\mathbf{Tt\text{-}view}\times\operatorname{diag}\bigl(\mathbf{W}_{\text{period},:}\bigr)
}
$$

Each period is evaluated by itself, from the mask to the ratio: $\mathbf{A}_{\text{period}}$, $\mathbf{Payable}^{\ast}_{\text{period}}$, $\mathbf{Net\text{-}iir}^{\ast}_{\text{period}}$ and $\boldsymbol{\Delta}_{\text{period}}$ are the expressions above with that period's $\mathbf{Y}$ and $\mathbf{Tt\text{-}view}_{\text{period}}$. The year is the sum of the period's Top-up Tax times the period's allocation, and $\mathbf{W}$ makes it a ratio of the year's amount again:

$$
\boxed{
\begin{aligned}
\mathbf{Net\text{-}iir}^{\ast}_{\text{year}}&:=\sum_{\text{period}}\mathbf{Net\text{-}iir}^{\ast}_{\text{period}}\times\operatorname{diag}(\boldsymbol{\alpha}_{\text{period}})^{\dagger}\times\operatorname{diag}\bigl(\mathbf{W}_{\text{period},:}\bigr)\\
\boldsymbol{\Delta}_{\text{year}}&:=\sum_{\text{period}}\boldsymbol{\Delta}_{\text{period}}\times\operatorname{diag}(\boldsymbol{\alpha}_{\text{period}})^{\dagger}\times\operatorname{diag}\bigl(\mathbf{W}_{\text{period},:}\bigr)\\
\mathbf{Iir\text{-}topup\text{-}taxes}&:=\mathbf{Net\text{-}iir}^{\ast}_{\text{year}}\odot\mathbf{Tt\text{-}own}\\
\mathbf{total\text{-}view}&:=\sum_{\text{period}}\mathbf{Utpr\text{-}topup\text{-}view}_{\text{period}}\times\mathbf{1}_N
\end{aligned}
}
$$

- The periods do not interact. Displacement, offset and the UTPR in a period read only that period's ownership and amounts.
- $\boldsymbol{\rho}$ has no period index. $\mathbf{W}$ multiplies its numerator and its denominator alike, so the offset ratio of the year holds in every period, and so does the mask wherever the period has a part of the Top-up Tax.
- The two axes move different things. The period moves the structure, $\mathbf{Y}$ and the absorbing set $\mathcal{S}$; the viewer moves the amounts, $\boldsymbol{\rho}$. The layer $\widehat{\mathbf{G}}$ is the same expression at every point of $[\text{period},t]$.
- The result is two-dimensional again, payer by low-taxed Entity, and stays a ratio. $\boldsymbol{\Delta}_{\text{year}}$ corrects the base ratio of the year, $\sum_{\text{period}}\mathbf{Net\text{-}iir}_{\text{period}}\times\operatorname{diag}(\boldsymbol{\alpha}_{\text{period}})^{\dagger}\times\operatorname{diag}(\mathbf{W}_{\text{period},:})$.
- [Location](#location) is evaluated once, with the first period: it gives the location at the beginning of the year.

## Period Changes

Between two periods usually only a few direct interests change. Let $\mathcal{K}$ be the Entities whose column of $\mathbf{X}_0$ changes, and $\mathbf{D}:=(\mathbf{X}_0'-\mathbf{X}_0)_{:,\mathcal{K}}$ the change. By the Sherman–Morrison–Woodbury identity, the next period's $\mathbf{L}'=(\mathbf{I}_N-\mathbf{X}_0')^{-1}$ is a rank-$|\mathcal{K}|$ update of $\mathbf{L}$:

$$
\boxed{
\mathbf{L}'=\mathbf{L}+\mathbf{L}\mathbf{D}\left(\mathbf{I}_{|\mathcal{K}|}-\mathbf{L}_{\mathcal{K},:}\mathbf{D}\right)^{-1}\mathbf{L}_{\mathcal{K},:}
}
$$

The $|\mathcal{K}|\times|\mathcal{K}|$ matrix is invertible exactly when $\mathbf{X}_0'$ passes the [validation](<Ownership Interest.md#validation>). The [Direct Method](<Ownership Interest.md#direct-method>) then gives $\mathbf{Y}'$ from $\mathbf{L}'$.

The step between periods and the cut at the absorbing Parent Entities are both small corrections of one solved graph.

# Examples

**QDMTT.** A jurisdiction outside the QDMTT Safe Harbour charges a QDMTT of 80 on an Entity. Korea computes a Top-up Tax of 100 before the QDMTT and Germany 80, so $\mathbf{Tt\text{-}view}$ is 20 for Korea and 0 for Germany.

**Displacement.** A UPE in Korea controls an IPE in Germany, which holds 100% of a low-taxed Entity. Korea computes no Top-up Tax for it and Germany computes 100. Then $(\mathbf{A})_{\text{UPE},\text{ltce}}$ is `False`, the UPE drops out of $\mathbf{Candidate}^{\ast}$ and displaces no one: $\boldsymbol{\Delta}^{\mathrm{disp}}$ is $-100\%$ for the UPE and $+100\%$ for the IPE, which pays 100. Masking after displacement would leave both at 0.

If Korea computed 60 instead, the UPE would pay 60 and still displace the IPE, and the 40 that Germany computes above it would not be charged under the IIR. Nor under the UTPR: the UPE is in $\mathbf{Q}^{\ast}$, so $\mathbf{r}^{\ast}=0$.

**Offset.** A UPE in a jurisdiction without an IIR holds all of an IPE A in Korea and 50% of an IPE B in Germany. A holds the other 50% of B, not a Controlling Interest, so both A and B apply the IIR (Commentary on Article 2.3.1 ¶38). B holds 100% of a low-taxed Entity C, for which Korea computes 100. In the base model B absorbs: $\mathbf{Net\text{-}iir}$ is 0 for A and 100% for B.

| Germany computes | $\boldsymbol{\rho}[\text{Korea},B,C]$ | $\boldsymbol{\Delta}^{\mathrm{disp}}$ of A, B | $\boldsymbol{\Delta}^{\mathrm{off}}$ of A | A pays | B pays |
| --- | --- | --- | --- | --- | --- |
| 60 | 0.6 | 0, 0 | $(1-0.6)\times50\%=20\%$ | 20 | 60 |
| 0 | 0 (B drops out by $\mathbf{A}$) | $+50\%$, $-100\%$ | 0 | 50 | 0 |
| 150 | 1 | 0, 0 | 0 | 0 | 150 |

In the first row the layers $t\le0.6$ let B absorb and give A nothing, and the layers $t>0.6$ open the path and give A 50%; their weights are 0.6 and 0.4.

**UTPR.** In the first row, Korea and Germany have a Qualified IIR and a third jurisdiction with a Qualified UTPR computes 100 for C. $\mathbf{Charged\text{-}amount}$ is 20 and 60. Every interest of the UPE in C is held through B, and B is in $\mathbf{Q}^{\ast}$, so $\mathbf{r}^{\ast}=0$ and nothing is left for the UTPR, although only 80 of the 100 is charged.

# Not Covered

- **Non-proportional interests.** The Inclusion Ratio is read from one $\mathbf{X}$ for every viewer. Viewers that read the Ownership Interests themselves differently are a different disagreement and are not modelled.
