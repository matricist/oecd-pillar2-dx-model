# Subsidiary Data Collection Model

Which data the group collects from its subsidiaries for Pillar Two, and how. The calculations are in the [Taxing Rights Model](../Taxing-Rights-Model/Workflow.md) and the [GIR Model](../GIR-Model/Input/Model.md); this model ends where their inputs begin.

Subsidiaries report facts from their accounts and records. They make no GloBE adjustment, election or calculation.

| Level | Collected | Purpose |
| --- | --- | --- |
| [Estimate](#estimate) | Totals from the accounts, payroll costs and tangible assets | Inputs of the [Transitional CbCR Safe Harbour](<../Taxing-Rights-Model/Transitional CbCR Safe Harbours Test.md>) |
| [Full](#full) | Trial balance of each Entity under the group's accounting standard, and the facts behind it | The inputs of the full calculation |

# Subjects

The [Router](Router.md) is where every Entity starts. It asks in general terms whether something exists, and leads from each yes to the document of that subject. Every subject is structured from the general to the specific; each level is a part of the one above and applies only where that exists.

| Level | Asks | Where | Example |
| --- | --- | --- | --- |
| 1 | Does anything of this subject exist? | Router | Do you have any dealings with a group Entity? |
| 2 | Which kind? | Router | Was a price between you changed afterwards? |
| 3, where needed | Which case of it? | Subject document | Was it changed for tax only? |
| Facts | Which one, with whom, on which terms? | Subject document | `trade_terms` |
| Amounts | What was recorded and taxed? | Subject document | `intragroup_trade`, `tax_price_adjustment` |

The subjects are [Entities](Entities.md), [Acquisitions](Acquisitions.md), [Dividends and Shares](<Dividends and Shares.md>), [Tangible Assets](<Tangible Assets.md>), [Payroll](Payroll.md), [Intragroup Transactions](<Intragroup Transactions.md>), [Current Tax](<Current Tax.md>) and [Deferred Tax](<Deferred Tax.md>). The [Trial Balance](<Trial Balance.md>) itself is submitted by every Entity. [Shareholdings](Shareholdings.md) are collected apart, in a file of their own.

Each document states for every table what it is **checked against**, first the accounts, where it has amounts from them, then the evidence behind it:

| Checked against | Meaning |
| --- | --- |
| Accounts | The rows add up to accounts of the trial balance, so nothing recorded is missed; adjustments are a part of the account they name |
| Evidence, such as payroll records, a contract or a return | The rows agree with the source behind them. Where only evidence is named, there is no total to compare with. It often comes from another department than finance. |

[Links](Links.md) shows how the two meet.

The tables are sheets of the reporting package that subsidiaries already submit, so that nothing is asked for twice. [File Set](<File Set.md>) shows the files and when they are submitted. [Entities](Entities.md) and [Shareholdings](Shareholdings.md) are reported once and then only when they change, everything else each year.

Each document has the tables, the specific questions where there are any, the meaning of each column and the checks. The tables stay general: they name no country and no single regime. Cases, examples and what the group decides from them are in guides, so far for [dividends and shares](<Dividends and Shares Guide.md>) and [current tax](<Current Tax Guide.md>).

## Common Columns

| Column | Meaning |
| --- | --- |
| `entity`, `holder`, `payer`, `receiver`, `issuer`, `counterparty`, `seller`, `buyer`, `supplier`, `customer`, `lender`, `borrower`, `lessee` | The company: the group's identifier for a group Entity, otherwise its registered name and country |
| `account` | Code of the account in the Entity's trial balance |
| `share_class` | Shares that carry the same rights and can replace each other. Common and preferred shares are two classes. |

A column is in the model only if a rule uses it, a row cannot be identified without it, or it ties the row to an account. What follows from another column or from the account is not asked for. Amounts are in the currency of the Entity's accounts.

The Fiscal Year is no column of these tables. A package covers one Entity and one year, and states the year once, in [`meta`](<File Set.md#meta-and-answers>). Years that differ from it, such as `tax_year` or `price_year`, are columns of their own.

# Policies

What the group decides before the first request and applies in the same way every year:

| Policy | Decision |
| --- | --- |
| Source | The reporting package for the Consolidated Financial Statements, of which this model is a part. All safe harbour data of an Entity must come from the same accounts (Commentary, Transitional CbCR Safe Harbour, para. 68), and the Country-by-Country Report should use them too. |
| Purchase accounting | Whether any subsidiary's accounts contain it. Such accounts are accepted for the safe harbour only under conditions (paras. 9.3 to 9.5), and the full calculation removes it. |
| Conversion | Who converts the accounts of each Entity to the standard of the Consolidated Financial Statements. The model starts from converted accounts, as in [Trial Balance](<Trial Balance.md#what-is-assumed>). |
| Definitions | What counts as revenue, as payroll cost, as an uncertain tax position, and which local taxes are Covered Taxes |
| Currency | Subsidiaries report in the currency of their accounts; the group sets the exchange rates |
| Responsibility | Who prepares, who reviews, who answers questions, and by when |

# Estimate

The [Router](Router.md) comes first here too. An item that does not exist is reported as zero, not left empty.

| Item | Detail | Where the subsidiary finds it |
| --- | --- | --- |
| Total revenue | One amount | Income statement |
| Profit or loss before income tax | One amount | Income statement |
| Income tax expense | Current and deferred apart | Income statement, tax note |
| Dividends | Whether any was distributed or received; for each: the other Entity, amount, tax withheld, as in [Dividends and Shares](<Dividends and Shares.md>) | Investment income account, dividend resolutions, withholding tax receipts |
| Taxes that are not Covered Taxes | By tax: name, amount included in income tax expense | Tax note, tax accounts |
| Uncertain tax positions | By position: year, amount included in income tax expense | Tax provision working paper |
| Payroll costs | Wages and salaries; benefits, such as health insurance and pension contributions; employer social security contributions and payroll taxes; independent contractors under the group's direction and control. Apart: the part capitalised into tangible assets | Payroll ledger, expense accounts |
| Tangible assets, start and end of the year | Carrying value of land and buildings; machinery and other equipment; natural resources, with government licences to use them; right-of-use assets. Apart: property held for sale, lease or investment | Fixed asset register, lease schedule |
| Employees | Number in full-time equivalents | Payroll records |

- **Dividends** are asked for from both sides. The estimate needs them because a Country-by-Country Report leaves them, and the tax on them, out (OECD, Guidance on the Implementation of Country-by-Country Reporting, questions 7.1 and 7.2). A payment that the paying Entity books as an expense is not reported here (Commentary, Transitional CbCR Safe Harbour, para. 82).
- **Payroll costs and tangible assets** are asked for even where a jurisdiction passes the safe harbour without them, so that the group knows how the substance of each Entity is made up. Employees and assets in another jurisdiction are reported apart, with that jurisdiction (Articles 5.3.3 and 5.3.4).

# Full

Required where a jurisdiction does not qualify for the safe harbour. The group may ask every Entity for it.

## Accounts

| Item | Detail | Where the subsidiary finds it |
| --- | --- | --- |
| [Trial balance](<Trial Balance.md>) | Every account under the group's standard, before closing entries and intra-group eliminations, with its group account | Reporting package |
| Push-down | For every balance sheet account, whether it contains purchase accounting, as in [Acquisitions](Acquisitions.md) | Acquisition file |
| Transfer pricing | For every profit or loss account, whether a price adjustment changed it, in the accounts or for tax only, as in [Intragroup Transactions](<Intragroup Transactions.md>) | Year-end adjustments, tax return |
| Financial statements | The separate financial statements, and the audit report where there is one | Finance team |

## Schedules

| Schedule | One row per | Columns | Used in |
| --- | --- | --- | --- |
| [Entities](Entities.md) | Company, residence, owner, change | Form, activity, currencies, tax numbers, rights of each owner, changes in the year | [Entities](../GIR-Model/Input/Model.md#entities), [TINs](../GIR-Model/Input/Model.md#tins) |
| Subjects | As in the documents under [Subjects](#subjects) | Amounts in the accounts, and the facts behind them | [Items](../GIR-Model/Input/Model.md#items), [Amounts](../GIR-Model/Input/Model.md#amounts), `tax-transfer`, `cross-border` |
| Other income items | Item | The facts behind each adjustment of Article 3.2: stock-based compensation, fair value gains on assets other than shares, disposals of immovable property, fines, prior-year errors, accrued pension expense | [Items](../GIR-Model/Input/Model.md#items) |
| Shipping | Activity | Revenue, costs, payroll, assets and tax, only where there is international shipping | [International Shipping](../GIR-Model/Input/Model.md#international-shipping) |

# Receiving

**Form.** The files, their sheets and the time of each are in [File Set](<File Set.md>), in one template for the whole group. Amounts are in full units of the currency of the accounts, with one sign convention.

**Checks on receipt.** A file that fails one goes back to the subsidiary with the question.

| Check | Shows |
| --- | --- |
| The trial balance adds up to 0 | Accounts are complete |
| Every local account has one group account | Mapping is complete |
| Profit and tax in the trial balance agree with the financial statements | The file and the statements have the same source |
| Every question that applies has an answer, and every no agrees with the accounts | Nothing was overlooked or denied by mistake |
| Schedules add up to their accounts | Schedules are complete |
| Rows agree with the evidence named for their table | The amounts are those of the source |
| Amounts in the accounts and the facts behind them agree, as in [Links](Links.md) | Each amount has a reason, and each fact was recorded or is explained |
| Opening balances equal last year's closing balances | Nothing changed in between |
| Dividends and transactions reported by both Entities agree | Each side confirms the other |
| Large changes from last year have an explanation | Errors that the other checks miss |

**Status.** Each item of each Entity is recorded as reported, estimated, or not available. An estimated item states its method; one that is not available states the reason, who follows it up, and the date it is expected.
