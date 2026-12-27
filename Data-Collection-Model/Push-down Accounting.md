# Push-down Accounting

The data that subsidiaries report about purchase accounting in their own accounts, as part of the [Subsidiary Data Collection Model](Model.md). When a company is acquired, its buyer measures its assets and liabilities at fair value. Push-down accounting records those values in the accounts of the acquired company itself.

**Starts from:** every balance sheet account of the trial balance, including deferred tax and equity.

**Leads to:** the acquisition behind the amount, and its effect on profit.

# Question

Asked for **each** balance sheet account in each Fiscal Year. An unanswered account is not a no.

Does the balance contain an amount that was pushed down from the acquisition of your company, or of a business that you now hold?

Goodwill recorded by push-down is included. The price that the Entity itself paid for an asset is not push-down.

# Tables

```sql
CREATE TABLE balance_account (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  account           TEXT    NOT NULL,
  pushed_down       BOOLEAN NOT NULL,
  PRIMARY KEY (entity, fiscal_year, account)
);

CREATE TABLE push_down (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  account           TEXT    NOT NULL,
  acquisition       TEXT    NOT NULL,
  acquisition_date  DATE    NOT NULL,
  pushed_open       NUMERIC NOT NULL,
  pushed_close      NUMERIC NOT NULL,
  profit_effect     NUMERIC NOT NULL,
  records_kept      BOOLEAN NOT NULL,
  PRIMARY KEY (entity, fiscal_year, account, acquisition),
  FOREIGN KEY (entity, fiscal_year, account) REFERENCES balance_account
);
```

# Data Dictionary

Columns not listed here are [common columns](<Model.md#common-columns>).

| Table | Column | Meaning |
| --- | --- | --- |
| `balance_account` | `pushed_down` | The answer: one row for every balance sheet account, yes or no |
| `push_down` | `acquisition` | Name of the acquired company or business |
| | `acquisition_date` | Day on which control passed |
| | `pushed_open`, `pushed_close` | Part of the balance that exists only because of push-down, at the start and end of the year. Assets are positive, liabilities and equity negative. |
| | `profit_effect` | Effect of that part on the profit of the year, such as extra depreciation, impairment of goodwill or deferred tax: gain positive, loss negative. 0 for equity accounts |
| | `records_kept` | Whether the values without push-down are known from records |

# What the Group Decides

| Use | Push-down amounts |
| --- | --- |
| Income, acquisition on or after 1 December 2021 | Removed (Commentary on Article 3.1.2, para. 4) |
| Income, earlier acquisition | Removed, unless the records do not allow it. If they stay, the deferred tax of the acquisition is counted too (para. 4). |
| Substance-based Income Exclusion | Kept: the values of the Consolidated Financial Statements count, with purchase accounting (Commentary on Article 5.3.5, para. 49) |
| Transitional CbCR Safe Harbour | The accounts qualify only under conditions, and an impairment of goodwill may have to be added back (Commentary, Transitional CbCR Safe Harbour, paras. 9.3 to 9.5) |

The same amount is removed for income and kept for the exclusion, so it is reported apart and not corrected by the subsidiary.

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Every balance sheet account of the trial balance has a row in `balance_account` | Ask for the missing accounts |
| Every yes has a row in `push_down`, and a no has none | Ask which is right |
| `pushed_close` of all accounts of one acquisition, equity included, adds up to 0 | Ask for the entries of the acquisition |
| `pushed_open` equals last year's `pushed_close` | Ask what changed |
| An Entity that the group acquired and that answers no everywhere | Confirm with the group's accounting team that the amounts are held in the consolidation |
