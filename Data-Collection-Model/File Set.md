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
| **Shareholding File** | Once, when the group asks for it; afterwards only changes | Finance or legal team | Holdings in companies outside the group |
| **Annual Package** | Each year at closing | Finance team, with payroll and tax | Trial balance and all subjects |
| **Tax Return File** | When a return is filed, and at each later assessment | Tax team | The tax sheets of the Annual Package, as filed or assessed |

The [Estimate](Model.md#estimate) needs no file of its own. It uses the sheets of the Annual Package marked in the table below, which are submitted before the rest.

The accounts and the facts behind them are in one package, since their rows refer to each other: a cost can only name a group of staff that the same package contains.

# Sheets

A sheet holds one table, unless stated otherwise. The columns are those of the table, in the same order.

## Company File

| Sheet | Table | Document |
| --- | --- | --- |
| Company | `entity` | [Entities](Entities.md) |
| Residence | `entity_residence` | [Entities](Entities.md) |
| Owners | `share_rights`, with the Entity as issuer | [Shareholdings](Shareholdings.md) |
| Changes | `entity_change` | [Entities](Entities.md) |
| Acquisitions | `acquisition` | [Acquisitions](Acquisitions.md) |

## Shareholding File

The group makes the 10% test from it, for all its Entities together.

| Sheet | Table | Document |
| --- | --- | --- |
| Share rights | `share_rights`, with the Entity as holder | [Shareholdings](Shareholdings.md) |
| Share movements | `share_movement` | [Shareholdings](Shareholdings.md) |

## Annual Package

Sheets marked **E** are also used for the Estimate.

| Sheet | Table | Document |
| --- | --- | --- |
| Meta and answers **E** | `meta`, `answer` | [Below](#meta-and-answers), [Router](Router.md) |
| Push-down | `push_down` | [Acquisitions](Acquisitions.md) |
| Dividends **E** | `dividend` | [Dividends and Shares](<Dividends and Shares.md>) |
| Share gains and losses | `share_result` | [Dividends and Shares](<Dividends and Shares.md>) |
| Asset use **E** | `asset_use` | [Tangible Assets](<Tangible Assets.md>) |
| Tangible assets **E** | `tangible_asset` | [Tangible Assets](<Tangible Assets.md>) |
| Revaluations | `revaluation` | [Tangible Assets](<Tangible Assets.md>) |
| Staff **E** | `staff_group` | [Payroll](Payroll.md) |
| Payroll **E** | `payroll_cost` | [Payroll](Payroll.md) |
| Trade terms | `trade_terms` | [Intragroup Transactions](<Intragroup Transactions.md>) |
| Group trade | `intragroup_trade` | [Intragroup Transactions](<Intragroup Transactions.md>) |
| Transfer contracts | `transfer_contract` | [Intragroup Transactions](<Intragroup Transactions.md>) |
| Asset transfers | `asset_transfer` | [Intragroup Transactions](<Intragroup Transactions.md>) |
| Loan contracts | `loan_contract` | [Intragroup Transactions](<Intragroup Transactions.md>) |
| Group loans | `intragroup_loan` | [Intragroup Transactions](<Intragroup Transactions.md>) |
| Price adjustments | `price_adjustment` | [Intragroup Transactions](<Intragroup Transactions.md>) |
| Tax charges **E** | `tax_charge` | [Current Tax](<Current Tax.md>) |
| Tax payments | `tax_payment` | [Current Tax](<Current Tax.md>) |
| Tax credits | `tax_credit` | [Current Tax](<Current Tax.md>) |
| Deferred tax **E** | `deferred_tax` | [Deferred Tax](<Deferred Tax.md>) |
| Deferred tax movements | `deferred_tax_movement` | [Deferred Tax](<Deferred Tax.md>) |
| Tax sheets | As in the Tax Return File, with the figures used for closing | [Below](#tax-return-file) |
| Trial balance **E** | `trial_balance` | [Trial Balance](<Trial Balance.md>) |

## Tax Return File

| Sheet | Table | Document |
| --- | --- | --- |
| Tax return | `tax_return` | [Current Tax](<Current Tax.md>) |
| Regimes on income of others | `inclusion_regime` | [Current Tax](<Current Tax.md>) |
| Income of others | `attributed_income` | [Current Tax](<Current Tax.md>) |
| Credit terms | `credit_terms` | [Current Tax](<Current Tax.md>) |
| Tax losses | `tax_loss` | [Deferred Tax](<Deferred Tax.md>) |
| Tax on dividends | `dividend_taxation` | [Dividends and Shares](<Dividends and Shares.md>) |
| Tax on group loans | `loan_taxation` | [Intragroup Transactions](<Intragroup Transactions.md>) |
| Tax value of assets | `asset_taxation` | [Intragroup Transactions](<Intragroup Transactions.md>) |
| Price adjustments for tax | `tax_price_adjustment` | [Intragroup Transactions](<Intragroup Transactions.md>) |

It adds rows to `tax_return` and replaces those of the other sheets.

## From the Consolidation

Entries on tangible assets that exist only in the consolidation are not asked from subsidiaries. The group's accounting team takes them from there, as described in [Tangible Assets](<Tangible Assets.md#what-the-group-decides>).

# Meta and Answers

```sql
CREATE TABLE meta (
  entity       TEXT NOT NULL,
  fiscal_year  INTEGER NOT NULL,
  year_start   DATE NOT NULL,
  year_end     DATE NOT NULL,
  PRIMARY KEY (entity),
  FOREIGN KEY (entity) REFERENCES entity,
  CHECK (year_end > year_start)
);

CREATE TABLE answer (
  entity       TEXT NOT NULL,
  question     TEXT NOT NULL,
  answer       BOOLEAN NOT NULL,
  note         TEXT,
  PRIMARY KEY (entity, question),
  FOREIGN KEY (entity) REFERENCES meta
);
```

| Column | Meaning |
| --- | --- |
| `year_start`, `year_end` | First and last day of the year, or of the part of it in which the Entity belonged to the group |
| `question` | Subject and number of the question, as in the [Router](Router.md) and the subject documents, such as `Payroll 1.2`. An answer for each account or regime is in its own table instead, such as `pushed_down`. |
| `note` | What it is, where the answer is yes but nothing is recorded in the accounts |

The meta sheet has one row: which Entity and which year the package is about. No other sheet states the year. The sheet also names the preparer and the reviewer. When packages of several years are stored together, each keeps its own row of `meta`, and the rows of its other sheets are identified by package.

Two questions are asked on the meta sheet itself:

1. Did anything in the **Company File** change during the year? If yes, that file is submitted again with the changes.
2. Was a **debt** of the Entity released or forgiven? If yes, the group asks for the agreement.

# Rules for All Files

- **Answers come first**, in the order of the [Router](Router.md). The other sheets follow from them: where something does not exist, its parts are not answered, and its tables have no rows.
- Columns with a fixed set of values offer them as a list. References to another sheet, such as a group of staff or an account, are also chosen from a list.
- Keys keep their names from year to year. The group sends the new Annual Package with last year's names and closing balances filled in.
- **First year.** The Annual Package also contains what is asked for once: transfers of assets before the Transition Year ([Intragroup Transactions](<Intragroup Transactions.md#what-the-group-decides>)) and the transaction dates of deferred tax items ([Deferred Tax](<Deferred Tax.md#what-the-group-decides>)).
