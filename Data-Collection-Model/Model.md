# Subsidiary Data Collection Model

How the data that each subsidiary reports becomes the input of the [Taxing Rights Model](../Taxing-Rights-Model/Workflow.md) and of the [GIR Model](../GIR-Model/Input/Model.md). Notation is that of [Notation](../Taxing-Rights-Model/Notation.md). Subsidiaries report facts from their accounts; the group makes every GloBE calculation.

Data is collected at two levels:

| Level | Reported | Answers |
| --- | --- | --- |
| [Estimate](#estimate) | Totals, payroll costs and tangible assets | Which jurisdictions are likely to pass the [Transitional CbCR Safe Harbour](<../Taxing-Rights-Model/Transitional CbCR Safe Harbours Test.md>) |
| [Full](#full) | Trial balance, conversion entries and schedules | The Entity's separate financial statements under the group's accounting standard, and its GloBE inputs |

# Policies

What the group decides once, before the first request, and applies in the same way every year:

| Policy | Decision |
| --- | --- |
| Source | For each Entity, one source for all its Estimate data and for the Country-by-Country Report: its **reporting package**, the accounts it submits for the Consolidated Financial Statements, or its **separate financial statements** (Commentary, Transitional CbCR Safe Harbour, paras. 9 and 68). An Entity that mixes the two disqualifies its Tested Jurisdiction. |
| Purchase accounting | Whether any subsidiary's accounts contain it, since such accounts qualify only under conditions (paras. 9.3 to 9.5) |
| Definitions | What counts as revenue, as an uncertain tax position, as a Covered Tax for each local tax, and as payroll cost |
| Exchange rates | Which rate translates which amount |
| Responsibility | Who reports, who reviews, and by when |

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
| $\mathbf{Pay}$ | Payroll costs, one column each: wages and salaries; benefits such as health insurance and pension contributions; employer social security contributions and payroll taxes; independent contractors under the group's direction and control |
| $\mathbf{pay\text{-}cap}$ | Part of $\mathbf{Pay}$ capitalised into tangible assets of $\mathbf{Tan}$ |
| $\mathbf{Tan}_{0},\mathbf{Tan}_{1}$ | Carrying value of tangible assets at the start and at the end of the year, one column each: land and buildings; machinery and other equipment; natural resources, with government licences to use them; right-of-use assets. Without property held for sale, lease or investment |
| $\mathbf{emp}$ | Number of employees |
| $\mathbf{fx}$ | Rate into the presentation currency, set by the group |

$\mathbf{Pay}$ and $\mathbf{Tan}$ cover employees and assets in the Entity's own jurisdiction (Articles 5.3.3 and 5.3.4); those elsewhere, and those of International Shipping, are reported apart. Every Entity reports them, also where its jurisdiction passes without them: the columns show how its substance is made up, and the Full level needs the same data.

## Output

$$
\begin{aligned}
\mathbf{rev}&:=\mathbf{fx}\odot(\mathbf{rev}^{0}-\mathbf{div})\\
\mathbf{pbt}&:=\mathbf{fx}\odot(\mathbf{pbt}^{0}-\mathbf{div})\\
\mathbf{tax}&:=\mathbf{fx}\odot(\mathbf{tax}^{0}-\mathbf{div\text{-}tax}-\mathbf{tax\text{-}out})\\
\mathbf{sbie}&:=\mathbf{fx}\odot\left(\rho_{p}\,(\mathbf{Pay}\times\mathbf{1}-\mathbf{pay\text{-}cap})+\tfrac{1}{2}\rho_{t}\,(\mathbf{Tan}_{0}+\mathbf{Tan}_{1})\times\mathbf{1}\right)
\end{aligned}
$$

A Country-by-Country Report leaves dividends from other Constituent Entities out of revenue and profit (OECD, Guidance on the Implementation of Country-by-Country Reporting, question 7.1), and the tax on them out of tax (question 7.2). An intra-group payment that the payer books as an expense is not in $\mathbf{div}$: it stays in (Commentary, Transitional CbCR Safe Harbour, para. 82).

$\rho_{p}$ and $\rho_{t}$ are the rates of the Fiscal Year (Article 9.2): 9.4% and 7.4% for years beginning in 2026, 9.2% and 7.2% for 2027.

## Result

All three tests of the [safe harbour](<../Taxing-Rights-Model/Transitional CbCR Safe Harbours Test.md#calculation>) can be made. The Full level is needed for the Tested Jurisdictions that fail them all or are already out:

$$
\mathbf{full}:=\neg\mathbf{pass}\lor\mathbf{once\text{-}out}
$$

## Limits

- An estimate from one [source](#policies) does not show the result of a Country-by-Country Report made from the other.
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
| Substance | As at the [Estimate](#input) level, by jurisdiction where some are elsewhere | $\mathbf{payroll},\mathbf{tangible},\mathbf{emp},\mathbf{tan}$ |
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
