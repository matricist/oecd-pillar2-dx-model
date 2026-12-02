# Viewer Extension

The [Taxing Rights](<Taxing Rights.md>) and [IIR](IIR.md) documents assume that every jurisdiction computes the same Top-up Tax for each Entity. This document drops that assumption. Each jurisdiction, the *viewer*, computes the Top-up Tax under its own law and reading of the GloBE Rules, and the IIR is applied with what each Parent Entity's own jurisdiction computes. The result is a correction $\boldsymbol{\Delta}$ to the Net Income Inclusion Ratio of the base model. Where every viewer computes the same amounts, $\boldsymbol{\Delta}=\mathbf{0}$.

The assumption fails most often for a jurisdiction that has a QDMTT to which the QDMTT Safe Harbour does not apply. Each viewer then computes the Top-up Tax of that jurisdiction under its own rules and deducts the QDMTT, and the QDMTT and the viewers' own computations seldom match exactly, so the amount left differs from viewer to viewer.

# Inputs

| Symbol | Type | Meaning |
| --- | --- | --- |
| $\mathbf{Tt\text{-}view}$ | $\mathbb{R}_{\ge0}^{M\times N}$ | $(\mathbf{Tt\text{-}view})_{kj}$: the Top-up Tax of Entity $j$ as jurisdiction $k$ computes it, on the same base as $\mathbf{tt\text{-}entt}$ of [Top-up Tax Calculation](<Top-up Tax Calculation.md>) |
| $\mathbf{Entt\text{-}jur}$ | $\{0,1\}^{N\times M}$ | Entity-to-jurisdiction matrix, from [Location](<Location.md#fixed-point>) |
| $\mathbf{Candidate}$, $\mathbf{qiir}$ | | From [Taxing Rights](<Taxing Rights.md#iir-payability>) |
| $\mathbf{X}$, $h$, $g$, $\boldsymbol{\alpha}$, $\mathbf{Net\text{-}iir}$ | | From [IIR](IIR.md) |

The base model is the case in which every row of $\mathbf{Tt\text{-}view}$ equals $\mathbf{tt\text{-}entt}^{T}$.

# Reading Rule

> **A fact is read from the actor's own jurisdiction; a judgment is made in the viewer's.**

Whether a Parent Entity actually charges Top-up Tax for an Entity, and how much, is decided by the law of the jurisdiction where that Parent Entity is located. Every other jurisdiction takes it as a fact:

- **Displacement (top-down, Article 2.1.3).** A lower Parent Entity is displaced only if the upper Parent Entity actually charges, as its own jurisdiction computes. In practice the upper Parent Entity notifies that it does not.
- **Offset (bottom-up, Article 2.3.2).** An upper Parent Entity reduces its Allocable Share by the amount the lower Parent Entity actually brings into charge, as the lower Parent Entity's jurisdiction computes. The reduction is made when Top-up Tax is allocated, not when it is paid (Commentary on Article 2.3.2 ¶40), and is limited to the upper Parent Entity's own share (¶39).

Each Parent Entity is taxed under its own law only, so the viewer of every row is the jurisdiction of its Entity:

$$
\boxed{\mathbf{Tt\text{-}own}:=\mathbf{Entt\text{-}jur}\times\mathbf{Tt\text{-}view}}
$$

$(\mathbf{Tt\text{-}own})_{ij}$ is the Top-up Tax of Entity $j$ under the law of Entity $i$'s jurisdiction. Everything below is a matrix of Parent Entity by low-taxed Entity; no viewer axis is left.

# Taxing Rights

A jurisdiction that sees no Top-up Tax for an Entity, where another sees some, leaves its Parent Entities with nothing to charge for that Entity:

$$
\begin{aligned}
\mathbf{seen}&:=\mathbf{1}_N^{T}\times(\mathbf{Tt\text{-}own}>0)\\
\mathbf{A}&:=(\mathbf{Tt\text{-}own}>0)\lor\left(\mathbf{1}_N\times\neg\mathbf{seen}\right)
\end{aligned}
$$

$(\mathbf{A})_{ij}$ is `False` only where the jurisdiction of Parent Entity $i$ sees no Top-up Tax for Entity $j$ and the jurisdiction of some other Entity does. An Entity that no jurisdiction sees as low-taxed is left to the base model.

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

Displacement is all or nothing: it asks only whether the upper Parent Entity's amount is above zero.

# IIR

## Levels

The offset follows amounts. Along one chain each Parent Entity charges its own amount less what is already charged below it, so what has been charged up to a Parent Entity is the largest amount on the chain so far. Cut the amounts into levels. At level $s$, only the Parent Entities whose own amount reaches $s$ take part, and among them the base model applies unchanged:

$$
\boxed{
\begin{aligned}
\mathbf{L}(s)&:=(\mathbf{Tt\text{-}own}\ge s)\\
\mathbf{Q}^{\ast}&:=\operatorname{diag}(\mathbf{qiir})\times\mathbf{Payable}^{\ast}\\
\mathbf{G}(s)&:=g\Bigl(h\bigl(\mathbf{X};\ \mathbf{Q}^{\ast}\odot\mathbf{L}(s)\bigr)\Bigr)\odot\mathbf{Payable}^{\ast}
\end{aligned}
}
$$

$\mathbf{G}(s)$ is the Net Income Inclusion Ratio of the base model in which a Parent Entity absorbs only if it charges at least $s$. $\mathbf{G}(0)$ is the base model on $\mathbf{Payable}^{\ast}$. The Top-up Tax of each Parent Entity is the sum of the levels up to its own amount:

$$
\boxed{
\mathbf{Iir\text{-}topup\text{-}taxes}:=\left(\int_0^{\infty}\mathbf{G}(s)\odot\mathbf{L}(s)\,ds\right)\times\operatorname{diag}(\boldsymbol{\alpha})^{\dagger}
}
$$

$\mathbf{G}$ changes only at the amounts that occur in $\mathbf{Tt\text{-}own}$. Let $0<s_1<\dots<s_L$ be its distinct positive entries and $s_0:=0$. The integral is the finite sum

$$
\sum_{\ell=1}^{L}(s_\ell-s_{\ell-1})\,\mathbf{G}(s_\ell)\odot\mathbf{L}(s_\ell).
$$

A column holds at most $M$ different amounts, so the base model is run at most $M$ times for each low-taxed Entity.

## Delta

Dividing the integral by $\mathbf{Tt\text{-}own}$ gives the ratio each Parent Entity applies to its own amount. Summed by parts, it is the base ratio and two corrections:

$$
\boxed{
\begin{aligned}
\boldsymbol{\Delta}^{\mathrm{disp}}&:=\mathbf{G}(0)-\mathbf{Net\text{-}iir}\\
\boldsymbol{\Delta}^{\mathrm{off}}&:=\sum_{\ell=1}^{L-1}\left(\mathbf{1}_{N\times N}-s_\ell\,\mathbf{Tt\text{-}own}^{\dagger}\right)^{+}\odot\bigl(\mathbf{G}(s_{\ell+1})-\mathbf{G}(s_\ell)\bigr)\\
\mathbf{Net\text{-}iir}^{\ast}&:=\mathbf{Net\text{-}iir}+\boldsymbol{\Delta}^{\mathrm{disp}}+\boldsymbol{\Delta}^{\mathrm{off}}\\
\mathbf{Iir\text{-}topup\text{-}taxes}&=\left(\mathbf{Net\text{-}iir}^{\ast}\times\operatorname{diag}(\boldsymbol{\alpha})^{\dagger}\right)\odot\mathbf{Tt\text{-}own}
\end{aligned}
}
$$

$\dagger$ is taken entry by entry, $(x)^{+}:=\max(x,0)$, and the weight is 0 where $\mathbf{Tt\text{-}own}$ is 0.

- $\boldsymbol{\Delta}^{\mathrm{disp}}$ is the change in who is payable. It is negative on the rows of the Parent Entities that drop out by $\mathbf{A}$ and positive on the rows of those they no longer displace or offset.
- $\boldsymbol{\Delta}^{\mathrm{off}}$ is what lower Parent Entities release by charging less. $\mathbf{G}(s_{\ell+1})-\mathbf{G}(s_\ell)$ is the ratio opened when the Parent Entities charging exactly $s_\ell$ stop absorbing, and the weight is the part of the Parent Entity's own amount above $s_\ell$. Every term is non-negative.
- A Parent Entity below which no one charges less than it does has $\boldsymbol{\Delta}^{\mathrm{off}}=0$: an offset does not exceed the share it reduces (Article 2.3.2).
- Where every viewer computes the same amounts, $\mathbf{A}$ is all `True`, each column has one level, and both corrections are zero.

# Examples

**Displacement.** A UPE in Korea controls an IPE in Germany, which holds 100% of a low-taxed Entity. Korea computes no Top-up Tax for it and Germany computes 100. Then $(\mathbf{A})_{\text{UPE},\text{ltce}}$ is `False`, the UPE drops out of $\mathbf{Candidate}^{\ast}$ and displaces no one: $\boldsymbol{\Delta}^{\mathrm{disp}}$ is $-100\%$ for the UPE and $+100\%$ for the IPE, which pays 100.

If Korea computed 60 instead, the UPE would pay 60 and still displace the IPE, and the 40 that Germany computes above it would not be charged under the IIR.

**Offset.** A UPE in a jurisdiction without an IIR holds all of an IPE A in Korea and 50% of an IPE B in Germany. A holds the other 50% of B, not a Controlling Interest, so both A and B apply the IIR (Commentary on Article 2.3.1 ¶38). B holds 100% of a low-taxed Entity C, for which Korea computes 100. In the base model B absorbs: $\mathbf{Net\text{-}iir}$ is 0 for A and 100% for B.

| Germany computes | $\boldsymbol{\Delta}^{\mathrm{disp}}$ of A, B | $\boldsymbol{\Delta}^{\mathrm{off}}$ of A | A pays | B pays |
| --- | --- | --- | --- | --- |
| 60 | 0, 0 | $(1-60/100)\times50\%=20\%$ | 20 | 60 |
| 0 | $+50\%$, $-100\%$ | 0 | 50 | 0 |
| 150 | 0, 0 | 0 | 0 | 150 |

In the first row the levels are 60 and 100. Up to 60 B absorbs and A has nothing; above 60 B no longer absorbs and A's 50% opens, for the 40% of A's amount that lies above 60.
