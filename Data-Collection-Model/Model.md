# Subsidiary Data Collection Model

How the data that each subsidiary reports becomes the input of the [Taxing Rights Model](../Taxing-Rights-Model/Workflow.md) and of the [GIR Model](../GIR-Model/Input/Model.md). Notation is that of [Notation](../Taxing-Rights-Model/Notation.md). Subsidiaries report facts from their accounts; the group makes every GloBE calculation.

Data is collected at two levels:

| Level | Reported | Answers |
| --- | --- | --- |
| [Estimate](#estimate) | A few totals from the separate financial statements | Which jurisdictions are likely to pass the [Transitional CbCR Safe Harbour](<../Taxing-Rights-Model/Transitional CbCR Safe Harbours Test.md>) |
| [Full](#full) | Trial balance, conversion entries and schedules | The Entity's separate financial statements under the group's accounting standard, and its GloBE inputs |

# Estimate

## Input

Per Entity, for the Fiscal Year, in the currency of its accounts:

| Symbol | Meaning |
| --- | --- |
| $\mathbf{rev}^{0},\mathbf{pbt}^{0}$ | Total revenue; profit or loss before income tax |
| $\mathbf{tax}^{0}$ | Income tax expense, current and deferred |
| $\mathbf{div}$ | Dividends from other Constituent Entities included in $\mathbf{rev}^{0}$ and $\mathbf{pbt}^{0}$ |
| $\mathbf{div\text{-}tax}$ | Income tax expense on those dividends |
| $\mathbf{tax\text{-}out}$ | Part of $\mathbf{tax}^{0}$ that is not a Covered Tax or relates to an uncertain tax position |
| $\mathbf{fx}$ | Rate into the presentation currency, set by the group |

## Output

$$
\begin{aligned}
\mathbf{rev}&:=\mathbf{fx}\odot(\mathbf{rev}^{0}-\mathbf{div})\\
\mathbf{pbt}&:=\mathbf{fx}\odot(\mathbf{pbt}^{0}-\mathbf{div})\\
\mathbf{tax}&:=\mathbf{fx}\odot(\mathbf{tax}^{0}-\mathbf{div\text{-}tax}-\mathbf{tax\text{-}out})
\end{aligned}
$$

A Country-by-Country Report leaves dividends from other Constituent Entities out of revenue and profit (OECD, Guidance on the Implementation of Country-by-Country Reporting, question 7.1), and the tax on them out of tax (question 7.2). An intra-group payment that the payer books as an expense is not in $\mathbf{div}$: it stays in (Commentary, Transitional CbCR Safe Harbour, para. 82).

## Second Request

The totals decide the de minimis test and the Simplified ETR test, and the routine profits test where there is no profit. With $\mathbf{p}$, $\mathbf{dm}$ and $\mathbf{setr}$ of the [safe harbour test](<../Taxing-Rights-Model/Transitional CbCR Safe Harbours Test.md#calculation>), only these Tested Jurisdictions still need the Substance-based Income Exclusion:

$$
\mathbf{ask}:=(\mathbf{p}>0)\land\neg\mathbf{dm}\land\neg\mathbf{setr}
$$

The Entities $\mathbf{G}_{\mathrm{TCSH}}^{T}\times\mathbf{ask}$ report payroll costs and the carrying value of tangible assets. A Tested Jurisdiction that then fails the routine profits test too, or that is already $\mathbf{once\text{-}out}$, needs the Full level.

## Limits

- All data of an Entity must come from the same Qualified Financial Statements: the accounts used for the consolidation, or separate financial statements under an accepted accounting standard (paras. 9 and 68). An estimate from one source does not show the result of a Country-by-Country Report made from the other.
- A Simplified ETR below the Transition Rate is not a GloBE ETR (para. 20). It says that a calculation is needed, not how much Top-up Tax is due.

# Full

## Input

Entity $i$ has $A_i$ accounts of its own; the group chart has $A$ accounts. Debits are positive, credits negative.

| Symbol | Type | Meaning |
| --- | --- | --- |
| $\mathbf{tb}_i$ | $\mathbb{R}^{A_i}$ | Trial balance before closing entries, under the Entity's own accounting standard |
| $\mathbf{Map}_i$ | $\{0,1\}^{A_i\times A}$ | The group account of each account |
| $\mathbf{conv}_i$ | $\mathbb{R}^{A}$ | Entries that convert the accounts to the standard of the UPE's Consolidated Financial Statements, with their deferred tax |
| $\mathbf{fx}_i$ | $\mathbb{R}_{>0}^{A}$ | Rate of each group account into the presentation currency, set by the group |
| $\mathbf{pl},\mathbf{ct},\mathbf{dt}$ | $\{0,1\}^{A}$ | Group accounts of profit or loss, of current tax expense and of deferred tax expense; $\mathbf{pl}$ includes the other two |

Schedules give what a trial balance does not show:

| Schedule | Content | For |
| --- | --- | --- |
| Entity | Name, TINs, jurisdiction, direct owners and their interests, changes during the year | [Entities](../GIR-Model/Input/Model.md#entities), [TINs](../GIR-Model/Input/Model.md#tins), `change` |
| Current tax | By tax: Covered Tax or not, year it relates to, uncertain positions, tax on income outside profit or loss | $\mathbf{Tax}^{+},\mathbf{Tax}^{-}$, `tax-transfer` |
| Deferred tax | By temporary difference: opening and closing balance, tax rate, unrecognised amounts, expected reversal | $\mathbf{Def}^{+},\mathbf{Def}^{-},\mathbf{Def}^{hi},\mathbf{Def}^{lo}$ |
| Shareholdings | By holding: interest, holding period, dividends, gains and losses | Excluded Dividends and Excluded Equity Gain or Loss in $\mathbf{Inc}^{+},\mathbf{Inc}^{-}$ |
| Other income items | The remaining adjustments of Article 3.2, and transactions with group members at their price | $\mathbf{Inc}^{+},\mathbf{Inc}^{-}$, `cross-border` |
| Substance | Payroll costs, opening and closing carrying value of tangible assets, number of employees, by the jurisdiction where they are | $\mathbf{payroll},\mathbf{tangible},\mathbf{emp},\mathbf{tan}$ |
| Shipping | Only where there is International Shipping Income | [International Shipping](../GIR-Model/Input/Model.md#international-shipping) |

Elections, legislation and balances carried forward are kept by the group, not reported by subsidiaries.

## Output

**Separate financial statements under the group's standard**, before consolidation. Row $i$ of $\mathbf{TB}\in\mathbb{R}^{N\times A}$ is

$$
\boxed{(\mathbf{TB})_{i,:}:=\left(\mathbf{tb}_i^{T}\times\mathbf{Map}_i+\mathbf{conv}_i^{T}\right)\odot\mathbf{fx}_i^{T}}
$$

**Accounting amounts**

$$
\mathbf{fanil}:=-\mathbf{TB}\times\mathbf{pl},\qquad\mathbf{income\text{-}tax}:=\mathbf{TB}\times\mathbf{ct},\qquad\mathbf{defer\text{-}expense}:=\mathbf{TB}\times\mathbf{dt}
$$

Profit before income tax is $\mathbf{fanil}+\mathbf{income\text{-}tax}+\mathbf{defer\text{-}expense}$. The schedules, translated in the same way, give the other atoms, and [Derived Amounts](../GIR-Model/Input/Model.md#derived-amounts) leads from there to GloBE Income and Adjusted Covered Taxes.

- $\mathbf{fanil}$ is taken before intra-group eliminations and without purchase accounting (Commentary on Article 3.1.2, para. 3). Purchase accounting that a subsidiary has pushed down into its accounts is therefore reported apart, so that it can be removed.
- Where conversion is not reasonably practicable, Article 3.1.3 allows the Entity's own standard: it must be an accepted standard and reliable, and permanent differences above EUR 1 million in total must be adjusted (Commentary on Article 3.1.3, paras. 13 to 16). Then $\mathbf{conv}_i$ holds only those adjustments.

## Constraints

| Constraint | Reason |
| --- | --- |
| $\mathbf{1}^{T}\times\mathbf{tb}_i=0$ and $\mathbf{1}^{T}\times\mathbf{conv}_i=0$ | Debits equal credits. |
| $\mathbf{Map}_i\times\mathbf{1}_A=\mathbf{1}_{A_i}$ | Every account has one group account. |
| The profit in $\mathbf{tb}_i$ is that of the Entity's separate financial statements | Nothing is left out. |
| The current and deferred tax schedules add up to $\mathbf{income\text{-}tax}$ and $\mathbf{defer\text{-}expense}$ | The schedules explain the accounts. |
| A dividend or charge between two Entities is reported by both, with the same amount before translation differences | Each side checks the other. |
