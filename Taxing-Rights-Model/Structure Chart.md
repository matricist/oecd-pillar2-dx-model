This document defines how the control structure of a group is drawn as a chart: which Entities appear, which lines join them, and where each Entity stands. It reads the Controlling Interest matrices of [Ownership Interest](<Ownership Interest.md#controlling-interest>) and changes no result of any other document. Notation is that of [Notation](Notation.md).

# Inputs

- $\mathbf{C}_0$ and $\mathbf{C}=f(\mathbf{C}_0)$: the direct and the direct and indirect Controlling Interest matrices of the [Model Matrices](<Ownership Interest.md#model-matrices>). Each Entity has at most one direct controller and control is acyclic, so $\mathbf{C}_0$ is a forest.
- $\mathbf{s}$: an $N\times1$ Boolean vector selecting the Entities to show.
- $\Delta x,\ \Delta y>0$: the spacing between levels and between leaves.
- An ordering rule for Entities that share a controller: by index, or by depth (deepest first).
- A direction: horizontal (levels run along $x$) or vertical (levels run along $y$).

# Selection

An Entity left out of the chart must not cut the chains that run through it. The chart therefore selects from the closure and then reduces it again to direct lines:

$$
\boxed{
\begin{aligned}
\mathbf{C}^{s}&:=\operatorname{diag}(\mathbf{s})\times\mathbf{C}\times\operatorname{diag}(\mathbf{s})\\
\mathbf{C}_0^{s}&:=\mathbf{C}^{s}\land\neg\left(\mathbf{C}^{s}\times\mathbf{C}^{s}\right)
\end{aligned}
}
$$

over the Boolean semiring. $(\mathbf{C}_0^{s})_{ij}$ is `True` iff $i$ controls $j$ and no selected Entity stands between them. $\mathbf{C}^{s}$ is again the closure of $\mathbf{C}_0^{s}$, and $\mathbf{C}_0^{s}$ again has at most one `True` per column, so the selected Entities form a forest.

A line that exists only because Entities between its ends were left out is

$$
\mathbf{E}^{\mathrm{eff}}:=\mathbf{C}_0^{s}\land\neg\mathbf{C}_0,
$$

which a chart may draw differently from a direct line. With $\mathbf{s}=\mathbf{1}_N$, $\mathbf{C}_0^{s}=\mathbf{C}_0$ and $\mathbf{E}^{\mathrm{eff}}=\mathbf{0}$.

The rest of this document drops the rows and columns outside $\mathbf{s}$ and writes $\mathbf{C}_0$ and $\mathbf{C}$ for $\mathbf{C}_0^{s}$ and $\mathbf{C}^{s}$ on the $M$ selected Entities.

# Node Attributes

Three vectors place every Entity. Each is read from the matrices in one step.

Selection is taken over the Boolean semiring; here $\mathbf{C}_0$ and $\mathbf{C}$ are read as 0/1 matrices over the integers, so that products count. Between two Entities there is at most one chain of control, so the integer closure of $\mathbf{C}_0$ is again $\mathbf{C}$, as in [Closure](<Ownership Interest.md#closure>).

**Level:** the number of Entities that control $j$, directly or indirectly. Roots have level 0.

$$
\boxed{\boldsymbol{\ell}:=\mathbf{C}^{T}\times\mathbf{1}_M}
$$

Since there is one chain of control between two Entities, $\ell_j-\ell_i$ is the length of the chain from $i$ to $j$ whenever $(\mathbf{C})_{ij}$ is `True`.

**Leaf count:** the number of leaves at or below each Entity, which is the vertical room its subtree needs.

$$
\boxed{
\begin{aligned}
\mathbf{leaf}&:=\left(\mathbf{C}_0\times\mathbf{1}_M=\mathbf{0}_M\right)\\
\boldsymbol{\tau}&:=\left(\mathbf{I}_M+\mathbf{C}\right)\times\mathbf{leaf}
\end{aligned}
}
$$

A leaf counts itself, so $\tau_i\ge1$. $\boldsymbol{\tau}$ is also the fixed point of $\boldsymbol{\tau}\leftarrow\max(\mathbf{C}_0\times\boldsymbol{\tau},\ \mathbf{1}_M)$ started from $\mathbf{1}_M$: an Entity with children needs the room of its children, and a leaf needs one row.

**Depth:** the number of levels in the subtree of each Entity, itself included.

$$
\boxed{
d_i:=1+\max_j\,(\mathbf{I}_M+\mathbf{C})_{ij}\,(\ell_j-\ell_i)
}
$$

A leaf has depth 1. $\mathbf{d}$ is also the fixed point of $d_i\leftarrow1+\max_{j:(\mathbf{C}_0)_{ij}}d_j$, with the maximum over an empty set read as 0. Depth is used only to order Entities.

# Order

Let $p(j)$ be the controller of $j$: the row of the one `True` in column $j$ of $\mathbf{C}_0$, or none for a root. Within each level the Entities are ordered by, in turn:

1. at level 0, roots with children before roots without them, so isolated Entities fall to the end;
2. the index of $p(j)$, so the children of one controller stand together;
3. the ordering rule: the index of $j$, or $d_j$ from largest to smallest.

Write $k\prec j$ when $k$ comes before $j$ in this order.

# Coordinates

The level fixes one coordinate. The other gives every subtree a band of $\tau_i\,\Delta y$ and stacks the bands of siblings in order:

$$
\boxed{
\begin{aligned}
x_j&:=\ell_j\,\Delta x\\
y_j&:=y_{p(j)}+\Delta y\sum_{k\prec j,\ p(k)=p(j)}\tau_k
\end{aligned}
}
$$

For a root, $y_{p(j)}$ is read as 0 and the sum runs over the roots before $j$. The $y$ coordinates are therefore filled level by level from the roots down.

In the vertical direction $x$ and $y$ are exchanged.

## Properties

- **Bands:** the subtree of $i$ lies in $[y_i,\ y_i+\tau_i\,\Delta y)$, and the bands of two siblings do not overlap. No two Entities share a position.
- **Alignment:** an Entity stands level with its first child, $y_i=y_j$ for the first $j$ with $p(j)=i$, so every chain read down the first children is a straight line.
- **Extent:** the chart is $\max_j\ell_j\,\Delta x$ wide and $\Delta y\sum_{\text{roots}}\tau_i$ tall in the horizontal direction.

# Example

$\mathbf{C}_0$ for five Entities: UPE A controls B and C, B controls D and E.

$$
\mathbf{C}_0=\begin{pmatrix}0&1&1&0&0\\0&0&0&1&1\\0&0&0&0&0\\0&0&0&0&0\\0&0&0&0&0\end{pmatrix},\qquad
\boldsymbol{\ell}=\begin{pmatrix}0\\1\\1\\2\\2\end{pmatrix},\quad
\boldsymbol{\tau}=\begin{pmatrix}3\\2\\1\\1\\1\end{pmatrix},\quad
\mathbf{d}=\begin{pmatrix}3\\2\\1\\1\\1\end{pmatrix}
$$

Ordered by index, with $\Delta x=\Delta y=1$:

| Entity | $x$ | $y$ |
| --- | --- | --- |
| A | 0 | 0 |
| B | 1 | 0 |
| C | 1 | 2 |
| D | 2 | 0 |
| E | 2 | 1 |

B takes the band $[0,2)$ for D and E, so C starts at 2. Selecting only A, D and E gives $\mathbf{C}_0^{s}$ with A controlling D and E directly, and both lines are in $\mathbf{E}^{\mathrm{eff}}$.
