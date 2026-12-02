# Viewer Extension

The other documents of the Taxing Rights Model assume that every jurisdiction computes the same Top-up Tax for each Entity. This document drops that assumption. Each jurisdiction, the *viewer*, computes the Top-up Tax under its own law and reading of the GloBE Rules. The extension carries this through [Top-up Tax Calculation](<Top-up Tax Calculation.md>), [Taxing Rights](<Taxing Rights.md>), [IIR](IIR.md), [UTPR](UTPR.md) and [Location](Location.md). For the IIR the result is a correction $\boldsymbol{\Delta}$ to the Net Income Inclusion Ratio of the base model. Where every viewer computes the same amounts, every result equals the base model and $\boldsymbol{\Delta}=\mathbf{0}$.

The assumption fails most often for a jurisdiction that has a QDMTT to which the QDMTT Safe Harbour does not apply. Each viewer then computes the Top-up Tax of that jurisdiction under its own rules and deducts the QDMTT, and the QDMTT and the viewers' own computations seldom match exactly, so the amount left differs from viewer to viewer.

# Reading Rule

> **A fact is read from the actor's own jurisdiction; a judgment is made in the viewer's.**

What a jurisdiction actually charges, and how much, is decided by its own law. Every other jurisdiction takes it as a fact and judges only its own Top-up Tax:

- **QDMTT (Article 5.2.3).** The amount of domestic minimum tax payable is a fact of the jurisdiction that charges it. Whether it is a Qualified one, and whether the QDMTT Safe Harbour applies, is a judgment of the viewer.
- **Displacement (top-down, Article 2.1.3).** A lower Parent Entity is displaced only if the upper Parent Entity actually charges, as its own jurisdiction computes. In practice the upper Parent Entity notifies that it does not.
- **Offset (bottom-up, Article 2.3.2).** An upper Parent Entity reduces its Allocable Share by the amount the lower Parent Entity actually brings into charge, as the lower Parent Entity's jurisdiction computes. The reduction is made when Top-up Tax is allocated, not when it is paid (Commentary on Article 2.3.2 ¶40), and is limited to the upper Parent Entity's own share (¶39).
- **UTPR (Article 2.5).** A UTPR jurisdiction reduces the Top-up Tax it computes by the amounts the Parent Entities actually charge under a Qualified IIR.

The group itself is a fact: the Entities, their Ownership Interests and their jurisdictions are the same for every viewer. So is the ownership graph $\mathbf{X}$ from which the Inclusion Ratio is read, since Article 2.2.3 measures it under the one accounting standard of the UPE's Consolidated Financial Statements. Elections are facts as well.

# Inputs

| Symbol | Type | Meaning |
| --- | --- | --- |
| Viewer inputs | $M$ rows | Every computed amount among the inputs of [Top-up Tax Calculation](<Top-up Tax Calculation.md#inputs>) ($\mathbf{globe\text{-}income}$, $\mathbf{act}$, $\mathbf{sbie}$, $\mathbf{actt\text{-}prior}$, $\mathbf{income\text{-}adj}$, $\mathbf{act\text{-}adj}$, $\mathbf{ente\text{-}prior}$), given as a matrix with one row for each viewer |
| $\mathbf{qdmtt}$ | $\mathbb{R}_{\ge0}^{M_{Calc}}$ | Domestic minimum top-up tax payable for each Full Calculation Group, as the jurisdiction that charges it computes |
| $\mathbf{Qualified\text{-}view}$ | $\{0,1\}^{M\times M_{Calc}}$ | The viewer treats that tax as a QDMTT |
| $\mathbf{Qsh\text{-}view}$ | $\{0,1\}^{M\times M_{Calc}}$ | The viewer applies the QDMTT Safe Harbour |
| Everything else | | As in the base documents |

# Top-up Tax by Viewer

Top-up Tax Calculation is run once for each viewer $k$, with row $k$ of every viewer input:

$$
\boxed{
(\mathbf{Tt\text{-}view})_{k,:}:=\mathbf{tt\text{-}entt}\Bigl(\text{row }k;\quad\mathbf{qdmtt}\leftarrow(\mathbf{Qualified\text{-}view})_{k,:}^{T}\odot\mathbf{qdmtt},\quad\mathbf{qsh}\leftarrow(\mathbf{Qsh\text{-}view})_{k,:}^{T}\Bigr)^{T}
}
$$

$\mathbf{Tt\text{-}view}\in\mathbb{R}_{\ge0}^{M\times N}$, and $(\mathbf{Tt\text{-}view})_{kj}$ is the Top-up Tax of Entity $j$ as jurisdiction $k$ computes it. Every operation of Top-up Tax Calculation acts on Entities or groups, so the $M$ runs are one calculation on matrices with viewers on rows. In

$$
\mathbf{tt\text{-}group}=\neg\mathbf{qsh}\odot\left[\mathbf{gross}-\mathbf{qdmtt}\right]^{+}
$$

$\mathbf{gross}$ is the viewer's judgment and $\mathbf{qdmtt}$ is another jurisdiction's fact. Without the Safe Harbour the two are computed under different laws, and what is left differs by viewer even where every viewer treats the tax as Qualified.

Nothing below uses more than $\mathbf{Tt\text{-}view}$, so it may also be given directly, as amounts or as the ratio of each viewer's amount to the base amount for each jurisdiction, $\boldsymbol{\Phi}\in\mathbb{R}_{\ge0}^{M\times M}$:

$$
\mathbf{Tt\text{-}view}=\left(\boldsymbol{\Phi}\times\mathbf{Entt\text{-}jur}^{T}\right)\times\operatorname{diag}(\mathbf{tt\text{-}entt})
$$

The amounts hold the same information as $\boldsymbol{\Phi}$ with $\mathbf{tt\text{-}entt}$, and also cover a viewer that sees Top-up Tax where the base amount is zero and viewers that differ between the Entities of one jurisdiction.

Each Parent Entity is taxed under its own law only, so the viewer of every row is the jurisdiction of its Entity:

$$
\boxed{\mathbf{Tt\text{-}own}:=\mathbf{Entt\text{-}jur}\times\mathbf{Tt\text{-}view}}
$$

$(\mathbf{Tt\text{-}own})_{ij}$ is the Top-up Tax of Entity $j$ under the law of Entity $i$'s jurisdiction. Taxing Rights and the IIR below are matrices of Parent Entity by low-taxed Entity; no viewer axis is left. The base model is the case in which every row of $\mathbf{Tt\text{-}view}$ equals $\mathbf{tt\text{-}entt}^{T}$.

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

- $\mathbf{Net\text{-}iir}^{\ast}$ is applied to the Parent Entity's own amount. Applied to the base amount instead, the ratio is $\mathbf{Net\text{-}iir}^{\ast}\odot\mathbf{Tt\text{-}own}\times\operatorname{diag}(\mathbf{tt\text{-}entt})^{\dagger}$.
- $\boldsymbol{\Delta}^{\mathrm{disp}}$ is the change in who is payable. It is negative on the rows of the Parent Entities that drop out by $\mathbf{A}$ and positive on the rows of those they no longer displace or offset.
- $\boldsymbol{\Delta}^{\mathrm{off}}$ is what lower Parent Entities release by charging less. $\mathbf{G}(s_{\ell+1})-\mathbf{G}(s_\ell)$ is the ratio opened when the Parent Entities charging exactly $s_\ell$ stop absorbing, and the weight is the part of the Parent Entity's own amount above $s_\ell$. Every term is non-negative.
- A Parent Entity below which no one charges less than it does has $\boldsymbol{\Delta}^{\mathrm{off}}=0$: an offset does not exceed the share it reduces (Article 2.3.2).
- Where every viewer computes the same amounts, $\mathbf{A}$ is all `True`, each column has one level, and both corrections are zero.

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

$\mathbf{base}$, $\mathbf{utpr\text{-}excluded}$ and $\mathbf{utpr\text{-}percentage}$ are those of [UTPR](UTPR.md). $(\mathbf{Utpr\text{-}topup\text{-}view})_{kj}$ is the Top-up Tax of Entity $j$ left for the UTPR as jurisdiction $k$ computes it, and $\mathbf{total\text{-}view}$ holds one Total UTPR Top-up Tax Amount for each jurisdiction.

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

$\mathbf{Payable}^{c\ast}(\mathbf{s})$ is $\mathbf{Payable}^{\ast}$ evaluated with $\mathbf{E}^{c}$ and with the mask $\mathbf{A}$ of $\mathbf{Tt\text{-}own}^{c}(\mathbf{s})$. The [fixed point](<Location.md#fixed-point>) is taken with $\mathbf{required}^{\ast}$ in place of $\mathbf{required}$, and gives the $\mathbf{Entt\text{-}jur}$ used above. Unlike $\mathbf{Payable}^{c}$, $\mathbf{Payable}^{c\ast}$ depends on the location state through the mask and is evaluated in each step.

# Examples

**QDMTT.** A jurisdiction charges a domestic minimum top-up tax of 80 on an Entity. Korea and Germany both treat it as a QDMTT and neither applies the Safe Harbour. Korea computes $\mathbf{gross}=100$ and Germany 80, so $\mathbf{Tt\text{-}view}$ is 20 for Korea and 0 for Germany.

**Displacement.** A UPE in Korea controls an IPE in Germany, which holds 100% of a low-taxed Entity. Korea computes no Top-up Tax for it and Germany computes 100. Then $(\mathbf{A})_{\text{UPE},\text{ltce}}$ is `False`, the UPE drops out of $\mathbf{Candidate}^{\ast}$ and displaces no one: $\boldsymbol{\Delta}^{\mathrm{disp}}$ is $-100\%$ for the UPE and $+100\%$ for the IPE, which pays 100.

If Korea computed 60 instead, the UPE would pay 60 and still displace the IPE, and the 40 that Germany computes above it would not be charged under the IIR. Nor under the UTPR: the UPE is in $\mathbf{Q}^{\ast}$, so $\mathbf{r}^{\ast}=0$ for every UTPR jurisdiction.

**Offset.** A UPE in a jurisdiction without an IIR holds all of an IPE A in Korea and 50% of an IPE B in Germany. A holds the other 50% of B, not a Controlling Interest, so both A and B apply the IIR (Commentary on Article 2.3.1 ¶38). B holds 100% of a low-taxed Entity C, for which Korea computes 100. In the base model B absorbs: $\mathbf{Net\text{-}iir}$ is 0 for A and 100% for B.

| Germany computes | $\boldsymbol{\Delta}^{\mathrm{disp}}$ of A, B | $\boldsymbol{\Delta}^{\mathrm{off}}$ of A | A pays | B pays |
| --- | --- | --- | --- | --- |
| 60 | 0, 0 | $(1-60/100)\times50\%=20\%$ | 20 | 60 |
| 0 | $+50\%$, $-100\%$ | 0 | 50 | 0 |
| 150 | 0, 0 | 0 | 0 | 150 |

In the first row the levels are 60 and 100. Up to 60 B absorbs and A has nothing; above 60 B no longer absorbs and A's 50% opens, for the 40% of A's amount that lies above 60.

**UTPR.** In the first row of the table, both Korea and Germany have a Qualified IIR and a third jurisdiction with a Qualified UTPR computes 100 for C. $\mathbf{Charged\text{-}amount}$ is 20 and 60. Every interest of the UPE in C is held through B, and B is in $\mathbf{Q}^{\ast}$, so $\mathbf{r}^{\ast}=0$ and nothing is left for the UTPR, although only 80 of the 100 is charged.
