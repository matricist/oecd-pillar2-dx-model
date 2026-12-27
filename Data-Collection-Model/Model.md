# Subsidiary Data Collection Model

Which data the group collects from its subsidiaries for Pillar Two, and how. The calculations are in the [Taxing Rights Model](../Taxing-Rights-Model/Workflow.md) and the [GIR Model](../GIR-Model/Input/Model.md); this model ends where their inputs begin.

Subsidiaries report facts from their accounts and records. They make no GloBE adjustment, election or calculation.

| Level | Collected | Purpose |
| --- | --- | --- |
| [Estimate](#estimate) | Totals from the accounts, payroll costs and tangible assets | Inputs of the [Transitional CbCR Safe Harbour](<../Taxing-Rights-Model/Transitional CbCR Safe Harbours Test.md>) |
| [Full](#full) | Trial balance, conversion entries and schedules | Separate financial statements of each Entity under the group's accounting standard, and the inputs of the full calculation |

# Subjects

Each subject starts from accounts of the trial balance and follows them to the facts behind them. Its rows add up to those accounts, so nothing recorded is missed. Each document has the questions, the tables, the meaning of each column and the checks.

| Subject | Starts from | Leads to |
| --- | --- | --- |
| [Push-down Accounting](<Push-down Accounting.md>) | Every balance sheet account | Acquisitions, effect on profit |
| [Dividend Income](<Dividend Income.md>) | Dividend income | [Shareholdings](Shareholdings.md), tax on the dividend |
| [Gains and Losses on Shares](<Gains and Losses on Shares.md>) | Fair value changes, equity method, impairment, sales | [Shareholdings](Shareholdings.md) |
| [Tangible Assets](<Tangible Assets.md>) | Property, plant and equipment, right-of-use assets | Revaluation, Substance-based Income Exclusion |
| [Payroll](Payroll.md) | Staff costs, in expenses and in assets | Staff, place of work, Substance-based Income Exclusion |
| [Intragroup Transactions](<Intragroup Transactions.md>) | Accounts with group Entities; every profit or loss account for price adjustments | Prices, asset transfers, loans |
| [Current Tax](<Current Tax.md>) | Current tax expense | Income taxed, payments, credits, tax return |
| [Deferred Tax](<Deferred Tax.md>) | Deferred tax expense, assets and liabilities | Temporary differences, tax losses |

The two on dividends and shares have a [Guide](<Dividends and Shares Guide.md>) on what to report in which case and what the group decides from it. The others are drafts without a guide.

## Common Columns

| Column | Meaning |
| --- | --- |
| `entity`, `holder`, `payer`, `receiver`, `issuer`, `counterparty`, `seller`, `buyer`, `lender`, `borrower`, `lessee` | The company: the group's identifier for a group Entity, otherwise its registered name and country |
| `fiscal_year` | The year in whose accounts the reporting Entity records the row |
| `account` | Code of the account in the Entity's trial balance |
| `currency` | Currency of the amounts in the row. A table without this column is in the currency of the Entity's accounts. |
| `share_class` | Shares that carry the same rights and can replace each other. Common and preferred shares are two classes. |

# Policies

What the group decides before the first request and applies in the same way every year:

| Policy | Decision |
| --- | --- |
| Source | For each Entity, whether the data comes from its **reporting package**, the accounts it submits for the Consolidated Financial Statements, or from its **separate financial statements**. All safe harbour data of an Entity must come from the same one (Commentary, Transitional CbCR Safe Harbour, para. 68), and the Country-by-Country Report should use it too. |
| Purchase accounting | Whether any subsidiary's accounts contain it. Such accounts are accepted for the safe harbour only under conditions (paras. 9.3 to 9.5), and the full calculation removes it. |
| Conversion | At which level the accounts are converted to the standard of the Consolidated Financial Statements: by each Entity, or by the group on a total. See [Conversion](#conversion). |
| Definitions | What counts as revenue, as payroll cost, as an uncertain tax position, and which local taxes are Covered Taxes |
| Currency | Subsidiaries report in the currency of their accounts; the group sets the exchange rates |
| Responsibility | Who prepares, who reviews, who answers questions, and by when |

# Estimate

Every Entity reports every item. An item that does not exist is reported as zero, not left empty.

| Item | Detail | Where the subsidiary finds it |
| --- | --- | --- |
| Total revenue | One amount | Income statement |
| Profit or loss before income tax | One amount | Income statement |
| Income tax expense | Current and deferred apart | Income statement, tax note |
| Dividends | Whether any was distributed or received; for each: the other Entity, amount, tax withheld, as in [Dividend Income](<Dividend Income.md>) | Investment income account, dividend resolutions, withholding tax receipts |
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
| Trial balance | Every account with its code, name, opening balance, movement and closing balance, before closing entries and intra-group eliminations | General ledger |
| Account mapping | The group account of each local account | Mapping of the reporting package, or made once with the group |
| Conversion entries | Each difference from the standard of the Consolidated Financial Statements, as in [Conversion](#conversion) | Conversion working papers, of the Entity or of the group |
| Push-down | For every balance sheet account, whether it contains purchase accounting, as in [Push-down Accounting](<Push-down Accounting.md>) | Acquisition file |
| Transfer pricing | For every profit or loss account, whether a price adjustment changed it, in the accounts or for tax only, as in [Intragroup Transactions](<Intragroup Transactions.md>) | Year-end adjustments, tax return |
| Financial statements | The separate financial statements, and the audit report where there is one | Finance team |

## Conversion

Trial balance and conversion entries together give separate financial statements under the group's standard. An Entity whose reporting package already uses that standard has no conversion entries to report.

Income is determined for each Entity under the standard of the Consolidated Financial Statements (Article 3.1.2). An item recorded only in the consolidated accounts must be traced to its Entity (Commentary on Article 3.1.2, para. 3; Commentary on Article 4.4.1, para. 71.1). Where the group converts a total, the conversion entries are therefore collected from the group's accounting team, broken down:

| Column | Content |
| --- | --- |
| Topic | The difference between the standards, such as leases, development costs or pensions |
| Entity | The Entity whose transaction or balance the entry concerns |
| Accounts and amount | As in the consolidated accounts |
| Deferred tax | On the entry, at the rate of the Entity |
| Kind | Permanent or timing difference |

The entries of all Entities add up to the entry on the total. A remainder that belongs to no Entity is listed with its reason.

Where it is not reasonably practicable to determine an Entity's income under that standard, Article 3.1.3 allows the standard of its own accounts if it is an accepted one, the accounts are reliable, and permanent differences above EUR 1 million are conformed. The Entity's file then holds the reason and the list of permanent differences.

## Schedules

| Schedule | One row per | Columns | Used in |
| --- | --- | --- | --- |
| Entity | Entity and owner | Name, tax identification numbers, jurisdiction, legal form, direct interest, date and content of changes in the year | [Entities](../GIR-Model/Input/Model.md#entities), [TINs](../GIR-Model/Input/Model.md#tins) |
| [Current tax](<Current Tax.md>) | Tax, year and income it was charged on | Amount, account, uncertain or not, payments, credits, tax return | [Items](../GIR-Model/Input/Model.md#items), `tax-transfer` |
| [Deferred tax](<Deferred Tax.md>) | Temporary difference | Balances, movements by reason, tax rate, unrecorded amount, tax losses | [Items](../GIR-Model/Input/Model.md#items) |
| [Dividend income](<Dividend Income.md>) | Dividend | Payer, amount, tax withheld, tax treatment | [Items](../GIR-Model/Input/Model.md#items), `tax-transfer` |
| [Gains and losses on shares](<Gains and Losses on Shares.md>) | Holding and kind | Amount, account, in profit or loss or not | [Items](../GIR-Model/Input/Model.md#items) |
| [Shareholdings](Shareholdings.md) | Holding | Rights, purchases, sales | [Items](../GIR-Model/Input/Model.md#items) |
| [Tangible assets](<Tangible Assets.md>) | Group of assets | Carrying value, use, place, revaluation, movements | [Amounts](../GIR-Model/Input/Model.md#amounts), [Items](../GIR-Model/Input/Model.md#items) |
| [Transactions with the group](<Intragroup Transactions.md>) | Counterparty and kind, asset, loan | Amount, account, price method, tax adjustments | [Items](../GIR-Model/Input/Model.md#items), `cross-border` |
| Other income items | Item | The facts behind each adjustment of Article 3.2: stock-based compensation, fair value gains on assets other than shares, disposals of immovable property, fines, prior-year errors, accrued pension expense | [Items](../GIR-Model/Input/Model.md#items) |
| [Payroll](Payroll.md) | Staff group, account and kind | Cost, where recorded, place of work, full-time equivalents, recharges | [Amounts](../GIR-Model/Input/Model.md#amounts) |
| Shipping | Activity | Revenue, costs, payroll, assets and tax, only where there is international shipping | [International Shipping](../GIR-Model/Input/Model.md#international-shipping) |

# Receiving

**Form.** One file per Entity and Fiscal Year, in one template for the whole group. Amounts are in full units of the currency of the accounts, with one sign convention. The file names its source, preparer, reviewer and date.

**Checks on receipt.** A file that fails one goes back to the subsidiary with the question.

| Check | Shows |
| --- | --- |
| Trial balance and conversion entries each balance | Accounts are complete |
| Conversion entries of all Entities add up to those in the consolidated accounts | Conversion is fully traced |
| Every local account has one group account | Mapping is complete |
| Profit and tax in the trial balance agree with the financial statements | The file and the statements have the same source |
| Schedules add up to their accounts | Schedules are complete |
| Opening balances equal last year's closing balances | Nothing changed in between |
| Dividends and transactions reported by both Entities agree | Each side confirms the other |
| Large changes from last year have an explanation | Errors that the other checks miss |

**Status.** Each item of each Entity is recorded as reported, estimated, or not available. An estimated item states its method; one that is not available states the reason, who follows it up, and the date it is expected.
