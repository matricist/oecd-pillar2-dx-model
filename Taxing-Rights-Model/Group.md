Each Entity is located in a jurisdiction or is stateless, and the Entities of a jurisdiction are divided into the groups in which amounts are aggregated: Tested Jurisdictions for the Transitional CbCR Safe Harbour, and Full Calculation Groups for the Effective Tax Rate and the Top-up Tax (Articles 5.1, 5.6, 6.4 and 7.4). Each group has a key that stays the same across Fiscal Years. Notation is that of [Notation](Notation.md).

# Inputs

All inputs are for the same $N$ Entities and the same Fiscal Year.

| Symbol | Type | Meaning |
| --- | --- | --- |
| $\mathbf{Entt\text{-}cjur}$ | $\{0,1\}^{N\times M}$ | The jurisdiction where each Entity is located, or for a Flow-through Entity, the jurisdiction where it was created; a PE described in paragraph (d) of its definition may have none |
| $\mathbf{fte\text{-}tt},\mathbf{reverse\text{-}hybrid}$ | $\{0,1\}^{N\times1}$ | Tax Transparent Entities and Reverse Hybrid Entities |
| $\mathbf{pe\text{-}d}$ | $\{0,1\}^{N\times1}$ | PEs described in paragraph (d) of the definition |
| $\mathbf{group\text{-}upe}$ | $\{0,1\}^{N\times1}$ | The group's UPEs |
| $\mathbf{Payable}^{c}$ | $\{0,1\}^{N\times N}$ | $\mathbf{Payable}$ of [Taxing Rights](<Taxing Rights.md#iir-payability>) with every Flow-through Entity at its jurisdiction of creation, as defined in [Location](#location) |
| $\mathbf{ce}$ | $\{0,1\}^{N\times1}$ | CEs |
| $\mathbf{entity\text{-}id}$ | $\text{String}^{N}$ | Identifier of each Entity that stays the same across Fiscal Years |
| $\mathbf{code}$ | $\text{CountryCode}^{M}$ | ISO code of each jurisdiction |
| $\mathbf{ie}$ | $\{0,1\}^{N\times1}$ | Investment Entities |
| $\mathbf{tcsh\text{-}entt}$ | $\{0,1\}^{N\times1}$ | Entities under an applied Transitional CbCR Safe Harbour, from [TCSH](<Transitional CbCR Safe Harbours Test.md#effect>); used by the ETR Calculation Group only |
| $\mathbf{jvmember},\mathbf{jv\text{-}id}$ | $\{0,1\}^{N\times1}$, $\mathbb{N}^{N}$ | JV Group members and the top-level JV of each, from [JV Groups](<Group Structure.md#jv-groups>) |
| $\mathbf{Mosg},\mathbf{smoce}$ | $\{0,1\}^{N\times N}$, $\{0,1\}^{N\times1}$ | Minority-Owned Subgroups and single Minority-Owned Constituent Entities, from [Minority-Owned Subgroups](<Group Structure.md#minority-owned-subgroups>) |

$\mathbf{idx}:=(1,\ldots,N)^{T}$. Further, $\mathbf{jur}:=\mathbf{Entt\text{-}jur}\times(1,\ldots,M)^{T}$ is the index of each Entity's jurisdiction, 0 for a Stateless Entity. Keys use identifiers that stay the same across Fiscal Years: $\mathbf{jur\text{-}code}_i$ is $\mathbf{code}_{\mathbf{jur}_i}$, or `none` for a Stateless Entity, and for a vector $\mathbf{v}$ of Entity indices, $\operatorname{id}(\mathbf{v})_i$ is $\mathbf{entity\text{-}id}_{\mathbf{v}_i}$, or `main` where $\mathbf{v}_i=0$. For a key $\mathbf{k}$, a vector of tuples, and an indicator $\mathbf{w}$, $\operatorname{part}(\mathbf{k};\mathbf{w})\in\{0,1\}^{N\times M'}$ has one column for each of the $M'$ distinct keys among the Entities with $\mathbf{w}=1$, and its $(i,g)$ entry is 1 iff $w_i=1$ and $\mathbf{k}_i$ is the $g$-th key. It is built by sorting or hashing the keys.

# Location

Every Entity is located in its jurisdiction of $\mathbf{Entt\text{-}cjur}$ unless it is stateless (Article 10.3).

$$
\boxed{\mathbf{Entt\text{-}cjur}\times\mathbf{1}_M\le\mathbf{1}_N,\qquad\mathbf{Entt\text{-}cjur}\times\mathbf{1}_M\ge\neg\mathbf{pe\text{-}d}}
$$

Each Entity has at most one jurisdiction, and only a PE of paragraph (d) may have none.

**Required to apply an IIR.** Article 2.1 makes a Parent Entity apply the IIR for each Entity it is payable for, itself included where a jurisdiction extends its IIR to the Parent Entity's own Top-up Tax (Commentary on Article 2.1.6 ¶24–26); whether that Entity is low-taxed is decided in [IIR](IIR.md). A Flow-through Entity is therefore required to apply an IIR iff it would be payable for some Entity if it were located where it was created. This is tested once, with every Flow-through Entity at its jurisdiction of creation: $\mathbf{Payable}^{c}$ is the $\mathbf{Payable}$ of [Taxing Rights](<Taxing Rights.md#iir-payability>) evaluated with $\mathbf{Entt\text{-}jur}^{c}$ in place of $\mathbf{Entt\text{-}jur}$.

$$
\begin{aligned}
\mathbf{fte}&:=\mathbf{fte\text{-}tt}\lor\mathbf{reverse\text{-}hybrid}\\
\mathbf{Entt\text{-}jur}^{c}&:=\operatorname{diag}(\neg\mathbf{pe\text{-}d})\times\mathbf{Entt\text{-}cjur}\\
\mathbf{required}&:=\left(\mathbf{Payable}^{c}\times\mathbf{1}_N\right)>0
\end{aligned}
$$

**Final location**

$$
\boxed{
\begin{aligned}
\mathbf{stateless}&:=\mathbf{pe\text{-}d}\lor\left(\mathbf{fte}\land\neg\mathbf{group\text{-}upe}\land\neg\mathbf{required}\right)\\
\mathbf{Entt\text{-}jur}&:=\operatorname{diag}(\neg\mathbf{stateless})\times\mathbf{Entt\text{-}cjur}
\end{aligned}
}
$$

- A Flow-through Entity that is the UPE or is required to apply an IIR is located where it was created; any other Flow-through Entity is stateless (Article 10.3.2). A PE of paragraph (d) is stateless (Article 10.3.3(d)); Article 10.3.2 does not apply to PEs (Commentary on Article 10.3 ¶185).
- $\mathbf{required}$ depends on ownership and legislation only, not on the Top-up Tax, so the location is found in one step before any amount is calculated. A Flow-through Entity payable for an Entity that turns out not to be low-taxed is still located where it was created, and any GloBE Income or Loss and Covered Taxes it keeps after Article 3.5 are aggregated there.
- Every other document uses $\mathbf{Entt\text{-}jur}$ and $\mathbf{stateless}$ from here. The row of a Stateless Entity in $\mathbf{Entt\text{-}jur}$ is all `False`.
- **Two evaluations of Taxing Rights.** $\mathbf{Payable}$ is evaluated twice: as $\mathbf{Payable}^{c}$ with $\mathbf{Entt\text{-}jur}^{c}$, which decides the location, and again with the final $\mathbf{Entt\text{-}jur}$, which is the $\mathbf{Payable}$ of every later document. The second evaluation does not change the location, so there is no iteration, however many Flow-through Entities there are. Without Flow-through Entities $\mathbf{Entt\text{-}jur}^{c}=\mathbf{Entt\text{-}jur}$ and the two coincide.
- The two evaluations place a Stateless Flow-through Entity differently, so a Flow-through Entity required to apply an IIR can be payable for no one at the final location; see the second example.

**Example.** The UPE, in jurisdiction A, wholly owns two Tax Transparent Entities: F, created in B, and G, created in D. F wholly owns S and G wholly owns T, both in C. S has a PE P of paragraph (d). Only B has an IIR, and it is qualified.

| Entity | $\mathbf{Entt\text{-}cjur}$ | Given | $\mathbf{Payable}^{c}$: payable for | $\mathbf{required}$ | $\mathbf{stateless}$ | Location |
| --- | --- | --- | --- | --- | --- | --- |
| UPE | A | CE, UPE | – | `False` | `False` | A |
| F | B | CE, Tax Transparent Entity | S, P | `True` | `False` | B |
| G | D | CE, Tax Transparent Entity | – | `False` | `True` | stateless |
| S | C | CE | – | `False` | `False` | C |
| T | C | CE | – | `False` | `False` | C |
| P | – | CE, PE of paragraph (d) | – | `False` | `True` | stateless |

- F, placed in B, is an Intermediate Parent Entity under a Qualified IIR, and the UPE above it applies no IIR, so F is payable for S and for P, which is stateless and so in another jurisdiction. F is required to apply an IIR and is located in B (Article 10.3.2(a)).
- G, placed in D, is under no IIR and is payable for no one, so it is stateless (Article 10.3.2(b)).
- F is located in B even if C is not low-taxed and no Top-up Tax arises: whether F is required to apply an IIR does not depend on the Top-up Tax.
- If A also had a Qualified IIR, the UPE, which controls F, would be a candidate for S and P under it and would displace F (Article 2.1.3); F would then be payable for no one and stateless, like G.

**Example: a located Flow-through Entity that pays nothing.** The UPE 1, in jurisdiction a, wholly owns the Tax Transparent Entity 2, created in b, which wholly owns the Tax Transparent Entity 3, created in a. 3 owns nothing. a and b have Qualified IIRs; that of a does not apply domestically.

| Entity | $\mathbf{Entt\text{-}cjur}$ | $\mathbf{Payable}^{c}$: payable for | $\mathbf{required}$ | $\mathbf{stateless}$ | $\mathbf{Payable}$: payable for |
| --- | --- | --- | --- | --- | --- |
| 1 | a | 2 | – | `False` | 2, 3 |
| 2 | b | 3 | `True` | `False` | – |
| 3 | a | – | `False` | `True` | – |

- With every Flow-through Entity at its jurisdiction of creation, 3 is in a with 1, and the IIR of a does not apply domestically, so 1 is not a candidate for 3 and does not displace 2 for it. 2 is payable for 3, is required to apply an IIR, and is located in b. 3 is payable for no one and is stateless.
- At the final location 3 is in no jurisdiction, so the IIR of a reaches it. 1 is charged for 3 and controls 2, so it displaces 2 (Article 2.1.3). 2 is payable for no one but stays located in b.

# TCSH Group

Both groups use $\mathbf{Entt\text{-}jur}$ and $\mathbf{stateless}$ of [Location](#location).

Investment Entities and Stateless Entities are out of scope. Only JV Groups are distinguished within a jurisdiction.

A Tested Jurisdiction is a jurisdiction, or a JV Group within it:

$$
\begin{aligned}
\mathbf{in\text{-}scope}_{\mathrm{TCSH}}&:=(\mathbf{ce}\lor\mathbf{jvmember})\land\neg\mathbf{ie}\land\neg\mathbf{stateless}\\
\mathbf{tcsh\text{-}key}&:=\bigl(\mathbf{jur\text{-}code},\operatorname{id}(\mathbf{jv\text{-}id})\bigr)\\
\mathbf{G}_{\mathrm{TCSH}}&:=\operatorname{part}(\mathbf{tcsh\text{-}key};\mathbf{in\text{-}scope}_{\mathrm{TCSH}})^{T}
\end{aligned}
$$

restricted to the $N_{\mathrm{TCSH}}$ columns of in-scope Entities, with $M_{\mathrm{TCSH}}$ rows. Each in-scope Entity belongs to exactly one Tested Jurisdiction:

$$
\mathbf{G}_{\mathrm{TCSH}}^{T}\times\mathbf{1}_{M_{\mathrm{TCSH}}}=\mathbf{1}_{N_{\mathrm{TCSH}}}.
$$

# ETR Calculation Group

**Group identifier**

$$
\begin{aligned}
\mathbf{mosg\text{-}id}&:=\mathbf{Mosg}^{T}\times\mathbf{idx}+(\mathbf{smoce}\land\neg\mathbf{ie})\odot\mathbf{idx}\\
\mathbf{group\text{-}id}&:=\operatorname{first}\left(\mathbf{stateless}\odot\mathbf{idx},\;\mathbf{mosg\text{-}id},\;\mathbf{jv\text{-}id}\right)
\end{aligned}
$$

$\operatorname{first}$ takes, for each Entity, the first of its arguments that is not 0: $\operatorname{first}(\mathbf{a},\mathbf{b}):=\mathbf{a}+(\mathbf{a}=0)\odot\mathbf{b}$, applied from the left. $\mathbf{group\text{-}id}$ is the index of the Entity itself for a Stateless Entity, otherwise of its top-level MOPE, otherwise of its top-level JV, and 0 otherwise. A Single MOCE is its own top-level MOPE unless it is an Investment Entity: Article 5.6.2 does not apply to a MOCE that is an Investment Entity, so it keeps the identifier of the main MNE Group or of its JV Group and joins the Investment Entities of its jurisdiction through $\mathbf{ie}$ in the key below.

**Full Calculation Groups**

An Entity under an applied Transitional CbCR Safe Harbour is left out of the calculation: it belongs to no Full Calculation Group and has no Top-up Tax. A Full Calculation Group is identified by its key: its jurisdiction, its top Entity, and whether its Entities are Investment Entities. The top Entity is the top-level MOPE, otherwise the top-level JV, otherwise `main` for the main MNE Group; an Entity in both a Minority-Owned Subgroup and a JV Group follows the Minority-Owned Subgroup. A Stateless Entity has jurisdiction `none` and is its own top Entity, so it forms a group of its own.

$$
\begin{aligned}
\mathbf{in\text{-}scope}&:=(\mathbf{ce}\lor\mathbf{jvmember})\land\neg\mathbf{tcsh\text{-}entt}\\
\mathbf{group\text{-}key}&:=\bigl(\mathbf{jur\text{-}code},\operatorname{id}(\mathbf{group\text{-}id}),\mathbf{ie}\bigr)\\
\mathbf{Entt\text{-}group}&:=\operatorname{part}(\mathbf{group\text{-}key};\mathbf{in\text{-}scope})
\end{aligned}
$$

$\mathbf{Entt\text{-}group}\in\{0,1\}^{N\times M_{Calc}}$ has Entities on rows and the $M_{Calc}$ Full Calculation Groups on columns. Each in-scope Entity belongs to exactly one group:

$$
\mathbf{Entt\text{-}group}\times\mathbf{1}_{M_{Calc}}=\mathbf{in\text{-}scope}.
$$

# Continuity Across Fiscal Years

Both keys stay the same from one Fiscal Year to the next as long as the jurisdiction and the top Entity do. A balance that belongs to a group is therefore kept for its key, not for the group of a particular year.

Let $\mathcal{U}$ be the set of keys that have appeared in any Fiscal Year, and for year $t$ let $\mathbf{E}_t\in\{0,1\}^{M_t\times|\mathcal{U}|}$ have $(\mathbf{E}_t)_{gk}=1$ iff group $g$ of year $t$ has key $k$. A group balance is kept as a vector $\mathbf{b}$ over $\mathcal{U}$ and is read and written by

$$
\boxed{
\mathbf{opening}_t:=\mathbf{E}_t\times\mathbf{b},
\qquad
\mathbf{b}:=\mathbf{E}_t^{T}\times\mathbf{closing}_t
}
$$

The write sets every key absent in year $t$ to zero. This applies to $\mathbf{group\text{-}key}$ for the Excess Negative Tax Expense of [Top-up Tax Calculation](<Top-up Tax Calculation.md>) and to $\mathbf{tcsh\text{-}key}$ for [TCSH](<Transitional CbCR Safe Harbours Test.md>).

**Limits**

- **Group that ends.** A key absent in year $t+1$ passes nothing on; its balance lapses.
- **Group that splits.** The part that keeps the top Entity keeps the whole balance; the other parts start at zero.
- **Top Entity that changes.** A group whose top Entity changes has a new key and starts at zero, even if its members are the same.
- **Articles 6.2 and 6.3.** Whether these results match the treatment of Entities joining or leaving the group, and of transfers of assets and liabilities, is not decided here.
