# File Set

In which files the data is submitted, and when, as part of the [Subsidiary Data Collection Model](Model.md). A file is one Excel workbook for one Entity.

# One Package for Accounting and Tax

Subsidiaries already submit a reporting package for the Consolidated Financial Statements. This model does not add a second one: **its sheets are part of that package**. The accounting sheets serve both purposes, the other sheets are added to them, and each value is entered once.

- Where the package already has a sheet for a table of this model, that sheet is used, and columns that it lacks are added to it.
- Where it has only a total, the table of this model takes the place of the total.
- An Entity that does not submit a package, such as one left out of the consolidation, fills in the same sheets.

# Files

| File | When | Filled in by | Content |
| --- | --- | --- | --- |
| **Company File** | Once, before anything else; afterwards only changes | Finance or legal team | Who the company is and how it was acquired |
| **Annual Package** | Each year at closing | Finance team, with payroll and tax | Financial statements, the subjects behind them, and the facts outside them |
| **Tax Return File** | When a return is filed, and at each later assessment | Tax team | The tax sheets of the Annual Package, as filed or assessed |

The [Estimate](Model.md#estimate) needs no file of its own. It uses the first sheets of the Annual Package, marked in the table below, which are ready before the rest.

The accounts and the facts outside them are in one package, since their rows refer to each other: a cost can only name a group of staff that the same package contains.

# Sheets

A sheet holds one table, unless stated otherwise. The columns are those of the table, in the same order.

## Company File

| Sheet | Table | Document |
| --- | --- | --- |
| Company | `entity`, `entity_answer` | [Entities](Entities.md) |
| Residence | `entity_residence` | [Entities](Entities.md) |
| Owners | `entity_owner` | [Entities](Entities.md) |
| Changes | `entity_change` | [Entities](Entities.md) |
| Acquisitions | `acquisition` | [Acquisitions](<Outside Financial Statements/Acquisitions.md>) |

## Annual Package

Sheets marked **E** are also used for the Estimate.

| Sheet | Table | Document |
| --- | --- | --- |
| Cover **E** | `annual_cover` | [Below](#cover) |
| Questions **E** | `dividend_answer`, `share_result_answer`, `tangible_answer`, `payroll_answer`, `intragroup_answer`, `current_tax_answer`, `deferred_tax_answer`, `unrecorded_answer` | The document of each subject; [Links](Links.md) |
| **From the financial statements** | | |
| Trial balance **E** | `trial_balance`, with `balance_account` and `profit_account` on the same lines | [Trial Balance](<Financial Statements/Trial Balance.md>) |
| Push-down | `push_down` | [Push-down Accounting](<Financial Statements/Push-down Accounting.md>) |
| Dividends received **E** | `dividend_received` | [Dividend Income](<Financial Statements/Dividend Income.md>) |
| Dividends distributed **E** | `dividend_distributed` | [Dividend Income](<Financial Statements/Dividend Income.md>) |
| Share gains and losses | `share_result` | [Gains and Losses on Shares](<Financial Statements/Gains and Losses on Shares.md>) |
| Tangible assets **E** | `tangible_asset` | [Tangible Assets](<Financial Statements/Tangible Assets.md>) |
| Asset movements | `tangible_movement` | [Tangible Assets](<Financial Statements/Tangible Assets.md>) |
| Payroll **E** | `payroll_cost` | [Payroll](<Financial Statements/Payroll.md>) |
| Payroll recharges | `payroll_recharge` | [Payroll](<Financial Statements/Payroll.md>) |
| Group trade | `intragroup_trade` | [Intragroup Transactions](<Financial Statements/Intragroup Transactions.md>) |
| Assets sold | `asset_sold` | [Intragroup Transactions](<Financial Statements/Intragroup Transactions.md>) |
| Assets bought | `asset_bought` | [Intragroup Transactions](<Financial Statements/Intragroup Transactions.md>) |
| Group loans | `intragroup_loan` | [Intragroup Transactions](<Financial Statements/Intragroup Transactions.md>) |
| Price adjustments | `price_adjustment` | [Intragroup Transactions](<Financial Statements/Intragroup Transactions.md>) |
| Tax charges **E** | `tax_charge` | [Current Tax](<Financial Statements/Current Tax.md>) |
| Tax payments | `tax_payment` | [Current Tax](<Financial Statements/Current Tax.md>) |
| Tax credits | `tax_credit` | [Current Tax](<Financial Statements/Current Tax.md>) |
| Deferred tax **E** | `deferred_tax` | [Deferred Tax](<Financial Statements/Deferred Tax.md>) |
| Deferred tax movements | `deferred_tax_movement` | [Deferred Tax](<Financial Statements/Deferred Tax.md>) |
| **Outside the financial statements** | | |
| Share rights | `share_rights` | [Shareholdings](<Outside Financial Statements/Shareholdings.md>) |
| Share movements | `share_movement` | [Shareholdings](<Outside Financial Statements/Shareholdings.md>) |
| Asset use **E** | `asset_use` | [Asset Use](<Outside Financial Statements/Asset Use.md>) |
| Assets leased out | `asset_leased_out` | [Asset Use](<Outside Financial Statements/Asset Use.md>) |
| Staff **E** | `staff_group` | [Staff](<Outside Financial Statements/Staff.md>) |
| Trade terms | `trade_terms` | [Intragroup Contracts](<Outside Financial Statements/Intragroup Contracts.md>) |
| Transfer contracts | `transfer_contract` | [Intragroup Contracts](<Outside Financial Statements/Intragroup Contracts.md>) |
| Loan contracts | `loan_contract` | [Intragroup Contracts](<Outside Financial Statements/Intragroup Contracts.md>) |
| Tax sheets | As in the Tax Return File, with the figures used for closing | [Tax Returns](<Outside Financial Statements/Tax Returns.md>) |

## Tax Return File

| Sheet | Table | Document |
| --- | --- | --- |
| Tax return | `tax_return` | [Tax Returns](<Outside Financial Statements/Tax Returns.md>) |
| Credit terms | `credit_terms` | [Tax Returns](<Outside Financial Statements/Tax Returns.md>) |
| Tax losses | `tax_loss` | [Tax Returns](<Outside Financial Statements/Tax Returns.md>) |
| Tax on dividends | `dividend_taxation` | [Tax Returns](<Outside Financial Statements/Tax Returns.md>) |
| Tax on group loans | `loan_taxation` | [Tax Returns](<Outside Financial Statements/Tax Returns.md>) |
| Tax value of assets | `asset_taxation` | [Tax Returns](<Outside Financial Statements/Tax Returns.md>) |
| Price adjustments for tax | `tax_price_adjustment` | [Tax Returns](<Outside Financial Statements/Tax Returns.md>) |

It adds rows to `tax_return` and replaces those of the other sheets.

## From the Consolidation

Entries on tangible assets that exist only in the consolidation are not asked from subsidiaries. The group's accounting team takes them from there, as described in [Tangible Assets](<Financial Statements/Tangible Assets.md#what-the-group-decides>).

# Cover

```sql
CREATE TABLE annual_cover (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  year_start        DATE    NOT NULL,
  year_end          DATE    NOT NULL,
  company_changed   BOOLEAN NOT NULL,
  debt_released     BOOLEAN NOT NULL,
  preparer          TEXT    NOT NULL,
  reviewer          TEXT    NOT NULL,
  submitted_on      DATE    NOT NULL,
  PRIMARY KEY (entity, fiscal_year),
  FOREIGN KEY (entity) REFERENCES entity,
  CHECK (year_end > year_start),
  CHECK (preparer <> reviewer)
);
```

| Column | Meaning |
| --- | --- |
| `year_start`, `year_end` | First and last day of the year, or of the part of it in which the Entity belonged to the group |
| `company_changed` | Whether anything in the Company File changed during the year. If yes, that file is submitted again with the changes. |
| `debt_released` | Whether a debt of the Entity was released or forgiven. If yes, the group asks for the agreement. |

The entity and the year are entered on the cover only; the other sheets take them from there.

# Rules for All Files

- A sheet whose question was answered with no stays empty. It is not deleted.
- Columns with a fixed set of values offer them as a list. References to another sheet, such as a group of staff or an account, are also chosen from a list.
- Keys keep their names from year to year. The group sends the new Annual Package with last year's names and closing balances filled in.
- **First year.** The Annual Package also contains what is asked for once: transfers of assets before the Transition Year ([Intragroup Transactions](<Financial Statements/Intragroup Transactions.md#what-the-group-decides>)) and the transaction dates of deferred tax items ([Deferred Tax](<Financial Statements/Deferred Tax.md#what-the-group-decides>)).
