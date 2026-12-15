The structure of the group that several documents share: JV Groups and Minority-Owned Subgroups, the ownership graphs of the group, and the MNE Group's Allocable Share. It applies the functions of [Ownership Interest](<Ownership Interest.md>) and is used by [Taxing Rights](<Taxing Rights.md>), [Group](Group.md), [Top-up Tax Calculation](<Top-up Tax Calculation.md>), [IIR](IIR.md) and [UTPR](UTPR.md). Notation is that of [Notation](Notation.md).

# Inputs

All inputs are for the same $N$ Entities and the same Fiscal Year.

| Symbol | Type | Meaning |
| --- | --- | --- |
| $\mathbf{X}_0,\mathbf{X}_0^{\mathrm{profit}}$ | $[0,1]^{N\times N}$ | The direct Ownership and Profit Ownership Interest matrices of [Ownership Interest](<Ownership Interest.md#direct-ownership-matrix>) |
| $f$, $u$ | | The ownership function and the unit-diagonal function of [Ownership Interest](<Ownership Interest.md#direct-method>) |
| $\mathbf{ee}$ | $\{0,1\}^{N\times1}$ | Excluded Entities |
| $\mathbf{R}^{7.4}$ | $[0,1]^{N\times N}$ | Article 7.4 applicability matrix, defined in [Profit Ownership Graph](#profit-ownership-graph) |
| $\mathbf{Y}$ | $[0,1]^{N\times N}$ | Direct and indirect Ownership Interest matrix, from [Ownership Interest](<Ownership Interest.md#model-matrices>) |
| $\mathbf{C}$ | $\{0,1\}^{N\times N}$ | Direct and indirect Controlling Interest matrix, from [Ownership Interest](<Ownership Interest.md#model-matrices>) |
| $\mathbf{eqt}$ | $\{0,1\}^{N\times1}$ | Entities reported under the equity method |
| $\mathbf{jv\text{-}excluded}$ | $\{0,1\}^{N\times1}$ | Entities excluded from the Joint Venture definition by Article 10.1.1(a)–(d) |
| $\mathbf{group\text{-}upe}$ | $\{0,1\}^{N\times1}$ | The group's UPEs |
| $\mathbf{ce}$ | $\{0,1\}^{N\times1}$ | CEs |
| $\mathbf{ie}$ | $\{0,1\}^{N\times1}$ | Investment Entities |

$\mathbf{idx}:=(1,\ldots,N)^{T}$. For a vector $\mathbf{v}$, $\operatorname{eq}(\mathbf{v})$ is the $N\times N$ Boolean matrix whose $(i,j)$ entry is `True` iff $v_i=v_j$.

# Subgroups

JV Groups (Article 6.4) and Minority-Owned Subgroups (Article 5.6) are both sets of Entities headed by a top Entity and held together by control. Both are built by one rule from a set of candidates. They depend on ownership and control only; the JV Groups are also used by [Taxing Rights](<Taxing Rights.md>).

$$
\boxed{\mathbf{eqt}\land\mathbf{ce}=\mathbf{0}_N}
$$

## Subgroup Rule

Let $\mathbf{c}$ mark the candidates, $\mathbf{e}$ the Entities eligible to be members, and $\mathbf{S}$ the pairs of Entities that may belong to the same subgroup. $\mathbf{S}$ is an equivalence relation on the Entities it covers.

$$
\boxed{
\begin{aligned}
\operatorname{top}(\mathbf{c};\mathbf{S})&:=\mathbf{c}\land\neg\left[\left((\mathbf{C}\land\mathbf{S})^{T}\times\mathbf{c}\right)>0\right]\\
\operatorname{sub}(\mathbf{c},\mathbf{e};\mathbf{S})&:=\left(\operatorname{diag}\bigl(\operatorname{top}(\mathbf{c};\mathbf{S})\bigr)\times(\mathbf{I}_N\lor\mathbf{C})\times\operatorname{diag}(\mathbf{e})\right)\land\mathbf{S}
\end{aligned}
}
$$

A top Entity is a candidate that no other candidate controls within the scope. Row $t$ of $\operatorname{sub}$ lists the top Entity $t$ and the members it controls directly or indirectly. Each Entity has at most one controller and control is acyclic, so the chain of controllers above an Entity is unique and each Entity appears in at most one row:

$$
\operatorname{sub}(\mathbf{c},\mathbf{e};\mathbf{S})^{T}\times\mathbf{1}_N\le\mathbf{1}_N.
$$

## JV Groups

**Candidates**

$$
\begin{aligned}
\mathbf{upe\text{-}ownership}&:=\mathbf{Y}^{T}\times\mathbf{group\text{-}upe}\\
\mathbf{jvc}&:=\mathbf{eqt}\land(\mathbf{upe\text{-}ownership}\ge0.5)\land\neg\mathbf{jv\text{-}excluded}
\end{aligned}
$$

**JV Groups**

Every Entity a JV controls belongs to its JV Group, and the scope is unrestricted:

$$
\boxed{
\begin{aligned}
\mathbf{J}&:=\operatorname{sub}(\mathbf{jvc},\mathbf{1}_N;\mathbf{1}_{N\times N})\\
\mathbf{jv}&:=\operatorname{top}(\mathbf{jvc};\mathbf{1}_{N\times N})\\
\mathbf{jvsub}&:=\left[(\mathbf{J}^{T}\times\mathbf{1}_N)>0\right]\land\neg\mathbf{jv}\\
\mathbf{jvmember}&:=\mathbf{jv}\lor\mathbf{jvsub}\\
\mathbf{jv\text{-}id}&:=\mathbf{J}^{T}\times\mathbf{idx}
\end{aligned}
}
$$

$\mathbf{J}$ has top-level JVs on rows and member Entities on columns. $\mathbf{jv\text{-}id}$ is the index of each Entity's top-level JV, and 0 for an Entity outside every JV Group.

## Minority-Owned Subgroups

**Scope**

Members of a Minority-Owned Subgroup are all in the main MNE Group or all in the same JV Group:

$$
\begin{aligned}
\mathbf{in\text{-}group}&:=\mathbf{ce}\lor\mathbf{jvmember}\\
\mathbf{S}&:=\operatorname{eq}(\mathbf{jv\text{-}id})\land(\mathbf{in\text{-}group}\times\mathbf{in\text{-}group}^{T})
\end{aligned}
$$

**Reference owner**

The reference owner of a CE is every group UPE, and that of a JV Subsidiary is its top-level JV, since a JV Group is calculated as if the JV were its UPE (Article 6.4.1(a)):

$$
\boxed{\mathbf{Ref}:=\mathbf{group\text{-}upe}\times(\mathbf{ce}\land\neg\mathbf{group\text{-}upe})^{T}+\mathbf{J}\times\operatorname{diag}(\mathbf{jvsub})}
$$

$(\mathbf{Ref})_{ki}$ is 1 iff Entity $k$ is a reference owner of Entity $i$. A UPE, a JV and an Entity outside the group have none. The [MNE Group's Allocable Share](#mne-groups-allocable-share) is measured from the same owners.

**Candidates**

A MOCE is an Entity whose reference owners hold 30% or less of it:

$$
\begin{aligned}
\mathbf{ref\text{-}ownership}&:=(\mathbf{Ref}\odot\mathbf{Y})^{T}\times\mathbf{1}_N\\
\mathbf{mocec}&:=\left[(\mathbf{Ref}^{T}\times\mathbf{1}_N)>0\right]\land(\mathbf{ref\text{-}ownership}\le0.3)
\end{aligned}
$$

**Subgroups**

Only MOCEs are members. A row with more than one member is a Minority-Owned Subgroup headed by its MOPE; a row with one member is a Single MOCE:

$$
\boxed{
\begin{aligned}
\mathbf{Sub}&:=\operatorname{sub}(\mathbf{mocec},\mathbf{mocec};\mathbf{S}),\qquad
\mathbf{size}:=\mathbf{Sub}\times\mathbf{1}_N\\
\mathbf{mope}&:=(\mathbf{size}\ge2)\\
\mathbf{Mosg}&:=\operatorname{diag}(\mathbf{mope})\times\mathbf{Sub}\\
\mathbf{mos}&:=\left[(\mathbf{Mosg}^{T}\times\mathbf{1}_N)>0\right]\land\neg\mathbf{mope}\\
\mathbf{smoce}&:=(\mathbf{size}=1)
\end{aligned}
}
$$

$\mathbf{Mosg}$ has top-level MOPEs on rows and member MOCEs on columns.

A Single MOCE that is an Investment Entity keeps $\mathbf{smoce}$ but is not computed on its own: Article 5.6.2 does not apply to it, and the [ETR Calculation Group](<Group.md#etr-calculation-group>) puts it with the Investment Entities of its jurisdiction. An Investment Entity in a Minority-Owned Subgroup stays in the subgroup, which Article 5.6.1 treats as a separate MNE Group, and is grouped with the subgroup's other Investment Entities.

# Group Ownership Graph

Parent Entities, the IIR, the UTPR and Article 7.4 follow interests through the group only. Besides $\mathbf{X}_0$ this needs the Entity indicator vectors $\mathbf{ce}$, $\mathbf{ee}$, $\mathbf{ie}$ and $\mathbf{group\text{-}upe}$, and the JV vectors $\mathbf{jv}$, $\mathbf{jvsub}$, $\mathbf{jvmember}$ and the JV Group matrix $\mathbf{J}$ of [JV Groups](#jv-groups).

**Members**

$$
\mathbf{member}:=\mathbf{ce}\lor\mathbf{ee}\lor\mathbf{jv}\lor\mathbf{jvsub}
$$

Excluded Entities stay in the graph. They are not Parent Entities and are never payable, but they are Group Entities consolidated in the UPE's financial statements, so an interest a Parent Entity or a UPE holds through one is still its interest. Removing them would cut every chain that runs through them: a UPE that is itself an Excluded Entity would hold nothing, and the Entities below an Excluded Entity would escape the UTPR (Article 2.5.2; Commentary on Article 2.1.3 ¶18). Entities outside the group are left out.

**JV Groups**

A JV Group is calculated as a separate MNE Group (Article 6.4.1(a)) and is not consolidated, so what its members hold outside it belongs to other owners (Article 2.2.3). An interest held by a JV Group member counts only within its own JV Group:

$$
\mathbf{Keep}:=\left(\neg\mathbf{jvmember}\times\mathbf{1}_N^{T}\right)\lor\left(\mathbf{J}^{T}\times\mathbf{J}\right)
$$

$(\mathbf{J}^{T}\times\mathbf{J})_{ij}$ is `True` iff Entities $i$ and $j$ are in the same JV Group. A JV or a JV Subsidiary is therefore the end of a path or a step within its own JV Group, never a step on the way to a CE or to another JV Group. If the UPE holds 50% of a JV that holds 80% of a JV Subsidiary, the UPE holds 40% of the JV Subsidiary (Commentary on Article 6.4.1 ¶91). If the JV also holds 20% of a CE, the UPE holds none of the CE through it.

**Graph**

$$
\boxed{
\begin{aligned}
m(\mathbf{A})&:=\operatorname{diag}(\mathbf{member})\left(\mathbf{A}\odot\mathbf{Keep}\right)\operatorname{diag}(\mathbf{member})\\
\mathbf{Y}^{\mathrm{group}}&:=f\bigl(m(\mathbf{X}_0)\bigr)
\end{aligned}
}
$$

$\mathbf{Y}$ of the [Model Matrices](<Ownership Interest.md#model-matrices>) is needed first, since the JV Groups are identified from it.

# Profit Ownership Graph

The IIR, the UTPR and Article 7.4 read Profit Ownership Interests from the same graph, with the Article 7.4 applicability matrix $\mathbf{R}^{7.4}\in[0,1]^{N\times N}$, an input.

**Investment Entities under Article 7.4**

Article 7.4 applies to an Investment Entity that is a CE other than a UPE, or a JV Subsidiary. An Investment Entity that is a UPE or a JV is not adjusted.

$$
\mathbf{ie\text{-}adjustable}:=\mathbf{ie}\land\left((\mathbf{ce}\land\neg\mathbf{group\text{-}upe})\lor\mathbf{jvsub}\right)
$$

For such an Entity $j$, $(\mathbf{R}^{7.4})_{ij}$ is the proportion of Entity $i$'s direct Profit Ownership Interest in $j$ that is not subject to an election under Article 7.5 or 7.6: 1 means the whole interest stays under Article 7.4 and 0 means none of it does. Every other entry must be 1.

**Graph**

$$
\boxed{
\begin{aligned}
\mathbf{X}^{\mathrm{profit}}&:=m\bigl(\mathbf{X}_0^{\mathrm{profit}}\odot u(\mathbf{R}^{7.4})\bigr)\\
\mathbf{Y}^{\mathrm{profit}}&:=f\bigl(\mathbf{X}^{\mathrm{profit}}\bigr)
\end{aligned}
}
$$

$u$ keeps the treasury shares on the diagonal at their full ratio. In a column that is not $\mathbf{ie\text{-}adjustable}$, $\mathbf{R}^{7.4}$ changes nothing.

# MNE Group's Allocable Share

It is measured from the reference owners of each Entity, $\mathbf{Ref}$ of [Minority-Owned Subgroups](#minority-owned-subgroups): every group UPE for a CE, and the top-level JV for a JV Subsidiary.

The MNE Group's Allocable Share (Article 7.4.4) is the interest of the reference owners in an adjustable Investment Entity, and 1 for every other Entity:

$$
\boxed{
\boldsymbol{\alpha}:=\mathbf{1}_N-\mathbf{ie\text{-}adjustable}+\mathbf{ie\text{-}adjustable}\odot\left((\mathbf{Ref}\odot\mathbf{Y}^{\mathrm{profit}})^{T}\times\mathbf{1}_N\right)
}
$$

- If the UPE holds 100% of a holding company that holds 60% of an Investment Entity, $\alpha=60\%$.
- If the UPE holds 100% of an Investment Entity and half of that interest is under an Article 7.5 election, $\alpha=50\%$.
- The group UPE indicator is used because the UPE remains the reference owner even where it is an Excluded Entity and cannot itself apply the IIR.

$\boldsymbol{\alpha}$ depends on ownership only. [Top-up Tax Calculation](<Top-up Tax Calculation.md>) scales the GloBE Income and the Substance-based Income Exclusion of each Entity by it, and [IIR](<IIR.md#allocation-of-top-up-tax>) and [UTPR](UTPR.md) divide by it.
