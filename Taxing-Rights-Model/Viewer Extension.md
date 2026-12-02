# Viewer Extension

The [Taxing Rights](<Taxing Rights.md>) and [IIR](IIR.md) documents assume that every jurisdiction computes the same Top-up Tax for each Entity. This document drops that assumption. Each jurisdiction, the *viewer*, computes the Top-up Tax under its own law and reading of the GloBE Rules, and the IIR is applied with what each Parent Entity's own jurisdiction computes. Where every viewer computes the same amounts, the extension reduces exactly to the base model.

The assumption fails most often for a jurisdiction that has a QDMTT to which the QDMTT Safe Harbour does not apply. Each viewer then computes the Top-up Tax of that jurisdiction under its own rules and deducts the QDMTT, and the QDMTT and the viewers' own computations seldom match exactly, so the amount left differs from viewer to viewer.

Indices are written as words: $[\text{viewer},\text{payer},\text{ltce}]$ is the viewer jurisdiction, the Parent Entity that pays, and the low-taxed Entity.

# Inputs

| Symbol | Type | Meaning |
| --- | --- | --- |
| $\mathbf{Tt\text{-}view}$ | $\mathbb{R}_{\ge0}^{M\times N}$ | $(\mathbf{Tt\text{-}view})_{\text{viewer},\text{ltce}}$: the Top-up Tax of each Entity as the viewer computes it, on the same base as $\mathbf{tt\text{-}entt}$ of [Top-up Tax Calculation](<Top-up Tax Calculation.md>) |
| $\mathbf{Entt\text{-}jur}$ | $\{0,1\}^{N\times M}$ | Entity-to-jurisdiction matrix, from [Location](<Location.md#fixed-point>) |
| $\mathbf{Candidate}$, $\mathbf{qiir}$ | | From [Taxing Rights](<Taxing Rights.md#iir-payability>) |
| $\mathbf{X}$, $h$, $g$, $\boldsymbol{\alpha}$ | | From [IIR](IIR.md#inputs) |

The base model is the case in which every row of $\mathbf{Tt\text{-}view}$ equals $\mathbf{tt\text{-}entt}^{T}$.

# Reading Rule

> **A fact is read from the actor's own jurisdiction; a judgment is made in the viewer's.**

Whether a Parent Entity actually charges Top-up Tax for an Entity is decided by the law of the jurisdiction where that Parent Entity is located. Every other jurisdiction takes it as a fact:

- **Displacement (top-down, Article 2.1.3).** A lower Parent Entity is displaced only if the upper Parent Entity actually charges, as its own jurisdiction computes. In practice the upper Parent Entity notifies that it does not.
- **Offset (bottom-up, Article 2.3.2).** An upper Parent Entity reduces its Allocable Share by what the lower Parent Entity actually brings into charge, as the lower Parent Entity's jurisdiction computes, measured against its own amount. The reduction is made when Top-up Tax is allocated, not when it is paid (Commentary on Article 2.3.2 ¶40), and is limited to the upper Parent Entity's own share (¶39).

The amount each Parent Entity's own jurisdiction computes is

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
\boxed{\mathbf{Candidate}^{\ast}:=\mathbf{Candidate}\land\mathbf{A}}
$$

$\mathbf{Charge}$, $\mathbf{Gap}$ and $\mathbf{Payable}$ are then calculated as in [Taxing Rights](<Taxing Rights.md#iir-payability>) with $\mathbf{Candidate}^{\ast}$ in place of $\mathbf{Candidate}$, giving $\mathbf{Payable}^{\ast}$. Masking $\mathbf{Payable}$ after displacement would instead leave the lower Parent Entity displaced by a Parent Entity that pays nothing, and the Top-up Tax uncharged.

The mask needs no viewer axis: whether a payer charges anything is a fact of its own jurisdiction, the same for every viewer.

# IIR

## Offset Ratio

Each viewer measures what a payer brings into charge against its own amount:

$$
\boxed{
\boldsymbol{\rho}[\text{viewer},\text{payer},\text{ltce}]:=\min\left(1,\ \frac{(\mathbf{Tt\text{-}own})_{\text{payer},\text{ltce}}}{(\mathbf{Tt\text{-}view})_{\text{viewer},\text{ltce}}}\right)
}
$$

with $\boldsymbol{\rho}:=1$ where the denominator is 0, since the viewer then has nothing to allocate. The numerator is a fact of the payer's jurisdiction and the denominator is the viewer's. $\boldsymbol{\rho}=0$ exactly where $\mathbf{A}$ is `False` and the viewer sees Top-up Tax; such a payer is already out of $\mathbf{Payable}^{\ast}$, so only the size of $\boldsymbol{\rho}$ depends on the viewer. A payer seen by its own jurisdiction has $\boldsymbol{\rho}=1$. The cap at 1 is the limit of Article 2.3.2: an offset does not exceed the share it reduces.

## Partial Absorption

In the base model a Parent Entity under a Qualified IIR absorbs all of an interest that reaches it. Here it absorbs the part $\boldsymbol{\rho}$ and passes $1-\boldsymbol{\rho}$ up. Along one chain the absorbed parts do not add: each Parent Entity charges its own amount less what is already charged below, so what has been charged below a Parent Entity is the largest amount on the chain beneath it. Per unit of interest, a Parent Entity keeps

$$
1-\max_{\text{absorbing payers below it on the path}}\boldsymbol{\rho}.
$$

The maximum is not linear. It is taken apart by layers. For a threshold $t\in(0,1]$, let the Parent Entities with $\boldsymbol{\rho}\ge t$ absorb fully and the others not at all. That is the base model, and a path is left open in it exactly when its maximum is below $t$. Integrating over $t$ gives $1-\max$ on every path:

$$
\boxed{
\begin{aligned}
\mathbf{Q}&:=\operatorname{diag}(\mathbf{qiir})\times\mathbf{Payable}^{\ast}\\
\mathbf{Net\text{-}iir}^{(\text{viewer})}&:=\left(\int_0^1 g\Bigl(h\bigl(\mathbf{X};\ \mathbf{Q}\odot(\boldsymbol{\rho}[\text{viewer},:,:]\ge t)\bigr)\Bigr)\,dt\right)\odot\mathbf{Payable}^{\ast}
\end{aligned}
}
$$

$h$ and $g$ are unchanged. For one viewer and one low-taxed Entity $\boldsymbol{\rho}$ takes at most $M$ values, so the integral is a finite sum. The columns of $h$ are independent, so each column needs only its own values; with one grid for all columns, sort every value of $\boldsymbol{\rho}[\text{viewer},:,:]$ as $0=t_0<t_1<\dots<t_L=1$ and run the base model once for each interval,

$$
\mathbf{Net\text{-}iir}^{(\text{viewer})}=\sum_{\ell=1}^{L}(t_\ell-t_{\ell-1})\,g\Bigl(h\bigl(\mathbf{X};\ \mathbf{Q}\odot(\boldsymbol{\rho}[\text{viewer},:,:]\ge t_\ell)\bigr)\Bigr)\odot\mathbf{Payable}^{\ast}.
$$

The extended IIR is a weighted average of base models.

## Result

Each payer is taxed under its own law only, so it reads its own viewer's page:

$$
\boxed{
\begin{aligned}
\mathbf{Net\text{-}iir}&:=\sum_{\text{viewer}}\operatorname{diag}\bigl((\mathbf{Entt\text{-}jur})_{:,\text{viewer}}\bigr)\times\mathbf{Net\text{-}iir}^{(\text{viewer})}\\
\mathbf{Iir\text{-}topup\text{-}taxes}&:=\left(\mathbf{Net\text{-}iir}\times\operatorname{diag}(\boldsymbol{\alpha})^{\dagger}\right)\odot\mathbf{Tt\text{-}own}
\end{aligned}
}
$$

The result is two-dimensional, payer by low-taxed Entity. The other pages, read for a payer under another jurisdiction's law, show where jurisdictions disagree and where double taxation or a gap would arise.

# Examples

**Displacement.** A UPE in Korea controls an IPE in Germany, which holds 100% of a low-taxed Entity. Korea computes no Top-up Tax for it and Germany computes 100. Then $(\mathbf{A})_{\text{UPE},\text{ltce}}$ is `False`, the UPE drops out of $\mathbf{Candidate}^{\ast}$, it displaces no one, and the IPE pays 100. Masking after displacement would leave both at 0.

Displacement is all or nothing (Article 2.1.3). If Korea computed 60 instead, the UPE would pay 60 and still displace the IPE, and the 40 that Germany computes above it would not be charged under the IIR. Only the offset follows amounts.

**Offset.** A UPE in a jurisdiction without an IIR holds all of an IPE A in Korea and 50% of an IPE B in Germany. A holds the other 50% of B, not a Controlling Interest, so both A and B apply the IIR (Commentary on Article 2.3.1 ¶38). B holds 100% of a low-taxed Entity C, for which Korea computes 100.

| Germany computes | B pays | $\boldsymbol{\rho}[\text{Korea},B,C]$ | A's net ratio | A pays |
| --- | --- | --- | --- | --- |
| 60 | 60 | 0.6 | $0.4\times50\%=20\%$ | 20 |
| 0 | 0 | 0 (and B drops out by $\mathbf{A}$) | $50\%$ | 50 |
| 150 | 150 | 1 | 0 | 0 |

In the first row the layers $t\le0.6$ let B absorb and give A nothing, and the layers $t>0.6$ open the path and give A 50%; their weights are 0.6 and 0.4.

# Open

- **Inclusion Ratio.** The Inclusion Ratio is read from $\mathbf{X}$ for every viewer. With non-proportional interests it can differ by viewer and becomes $[\text{viewer},\text{payer},\text{ltce}]$ itself; $\boldsymbol{\rho}$ then compares the amounts including it.
- **UTPR.** $\mathbf{Charged}$ for the [UTPR](UTPR.md) is not extended.
- **Location.** The test of being required to apply an IIR in [Location](<Location.md#required-to-apply-an-iir>) uses $\mathbf{tt\text{-}entt}$; in the extension it would read $\mathbf{Tt\text{-}own}$.
- **Source of $\mathbf{Tt\text{-}view}$.** It is an input here. Computing it inside the model needs each viewer's reading as parameters, such as whether a tax is a Covered Tax.
