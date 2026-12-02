The Transitional CbCR Safe Harbour applies to a Tested Jurisdiction that passes one of three tests on its Country-by-Country Report figures: the de minimis test, the Simplified ETR test or the routine profits test. A Tested Jurisdiction that once fails to apply it is out for good. Notation is that of [Workflow](<Workflow.md#notation>).

# Inputs

All vectors are indexed by the $N_{\mathrm{TCSH}}$ Entities or the $M_{\mathrm{TCSH}}$ Tested Jurisdictions of the [TCSH Group](<Group.md#tcsh-group>).

| Symbol | Type | Meaning |
| --- | --- | --- |
| $\mathbf{G}_{\mathrm{TCSH}}$ | $\{0,1\}^{M_{\mathrm{TCSH}}\times N_{\mathrm{TCSH}}}$ | Tested Jurisdictions on rows, Entities on columns, from [TCSH Group](<Group.md#tcsh-group>) |
| $\mathbf{rev},\mathbf{pbt},\mathbf{tax}$ | $\mathbb{R}^{N_{\mathrm{TCSH}}}$ | Adjusted CbCR Revenue, Adjusted CbCR PBT, and Adjusted Tax Expense |
| $\mathbf{sbie}$ | $\mathbb{R}_{\ge0}^{N_{\mathrm{TCSH}}}$ | Substance-based Income Exclusion |
| $d_{R},d_{P}$ | $\mathbb{R}$ | De minimis thresholds for revenue and PBT |
| $\tau$ | $[0,1]$ | Simplified ETR threshold of the Fiscal Year |
| $\mathbf{elected},\mathbf{qualified\text{-}cbcr},\mathbf{existed}$ | $\{0,1\}^{M_{\mathrm{TCSH}}}$ | Election made, Qualified CbC Report available, Tested Jurisdiction exists |

# Calculation

**Tested Jurisdiction aggregation**

$$
(\mathbf{r}\;\;\mathbf{p}\;\;\mathbf{t}\;\;\mathbf{s}):=\mathbf{G}_{\mathrm{TCSH}}\times(\mathbf{rev}\;\;\mathbf{pbt}\;\;\mathbf{tax}\;\;\mathbf{sbie})
$$

**Tests**

$$
\begin{aligned}
\mathbf{dm}&:=(\mathbf{r}<d_{R})\land(\mathbf{p}<d_{P})\\
\mathbf{setr}&:=(\mathbf{p}>0)\land(\mathbf{t}\ge\tau\,\mathbf{p})\\
\mathbf{rp}&:=\mathbf{p}\le\mathbf{s}\\
\mathbf{pass}&:=\mathbf{dm}\lor\mathbf{setr}\lor\mathbf{rp}
\end{aligned}
$$

$\mathbf{dm}$ is the de minimis test, $\mathbf{setr}$ the Simplified ETR test, and $\mathbf{rp}$ the routine profits test. A Tested Jurisdiction with $\mathbf{p}\le0$ passes under $\mathbf{rp}$, since $\mathbf{s}\ge0$.

**Application**

For Fiscal Year $y$:

$$
\begin{aligned}
\mathbf{preconditions\text{-}met}_{y}&:=\mathbf{qualified\text{-}cbcr}_{y}\land\neg\mathbf{once\text{-}out}_{y-1}\\
\mathbf{applied}_{y}&:=\mathbf{elected}_{y}\land\mathbf{preconditions\text{-}met}_{y}\land\mathbf{pass}_{y}\\
\mathbf{once\text{-}out}_{y}&:=\mathbf{once\text{-}out}_{y-1}\lor(\mathbf{existed}_{y}\land\neg\mathbf{applied}_{y})
\end{aligned}
$$

$\mathbf{applied}$ identifies the Tested Jurisdictions to which the safe harbour applies. A Tested Jurisdiction that existed but did not apply it can never apply it again. Unrolled, $\mathbf{once\text{-}out}_{y}$ is the running OR of $\mathbf{existed}\land\neg\mathbf{applied}$ over all years up to $y$. It is kept for $\mathbf{tcsh\text{-}key}$ as in [Continuity Across Fiscal Years](<Group.md#continuity-across-fiscal-years>), so a Tested Jurisdiction that first appears starts with `False`.

# Effect

The Top-up Tax of a Tested Jurisdiction to which the safe harbour applies is deemed to be zero (Article 8.2.1). Its Entities are left out of the Top-up Tax calculation:

$$
\boxed{\mathbf{tcsh\text{-}entt}:=\mathbf{G}_{\mathrm{TCSH}}^{T}\times\mathbf{applied}}
$$

over the $N_{\mathrm{TCSH}}$ in-scope Entities, and `False` for every other Entity. The [ETR Calculation Group](<Group.md#etr-calculation-group>) takes these Entities out of its scope. An Investment Entity is outside the TCSH Group, so it is not among them and is calculated in full, whatever the result for its jurisdiction.
