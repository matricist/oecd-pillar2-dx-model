# File Set

In which files the data is submitted, by whom and when, as part of the [Subsidiary Data Collection Model](Model.md). A file is one Excel workbook for one Entity.

# Files

| File | When | Filled in by | Content |
| --- | --- | --- | --- |
| **Company File** | Once, before anything else; afterwards only changes | Finance or legal team | Who the company is and how it was acquired |
| **Estimate File** | Each year at closing | Finance team | Totals for the [Estimate](Model.md#estimate) |
| **Annual File** | Each year, once the accounts are final | Finance team, with payroll and tax | Trial balance, the subjects behind it, and the facts outside the accounts |
| **Tax Return File** | When a return is filed, and at each later assessment | Tax team | The tax sheets of the Annual File, as filed or assessed |
| **Conversion File** | Each year, after the Annual File | The group's accounting team, not the subsidiary | Conversion of each Entity to the group's standard, and the entries on tangible assets held in the consolidation |

The accounts and the facts outside them are in one Annual File, since their rows refer to each other: a cost can only name a group of staff that the same file contains.

# Nothing Is Asked Twice

Subsidiaries already submit a reporting package for the Consolidated Financial Statements. What it contains is taken from it, and the files above ask only for the rest. Before the first request, the group compares every column of this model with the package:

| `in_package` | Meaning | What happens |
| --- | --- | --- |
| `same` | The package has the value for each Entity | The group fills it in from the package. The subsidiary does not enter it. |
| `less detail` | The package has a total, but not the breakdown needed here | The group fills in the total, and the subsidiary breaks it down |
| `no` | The package does not have it | The subsidiary enters it |

```sql
CREATE TABLE package_map (
  table_name        TEXT    NOT NULL,
  column_name       TEXT    NOT NULL,
  in_package        TEXT    NOT NULL CHECK (in_package IN ('same', 'less detail', 'no')),
  package_sheet     TEXT    NOT NULL,
  missing_detail    TEXT    NOT NULL,
  PRIMARY KEY (table_name, column_name),
  CHECK ((in_package = 'no') = (package_sheet = 'none')),
  CHECK ((in_package = 'less detail') = (missing_detail <> 'none'))
);
```

`package_sheet` is where the package has the value, and `missing_detail` what has to be added to it, such as the counterparty; `none` if there is nothing.

A package usually overlaps as follows. The actual comparison decides.

| Part of this model | Usually in a reporting package |
| --- | --- |
| Trial balance as recorded, group accounts | Yes |
| Movements of tangible assets | Yes, by class of asset, without revaluations or location |
| Transactions with group Entities | Balances and totals by counterparty, without the price method or tax treatment |
| Current and deferred tax | Totals and main temporary differences, without the tax year, the income taxed or uncertain positions |
| Payroll costs | Totals by expense account, without staff costs recorded in assets |
| Dividends, gains and losses on shares | Partly |
| Push-down, price adjustments by account | Rarely |
| Everything outside the financial statements | Rarely |

- **Totals must agree.** A breakdown adds up to the value from the package. If it does not, the package is corrected, not only the breakdown.
- **A package for a group of companies** counts as `less detail`: this model needs every Entity apart.
- **A value that the package should have** is better added to the package than asked for in a second file, once the group's accounting team agrees.
- **An Entity without a package**, such as one left out of the consolidation, fills in everything itself.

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

## Estimate File

One sheet with the items of the [Estimate](Model.md#estimate).

## Annual File

| Sheet | Table | Document |
| --- | --- | --- |
| Cover | `annual_cover` | [Below](#cover) |
| Questions | `dividend_answer`, `share_result_answer`, `tangible_answer`, `payroll_answer`, `intragroup_answer`, `current_tax_answer`, `deferred_tax_answer`, `unrecorded_answer` | The document of each subject; [Links](Links.md) |
| **From the financial statements** | | |
| Trial balance | `trial_balance` as recorded, with `balance_account` and `profit_account` on the same lines | [Trial Balance](<Financial Statements/Trial Balance.md>) |
| Conversion questions | `conversion_question` | [Trial Balance](<Financial Statements/Trial Balance.md>) |
| Push-down | `push_down` | [Push-down Accounting](<Financial Statements/Push-down Accounting.md>) |
| Dividends received | `dividend_received` | [Dividend Income](<Financial Statements/Dividend Income.md>) |
| Dividends distributed | `dividend_distributed` | [Dividend Income](<Financial Statements/Dividend Income.md>) |
| Share gains and losses | `share_result` | [Gains and Losses on Shares](<Financial Statements/Gains and Losses on Shares.md>) |
| Tangible assets | `tangible_asset` | [Tangible Assets](<Financial Statements/Tangible Assets.md>) |
| Asset movements | `tangible_movement` | [Tangible Assets](<Financial Statements/Tangible Assets.md>) |
| Payroll | `payroll_cost` | [Payroll](<Financial Statements/Payroll.md>) |
| Payroll recharges | `payroll_recharge` | [Payroll](<Financial Statements/Payroll.md>) |
| Group trade | `intragroup_trade` | [Intragroup Transactions](<Financial Statements/Intragroup Transactions.md>) |
| Assets sold | `asset_sold` | [Intragroup Transactions](<Financial Statements/Intragroup Transactions.md>) |
| Assets bought | `asset_bought` | [Intragroup Transactions](<Financial Statements/Intragroup Transactions.md>) |
| Group loans | `intragroup_loan` | [Intragroup Transactions](<Financial Statements/Intragroup Transactions.md>) |
| Price adjustments | `price_adjustment` | [Intragroup Transactions](<Financial Statements/Intragroup Transactions.md>) |
| Tax charges | `tax_charge` | [Current Tax](<Financial Statements/Current Tax.md>) |
| Tax payments | `tax_payment` | [Current Tax](<Financial Statements/Current Tax.md>) |
| Tax credits | `tax_credit` | [Current Tax](<Financial Statements/Current Tax.md>) |
| Deferred tax | `deferred_tax` | [Deferred Tax](<Financial Statements/Deferred Tax.md>) |
| Deferred tax movements | `deferred_tax_movement` | [Deferred Tax](<Financial Statements/Deferred Tax.md>) |
| **Outside the financial statements** | | |
| Share rights | `share_rights` | [Shareholdings](<Outside Financial Statements/Shareholdings.md>) |
| Share movements | `share_movement` | [Shareholdings](<Outside Financial Statements/Shareholdings.md>) |
| Asset use | `asset_use` | [Asset Use](<Outside Financial Statements/Asset Use.md>) |
| Assets leased out | `asset_leased_out` | [Asset Use](<Outside Financial Statements/Asset Use.md>) |
| Staff | `staff_group` | [Staff](<Outside Financial Statements/Staff.md>) |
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

## Conversion File

| Sheet | Table | Document |
| --- | --- | --- |
| Conversion | The submitted `trial_balance` with added accounts and `converted_open`, and `conversion` as one column for each topic | [Trial Balance](<Financial Statements/Trial Balance.md>) |
| Topics | `conversion_topic` | [Trial Balance](<Financial Statements/Trial Balance.md>) |
| Assets in the consolidation | Entries by Entity and `asset_group`: purchase accounting, and profit on sales between group Entities | [Tangible Assets](<Financial Statements/Tangible Assets.md#what-the-group-decides>) |

# Cover

```sql
CREATE TABLE annual_cover (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  year_start        DATE    NOT NULL,
  year_end          DATE    NOT NULL,
  source            TEXT    NOT NULL CHECK (source IN ('reporting package', 'separate financial statements')),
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
| `source` | Accounts from which `recorded_close` in the trial balance is taken |
| `company_changed` | Whether anything in the Company File changed during the year. If yes, that file is submitted again with the changes. |
| `debt_released` | Whether a debt of the Entity was released or forgiven. If yes, the group asks for the agreement. |

The entity and the year are entered on the cover only; the other sheets take them from there.

# Rules for All Files

- A sheet whose question was answered with no stays empty. It is not deleted.
- Columns with a fixed set of values offer them as a list. References to another sheet, such as a group of staff or an account, are also chosen from a list.
- Keys keep their names from year to year. The group sends the new Annual File with last year's names and closing balances filled in.
- **First year.** The Annual File also contains what is asked for once: transfers of assets before the Transition Year ([Intragroup Transactions](<Financial Statements/Intragroup Transactions.md#what-the-group-decides>)) and the transaction dates of deferred tax items ([Deferred Tax](<Financial Statements/Deferred Tax.md#what-the-group-decides>)).
