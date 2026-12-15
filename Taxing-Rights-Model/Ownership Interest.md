This document defines how direct interests become direct and indirect interests: Ownership Interests over the real numbers, the same with some Parent Entities absorbing what reaches them, and Controlling Interests over the Booleans. It ends with the ownership graphs of the group and the MNE Group's Allocable Share read from them. Every other document imports its interest matrices from here. Notation is that of [Notation](Notation.md).

# Direct Ownership Matrix

$\mathbf{X}_0$ is an $N\times N$ square matrix for $N$ Entities, with owning Entities on rows, Entities owned on columns, and Ownership Interest Ratios as entries. Diagonal entries represent treasury shares.

$\mathbf{X}_0^{\mathrm{profit}}$ is the corresponding direct Profit Ownership Interest matrix. Where no separate Profit Ownership Interest Ratio is given for an entry, it equals the entry of $\mathbf{X}_0$.

**Note:** Masking the direct ownership matrix before calculating indirect ownership generally differs from masking the result afterwards. Apply the mask at the stage required by the calculation.

# Validation

$$
\begin{aligned}
&0\le(\mathbf{X}_0)_{ij}\le1\\
&\mathbf{1}_N^{T}\times\mathbf{X}_0\le\mathbf{1}_N^{T}\\
&(\mathbf{X}_0)_{ii}<1\\
&\mathbf{I}_N-\mathbf{X}_0\text{ is invertible}
\end{aligned}
$$

Given the first three conditions, the last fails exactly when some non-empty set of Entities $C$ is wholly owned within itself: $\sum_{i\in C}(\mathbf{X}_0)_{ij}=1$ for every $j\in C$, such as two Entities holding 100% of each other. Wholly-owned chains are fine. Every chain of owners eventually reaches an Entity with a column sum below 1, such as the UPE, which is owned from outside the matrix.

$\mathbf{X}_0$ and $\mathbf{X}_0^{\mathrm{profit}}$ are validated independently. Passing the validation for one does not cure a failure in the other.

# Calculation

$\mathbf{Y}$ is the $N\times N$ direct and indirect Ownership Interest matrix: $(\mathbf{Y})_{ij}$ is the total share of Entity $j$ that Entity $i$ holds, directly and through other Entities. The diagonal entry $(\mathbf{Y})_{ii}$ is the share of Entity $i$ that it holds in itself, through treasury shares or circular ownership.

## Unit-Diagonal Function

$$
\boxed{
u(\mathbf{A}):=\mathbf{A}-\operatorname{diag}(\mathbf{A})+\mathbf{I}_N
}
$$

$u$ replaces the diagonal of a square matrix with ones and leaves every off-diagonal entry unchanged. $u(\mathbf{A})_{ik}$ is what Entity $i$ holds of Entity $k$ when $i$ counts as the whole of itself.

## Iterative Method

$$
\boxed{
\begin{aligned}
\mathbf{X}_{t+1}&=u(\mathbf{X}_t)\,\mathbf{X}_0\\
\mathbf{Y}&=\lim_{t\to\infty}\mathbf{X}_t
\end{aligned}
}
$$

Element by element, the recurrence is

$$
(\mathbf{X}_{t+1})_{ij} = (\mathbf{X}_0)_{ij} + \sum_{k \neq i}(\mathbf{X}_t)_{ik}(\mathbf{X}_0)_{kj}
$$

where $k\ne i$ excludes self-ownership arising from treasury shares or circular ownership as an intermediate interest. That exclusion is the unit diagonal of $u$.

## Direct Method

The limit of the recurrence is the fixed point

$$
\mathbf{Y}=u(\mathbf{Y})\,\mathbf{X}_0
$$

By the definition of $u$, $\mathbf{Y}$ differs from $u(\mathbf{Y})$ only on the diagonal:

$$
\mathbf{Y}=u(\mathbf{Y})-\bigl(\mathbf{I}_N-\operatorname{diag}(\mathbf{Y})\bigr)
$$

The diagonal entry $1-(\mathbf{Y})_{ii}$ is the share of Entity $i$ held outside $i$ itself. Substituting into the fixed point,

$$
u(\mathbf{Y})-\bigl(\mathbf{I}_N-\operatorname{diag}(\mathbf{Y})\bigr)=u(\mathbf{Y})\,\mathbf{X}_0
\quad\Longrightarrow\quad
u(\mathbf{Y})(\mathbf{I}_N-\mathbf{X}_0)=\mathbf{I}_N-\operatorname{diag}(\mathbf{Y})
$$

$\mathbf{I}_N-\mathbf{X}_0$ is invertible by the [validation](#validation). With

$$
\mathbf{L}:=(\mathbf{I}_N-\mathbf{X}_0)^{-1}=\sum_{t\ge0}\mathbf{X}_0^t,
$$

$$
u(\mathbf{Y})=\bigl(\mathbf{I}_N-\operatorname{diag}(\mathbf{Y})\bigr)\mathbf{L}
$$

Since $\mathbf{L}\ge\mathbf{I}_N$ entrywise, every $(\mathbf{L})_{ii}\ge1$ and $\operatorname{diag}(\mathbf{L})$ is invertible. $u(\mathbf{Y})$ has a unit diagonal, so comparing diagonals gives $1=\bigl(1-(\mathbf{Y})_{ii}\bigr)(\mathbf{L})_{ii}$, that is, $\mathbf{I}_N-\operatorname{diag}(\mathbf{Y})=\operatorname{diag}(\mathbf{L})^{-1}$. Hence

$$
u(\mathbf{Y})=\operatorname{diag}(\mathbf{L})^{-1}\mathbf{L}
$$

$u(\mathbf{Y})$ is $\mathbf{L}$ with each row divided by its diagonal entry. $\mathbf{Y}$ itself is recovered from the diagonal relation above, $\mathbf{Y}=u(\mathbf{Y})-\bigl(\mathbf{I}_N-\operatorname{diag}(\mathbf{Y})\bigr)$, by substituting both terms:

$$
\mathbf{Y}=\operatorname{diag}(\mathbf{L})^{-1}\mathbf{L}-\operatorname{diag}(\mathbf{L})^{-1}=\operatorname{diag}(\mathbf{L})^{-1}(\mathbf{L}-\mathbf{I}_N)
$$

The right-hand side depends on $\mathbf{X}_0$ alone. This defines the ownership function $f$: applied to any direct matrix that passes the [validation](#validation), it returns the direct and indirect matrix.

$$
\boxed{
f(\mathbf{X}_0):=\operatorname{diag}(\mathbf{L})^{-1}(\mathbf{L}-\mathbf{I}_N),\quad\mathbf{L}=(\mathbf{I}_N-\mathbf{X}_0)^{-1},\qquad\mathbf{Y}=f(\mathbf{X}_0)
}
$$

Element by element, $(\mathbf{Y})_{ij}=\dfrac{(\mathbf{L})_{ij}-\delta_{ij}}{(\mathbf{L})_{ii}}$. In particular, the self-ownership is $(\mathbf{Y})_{ii}=1-1/(\mathbf{L})_{ii}$.

### Interpretation

$(\mathbf{L})_{ij}$ sums every ownership path from $i$ to $j$. Each such path splits uniquely into a loop that returns to $i$ and a path that never returns to $i$, so $(\mathbf{L})_{ij}=(\mathbf{L})_{ii}\cdot (\mathbf{Y})_{ij}$ for $i\ne j$. Dividing by $(\mathbf{L})_{ii}$ removes paths that use $i$ as an intermediate holder ($k\ne i$ in the recurrence). Loops at $j$ stay in. Those are $j$'s treasury shares and circular holdings, which raise the interests of $j$'s other holders.

### Example

$P$ holds 90% of $S$, and $S$ holds 10% of itself as treasury shares.

$$
\mathbf{X}_0=\begin{pmatrix}0&0.9\\0&0.1\end{pmatrix},\quad
\mathbf{L}=\begin{pmatrix}1&1\\0&10/9\end{pmatrix},\quad
\mathbf{Y}=\begin{pmatrix}0&1\\0&0.1\end{pmatrix}
$$

$P$ holds 100% of $S$, which is 90% of the shares held outside $S$ itself. $S$ holds 10% of itself.

# Ownership with Absorbing Parent Entities

The IIR and the UTPR follow an interest in a low-taxed Entity $j$ up the ownership chain until it reaches a Parent Entity that brings it into charge. That Parent Entity **absorbs** the interest: it keeps what reaches it, and nothing passes through it to the Entities above. This is absorption in an absorbing Markov chain, with the absorbing Parent Entities as absorbing states.

**Example.** $P$ holds 100% of $Q$ and 10% of $j$; $Q$ holds 80% of $j$. Without absorption $P$ holds $10\%+80\%=90\%$ of $j$. If $Q$ absorbs for $j$, $Q$ keeps its 80% and $P$ keeps only its direct 10%.

## Definition

Let $\mathbf{S}\in\{0,1\}^{N\times N}$ mark the absorbing Parent Entities: $(\mathbf{S})_{kj}=1$ iff $k$ absorbs for $j$. Fix a column $j$, and let $\mathcal{S}$ be the absorbing Parent Entities of $j$, with indicator $\mathbf{s}:=\mathbf{S}_{:,j}$.

$(\mathbf{L})_{ij}$ of the [Direct Method](#direct-method) is the sum, over every path from $i$ to $j$ in the ownership graph, of the product of its shares ([Interpretation](#interpretation)). Paths run from holder to held and include the path of length 0 from $i$ to itself. To make $\mathcal{S}$ absorbing, remove its columns from $\mathbf{X}$:

$$
\mathbf{L}^{\mathcal{S}}:=\bigl(\mathbf{I}_N-\mathbf{X}\operatorname{diag}(\mathbf{1}_N-\mathbf{s})\bigr)^{-1}
$$

With its column removed, no one holds an Entity of $\mathcal{S}$, so no path passes through it. $(\mathbf{L}^{\mathcal{S}})_{ij}$ is the sum over the paths from $i$ to $j$ that do not enter $\mathcal{S}$ after their start. In particular $(\mathbf{L}^{\mathcal{S}})_{kk}=1$ for $k\in\mathcal{S}$: a path of length 1 or more back to $k$ ends with a share held in $k$, which is removed, so only the path of length 0 is left.

Column $j$ of the absorbing ownership matrix is the ownership function of the Direct Method with $\mathbf{L}^{\mathcal{S}}$ in place of $\mathbf{L}$:

$$
\boxed{
a(\mathbf{X};\mathbf{S})_{:,j}:=\Bigl(\operatorname{diag}(\mathbf{L}^{\mathcal{S}})^{-1}\bigl(\mathbf{L}^{\mathcal{S}}-\mathbf{I}_N\bigr)\Bigr)_{:,j}
}
$$

This is the limit of the [Iterative Method](#iterative-method) run on $\mathbf{X}\operatorname{diag}(\mathbf{1}_N-\mathbf{s})$: an interest moves up one level per step and stops when it reaches an absorbing Parent Entity. Read entry by entry, for $j\notin\mathcal{S}$:

- For $k\in\mathcal{S}$: $(\mathbf{L}^{\mathcal{S}})_{kk}=1$, so $a(\mathbf{X};\mathbf{S})_{kj}=(\mathbf{L}^{\mathcal{S}})_{kj}$, the share of $j$ that $k$ keeps.
- For any other $i\ne j$: $a(\mathbf{X};\mathbf{S})_{ij}=(\mathbf{L}^{\mathcal{S}})_{ij}/(\mathbf{L}^{\mathcal{S}})_{ii}$, the interest that reaches $i$ without passing an absorbing Parent Entity, divided by $i$'s own loops as in the Direct Method.

If $j$ absorbs for itself, $j\in\mathcal{S}$, column $j$ of $\mathbf{L}^{\mathcal{S}}$ is the unit vector of $j$, and column $j$ of $a$ is zero. With no absorbing Parent Entities, $\mathbf{L}^{\mathcal{S}}=\mathbf{L}$ and $a(\mathbf{X};\mathbf{0})=f(\mathbf{X})$. Treasury shares and circular ownership are handled as in $f$, so $\mathbf{X}$ keeps its diagonal.

## Correction Form

By the Definition every column $j$ needs its own inverse $\mathbf{L}^{\mathcal{S}}$. The correction form gets $a$ from $\mathbf{L}$, or $\mathbf{Y}$, computed once: take every path into $j$ and subtract the paths that pass through $\mathcal{S}$.

**Notation.** A set as subscript restricts to its rows or columns: $\mathbf{L}_{i\mathcal{S}}$ is row $i$ of $\mathbf{L}$ on the columns of $\mathcal{S}$, $\mathbf{L}_{\mathcal{S}j}$ is column $j$ on the rows of $\mathcal{S}$, $\mathbf{L}_{\mathcal{S}\mathcal{S}}$ is the block on both, and $\mathbf{L}_{\mathcal{S},:}$ is the rows of $\mathcal{S}$. Fix a column $j\notin\mathcal{S}$.

**Step 1, split at the last visit.** Cut every path from $i$ to $j$ at its last visit to $\mathcal{S}$, the start included.

- If the path never visits $\mathcal{S}$, it is counted in $(\mathbf{L}^{\mathcal{S}})_{ij}$. This needs $i\notin\mathcal{S}$.
- Otherwise its last visit is some $m\in\mathcal{S}$. The path is a path from $i$ to $m$, counted in $(\mathbf{L})_{im}$, followed by a path from $m$ to $j$ that does not enter $\mathcal{S}$ again, counted in $(\mathbf{L}^{\mathcal{S}})_{mj}$.

The cut is unique, so summing over all paths,

$$
(\mathbf{L})_{ij}=
\begin{cases}
\mathbf{L}_{i\mathcal{S}}\,\mathbf{L}^{\mathcal{S}}_{\mathcal{S}j}, & i\in\mathcal{S},\\
(\mathbf{L}^{\mathcal{S}})_{ij}+\mathbf{L}_{i\mathcal{S}}\,\mathbf{L}^{\mathcal{S}}_{\mathcal{S}j}, & i\notin\mathcal{S}.
\end{cases}
$$

**Step 2, the absorbing Parent Entities.** The first case for every $i\in\mathcal{S}$ at once is $\mathbf{L}_{\mathcal{S}j}=\mathbf{L}_{\mathcal{S}\mathcal{S}}\mathbf{L}^{\mathcal{S}}_{\mathcal{S}j}$. $\mathbf{L}_{\mathcal{S}\mathcal{S}}$ is invertible (shown below), so the shares of $j$ that the absorbing Parent Entities keep are

$$
\mathbf{L}^{\mathcal{S}}_{\mathcal{S}j}=(\mathbf{K}_{\mathcal{S}})_{:,j},\qquad\mathbf{K}_{\mathcal{S}}:=\mathbf{L}_{\mathcal{S}\mathcal{S}}^{-1}\mathbf{L}_{\mathcal{S},:}
$$

This holds for every column outside $\mathcal{S}$, $j$ or any other. By the Definition, $a(\mathbf{X};\mathbf{S})_{kj}=(\mathbf{K}_{\mathcal{S}})_{kj}$ for $k\in\mathcal{S}$.

**Step 3, the other Entities.** For $i\notin\mathcal{S}$, $i\ne j$, the second case of Step 1, for $j$ and for $i$ itself in place of $j$, with Step 2:

$$
(\mathbf{L}^{\mathcal{S}})_{ij}=(\mathbf{L})_{ij}-\mathbf{L}_{i\mathcal{S}}(\mathbf{K}_{\mathcal{S}})_{:,j},\qquad
(\mathbf{L}^{\mathcal{S}})_{ii}=(\mathbf{L})_{ii}-\mathbf{L}_{i\mathcal{S}}(\mathbf{K}_{\mathcal{S}})_{:,i}
$$

The first is the paths from $i$ to $j$ less those through $\mathcal{S}$; the second is $i$'s loops less those through $\mathcal{S}$. By the Definition,

$$
a(\mathbf{X};\mathbf{S})_{ij}=\frac{(\mathbf{L}^{\mathcal{S}})_{ij}}{(\mathbf{L}^{\mathcal{S}})_{ii}}=\frac{(\mathbf{L})_{ij}-\mathbf{L}_{i\mathcal{S}}(\mathbf{K}_{\mathcal{S}})_{:,j}}{(\mathbf{L})_{ii}-\mathbf{L}_{i\mathcal{S}}(\mathbf{K}_{\mathcal{S}})_{:,i}}
$$

**In terms of $\mathbf{Y}$.** By the Direct Method, $u(\mathbf{Y})=\operatorname{diag}(\mathbf{L})^{-1}\mathbf{L}$: each row of $\mathbf{L}$ divided by its diagonal entry. With $\mathbf{D}_{\mathcal{S}}$ the diagonal of $\mathbf{L}$ on $\mathcal{S}$,

$$
\mathbf{K}_{\mathcal{S}}=\mathbf{L}_{\mathcal{S}\mathcal{S}}^{-1}\mathbf{L}_{\mathcal{S},:}=\bigl(\mathbf{D}_{\mathcal{S}}^{-1}\mathbf{L}_{\mathcal{S}\mathcal{S}}\bigr)^{-1}\bigl(\mathbf{D}_{\mathcal{S}}^{-1}\mathbf{L}_{\mathcal{S},:}\bigr)=u(\mathbf{Y})_{\mathcal{S}\mathcal{S}}^{-1}\,u(\mathbf{Y})_{\mathcal{S},:}
$$

Only the columns of $\mathbf{K}_{\mathcal{S}}$ outside $\mathcal{S}$ are used, and there $u(\mathbf{Y})_{\mathcal{S},:}$ and $\mathbf{Y}_{\mathcal{S},:}$ agree. For $i\notin\mathcal{S}$, $i\ne j$, also $(\mathbf{L})_{ij}/(\mathbf{L})_{ii}=(\mathbf{Y})_{ij}$ and $\mathbf{L}_{i\mathcal{S}}/(\mathbf{L})_{ii}=\mathbf{Y}_{i\mathcal{S}}$. Dividing the fraction of Step 3 by $(\mathbf{L})_{ii}$ above and below:

$$
\boxed{
\begin{aligned}
\mathbf{K}_{\mathcal{S}}&=u(\mathbf{Y})_{\mathcal{S}\mathcal{S}}^{-1}\,\mathbf{Y}_{\mathcal{S},:}\\[4pt]
a(\mathbf{X};\mathbf{S})_{ij}&=
\begin{cases}
(\mathbf{K}_{\mathcal{S}})_{ij}, & i\in\mathcal{S},\\[6pt]
\dfrac{(\mathbf{Y})_{ij}-\mathbf{Y}_{i\mathcal{S}}(\mathbf{K}_{\mathcal{S}})_{:,j}}{1-\mathbf{Y}_{i\mathcal{S}}(\mathbf{K}_{\mathcal{S}})_{:,i}}, & i\notin\mathcal{S},\ i\ne j.
\end{cases}
\end{aligned}
}
$$

The denominator is $(\mathbf{L}^{\mathcal{S}})_{ii}/(\mathbf{L})_{ii}$. Both count the path of length 0, and $\mathbf{L}^{\mathcal{S}}$ counts fewer loops, so $1\le(\mathbf{L}^{\mathcal{S}})_{ii}\le(\mathbf{L})_{ii}$ and the denominator lies in $(0,1]$. It is below 1 only when $i$ holds itself through an absorbing Parent Entity: that loop is lost, so $i$'s other interests are grossed up, as treasury shares gross up the other holders.

**Why $\mathbf{L}_{\mathcal{S}\mathcal{S}}$ is invertible.** Cut every path between two Entities of $\mathcal{S}$ at its first return to $\mathcal{S}$. Let $\mathbf{F}$ be the sums over the paths of length at least 1 between Entities of $\mathcal{S}$ that pass no Entity of $\mathcal{S}$ in between. A path is either of length 0, or a first piece counted in $\mathbf{F}$ followed by any path, so $\mathbf{L}_{\mathcal{S}\mathcal{S}}=\mathbf{I}+\mathbf{F}\mathbf{L}_{\mathcal{S}\mathcal{S}}$, that is, $(\mathbf{I}-\mathbf{F})\mathbf{L}_{\mathcal{S}\mathcal{S}}=\mathbf{I}$.

**Example, continued.** $\mathcal{S}=\{Q\}$, and $\mathbf{Y}_{PQ}=100\%$, $\mathbf{Y}_{Pj}=90\%$, $\mathbf{Y}_{Qj}=80\%$, $\mathbf{Y}_{QP}=0$.

- $u(\mathbf{Y})_{QQ}=1$, so $(\mathbf{K}_{\mathcal{S}})_{Qj}=80\%$ and $(\mathbf{K}_{\mathcal{S}})_{QP}=0$. $Q$ keeps 80%.
- For $P$: $\dfrac{\mathbf{Y}_{Pj}-\mathbf{Y}_{PQ}(\mathbf{K}_{\mathcal{S}})_{Qj}}{1-\mathbf{Y}_{PQ}(\mathbf{K}_{\mathcal{S}})_{QP}}=\dfrac{90\%-100\%\times80\%}{1-100\%\times0}=10\%$.

**Circular holding.** $i$ holds 60% of $k$, $k$ holds 50% of $i$, $i$ holds 100% of $j$, and $k$ absorbs for $j$. Then $\mathbf{Y}_{ij}=100\%$, $\mathbf{Y}_{ik}=60\%$, $\mathbf{Y}_{kj}=\mathbf{Y}_{ki}=50\%$, and $u(\mathbf{Y})_{kk}=1$.

- $(\mathbf{K}_{\mathcal{S}})_{kj}=(\mathbf{K}_{\mathcal{S}})_{ki}=50\%$. $k$ keeps 50% of $j$, which it holds through $i$.
- For $i$: $\dfrac{100\%-60\%\times50\%}{1-60\%\times50\%}=\dfrac{70\%}{70\%}=100\%$.

The 30% subtracted above is the path $i\to k\to i\to j$. The 30% subtracted below is the loop $i\to k\to i$. That path is $i$'s interest in itself, not an interest in $j$ that $k$ holds apart from $i$, so $i$ keeps all of $j$.

# Controlling Interest

The direct and indirect Controlling Interest matrix is the same path closure over the Boolean semiring: $\lor$ in place of $+$, $\land$ in place of $\times$.

## Direct Controlling Matrix

$\mathbf{C}_0$ is an $N\times N$ square matrix for $N$ Entities, with controlling Entities on rows, Entities controlled on columns, and Boolean values as entries. All diagonal entries are `False`.

## Control Validation

$$
\boxed{\mathbf{C}_0^{T}\times\mathbf{1}_N\le\mathbf{1}_N}
$$

Each Entity has at most one direct controller, and there is no circular control.

Let $\mathbf{ce}$, $\mathbf{pe}$, and $\mathbf{group\text{-}upe}$ be $N\times1$ Boolean column vectors identifying CEs, PEs, and the group's UPEs, and let $\mathbf{controllers}:=\mathbf{C}_0^{T}\times\mathbf{1}_N$ count the direct controllers of each Entity.

- **A UPE has no controller:** $\mathbf{controllers}\odot\mathbf{group\text{-}upe}=\mathbf{0}_N$.
- **Every CE other than a UPE has a controller:** $(\mathbf{controllers})_j=1$ wherever $(\mathbf{ce}\land\neg\mathbf{group\text{-}upe})_j$ is `True`.
- **A PE that is not a CE is not controlled by a CE:** $\operatorname{diag}(\mathbf{ce})\times\mathbf{C}_0\times\operatorname{diag}(\mathbf{pe}\land\neg\mathbf{ce})=\mathbf{0}$.

## Closure

Each Entity has at most one controller and control is acyclic, so between two Entities there is at most one chain of control. The Boolean closure therefore equals the same sum over the integers, and it is the ownership function $f$ applied to $\mathbf{C}_0$:

$$
\boxed{\mathbf{C}=f(\mathbf{C}_0)=(\mathbf{I}_N-\mathbf{C}_0)^{-1}-\mathbf{I}_N=\mathbf{C}_0+\mathbf{C}_0^{2}+\cdots}
$$

No chain of control returns to its start, so $\mathbf{L}=(\mathbf{I}_N-\mathbf{C}_0)^{-1}$ has a unit diagonal and the normalization of the [Direct Method](#direct-method) is the identity. Every entry is 0 or 1, and the sum is finite because $\mathbf{C}_0$ has no cycle.

## Several UPEs

A Multi-Parented MNE Group (Article 6.5) is entered as one list of $N$ Entities with one $\mathbf{X}_0$ and one $\mathbf{C}_0$, and $\mathbf{group\text{-}upe}$ marks every UPE. Every formula takes $\mathbf{group\text{-}upe}$ as a vector, so nothing else changes.

An Entity whose Controlling Interests the UPEs hold only together has no single controller, but [Control Validation](#control-validation) requires one. It is entered in $\mathbf{C}_0$ under any one of the UPEs that hold an interest in it, and the choice changes no result: in 3,000 random groups with an Entity held by two UPEs, entering it under one UPE or the other gave the same $\mathbf{Payable}$, Inclusion Ratios and UTPR ratios. A quarter of the random groups of [verify.py](verify.py) have two UPEs.

Filing by several UPEs (Article 6.5.1(g)) is not covered.

# Model Matrices

The model evaluates $f$ once on each of the group's direct matrices:

$$
\boxed{
\mathbf{Y}:=f(\mathbf{X}_0),\qquad
\mathbf{C}:=f(\mathbf{C}_0)
}
$$

These are the direct and indirect Ownership and Controlling Interest matrices imported by the other documents. Documents that need another graph, such as the Profit Ownership Interests of the members, evaluate $f$ on it themselves.

# Group Ownership Graph

Parent Entities, the IIR, the UTPR and Article 7.4 follow interests through the group only. Besides the direct matrices this needs the Entity indicator vectors $\mathbf{ce}$, $\mathbf{ee}$, $\mathbf{ie}$ and $\mathbf{group\text{-}upe}$, and the JV vectors $\mathbf{jv}$, $\mathbf{jvsub}$, $\mathbf{jvmember}$ and the JV Group matrix $\mathbf{J}$ of [Subgroups](<Group.md#jv-groups>).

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

$\mathbf{Y}$ of the [Model Matrices](#model-matrices) is needed first, since the JV Groups are identified from it.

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

It is measured from the reference owners of each Entity, $\mathbf{Ref}$ of [Subgroups](<Group.md#minority-owned-subgroups>): every group UPE for a CE, and the top-level JV for a JV Subsidiary.

The MNE Group's Allocable Share (Article 7.4.4) is the interest of the reference owners in an adjustable Investment Entity, and 1 for every other Entity:

$$
\boxed{
\boldsymbol{\alpha}:=\mathbf{1}_N-\mathbf{ie\text{-}adjustable}+\mathbf{ie\text{-}adjustable}\odot\left((\mathbf{Ref}\odot\mathbf{Y}^{\mathrm{profit}})^{T}\times\mathbf{1}_N\right)
}
$$

- If the UPE holds 100% of a holding company that holds 60% of an Investment Entity, $\alpha=60\%$.
- If the UPE holds 100% of an Investment Entity and half of that interest is under an Article 7.5 election, $\alpha=50\%$.
- The group UPE indicator is used because the UPE remains the reference owner even where it is an Excluded Entity and cannot itself apply the IIR.

$\boldsymbol{\alpha}$ depends on ownership only. [Top-up Tax Calculation](<Top-up Tax Calculation.md>) scales the GloBE Income and the Substance-based Income Exclusion of each Entity by it, and [IIR](<IIR.md#allocation-of-top-up-tax>) and [UTPR](UTPR.md) divide by it. Only the rows of the group UPEs and of the top-level JVs are used.
