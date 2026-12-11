Ideas for computing the Taxing Rights Model efficiently. None of them changes a result: each computes exactly what the defining documents specify. Notation is that of [Notation](Notation.md).

# Ownership Interest

## Direct and Indirect Ownership

$\mathbf{L}$ is never formed as an explicit inverse. It is the unique solution of

$$
\mathbf{L}=\mathbf{I}_N+\mathbf{L}\mathbf{X}_0,
$$

whose column $j$ reads $\mathbf{L}_{:,j}=\mathbf{e}_j+\sum_k\mathbf{L}_{:,k}(\mathbf{X}_0)_{kj}$. Column $j$ depends only on the columns of $j$'s direct owners, so the columns can be filled from the top of the ownership graph down.

1. **Decompose:** Treat $(\mathbf{X}_0)_{ij}>0$ as an edge $i\to j$ and split the graph into strongly connected components (SCCs). A component is cyclic if it has more than one Entity or a treasury-share self-loop.
2. **Order:** Sort the components topologically, owners first. Every owner of a component outside it is then already solved.
3. **Solve each component $C$:** With $P$ the Entities outside $C$,

   $$
   \mathbf{L}_{:,C}(\mathbf{I}-(\mathbf{X}_0)_{CC})=\mathbf{I}_{:,C}+\mathbf{L}_{:,P}(\mathbf{X}_0)_{PC}.
   $$

   - Single Entity, no self-loop: the column formula above. No solve.
   - Single Entity with treasury shares $(\mathbf{X}_0)_{jj}$: as above, divided by $1-(\mathbf{X}_0)_{jj}$.
   - Cyclic component: one LU factorisation of the $|C|\times|C|$ matrix $\mathbf{I}-(\mathbf{X}_0)_{CC}$, reused for every row.
4. **Normalize:** apply the [Direct Method](<Ownership Interest.md#direct-method>) to $\mathbf{L}$.

**Validation comes free.** $\mathbf{I}_N-\mathbf{X}_0$ is singular exactly when some $\mathbf{I}-(\mathbf{X}_0)_{CC}$ is, so the invertibility condition is checked component by component: a singular local LU identifies the closed set of Entities that no one outside owns.

**Cost.** Dense LU costs $O(N^3)$. Here the cost is $O\bigl(\sum_C|C|^3\bigr)$ for the cyclic components plus propagation, which is linear in the number of edges times the number of ancestors per column. Column $j$ of $\mathbf{L}$ is nonzero only on $j$ and its direct and indirect owners, so $\mathbf{L}$ and $\mathbf{Y}$ stay sparse. Group structures are mostly trees with a few small cycles, so in practice this is close to linear.

## Row Calculation

Row $i$ of $f(\mathbf{A})$ needs one row of $\mathbf{L}=(\mathbf{I}_N-\mathbf{A})^{-1}$. The row $\mathbf{r}_i:=\mathbf{e}_i^{T}\mathbf{L}$ is the solution of

$$
\mathbf{r}_i=\mathbf{e}_i^{T}+\mathbf{r}_i\mathbf{A},
$$

and

$$
\boxed{
f(\mathbf{A})_{i,:}=\frac{\mathbf{r}_i-\mathbf{e}_i^{T}}{(\mathbf{r}_i)_i}
}
$$

$(\mathbf{r}_i)_j$ depends only on the entries for $j$'s direct owners, so the row is filled from $i$ down through its direct and indirect subsidiaries, in the topological order of the strongly connected components, with a local solve for each cyclic component. Entities that $i$ does not hold are never visited.

## Absorbing Parent Entities

Compute $\mathbf{Y}$ once. Group the columns by their absorbing set $\mathcal{S}$. For each group, factorize the $|\mathcal{S}|\times|\mathcal{S}|$ matrix $g(\mathbf{Y})_{\mathcal{S}\mathcal{S}}$ once and compute $\mathbf{N}_{\mathcal{S}}$ for the columns of the group and the rows that need a denominator. Each remaining cell then costs $|\mathcal{S}|$ multiplications.

## Controlling Interest

$\mathbf{C}$ is computed like $\mathbf{L}$ in [Direct and Indirect Ownership](#direct-and-indirect-ownership): the control graph has no cyclic component, so every column is filled by propagation alone.

## MNE Group's Allocable Share

Only the rows of the group UPEs and of the top-level JVs are used, each a [Row Calculation](#row-calculation) with $\mathbf{A}=\mathbf{X}^{\mathrm{profit}}$.

# Subgroups

$\mathbf{upe\text{-}ownership}$ uses only the group UPE rows of $\mathbf{Y}$, and $\mathbf{ref\text{-}ownership}$ only those and the top-level JV rows. Where $\mathbf{Y}$ is not otherwise needed in full, these rows can be computed by [Row Calculation](#row-calculation).

# UTPR

$\mathbf{Residual}$ is read from the UPE rows of $\mathbf{H}$, which follow from $\mathbf{Y}$ by the [correction form](<Ownership Interest.md#correction-form>).
