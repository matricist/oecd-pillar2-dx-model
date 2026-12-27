# Tangible Assets

The data that subsidiaries report about tangible assets, as part of the [Subsidiary Data Collection Model](../Model.md).

**Starts from:** the balance sheet accounts for property, plant and equipment, right-of-use assets, natural resources, government licences to use land or resources, investment property, and assets held for sale.

**Facts outside the accounts:** what the assets are used for and where they are, in [Asset Use](<../Outside Financial Statements/Asset Use.md>).

# Questions

Every Entity answers both for the Fiscal Year. An unanswered question is not a no.

1. Did you hold any **tangible asset**, owned or leased?
2. Do you carry any of them at a **revalued** amount?

# Tables

```sql
CREATE TABLE tangible_asset (
  entity          TEXT NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  account         TEXT NOT NULL,
  asset_group     TEXT NOT NULL,
  carrying_open   NUMERIC NOT NULL,
  carrying_close  NUMERIC NOT NULL,
  revalued_open   NUMERIC NOT NULL,
  revalued_close  NUMERIC NOT NULL,
  PRIMARY KEY (entity, fiscal_year, account, asset_group),
  FOREIGN KEY (entity, fiscal_year, account) REFERENCES trial_balance,
  FOREIGN KEY (entity, fiscal_year, asset_group) REFERENCES asset_use
);

CREATE TABLE revaluation (
  entity         TEXT NOT NULL,
  fiscal_year    INTEGER NOT NULL,
  account        TEXT NOT NULL,
  asset_group    TEXT NOT NULL,
  in_equity      NUMERIC NOT NULL,
  tax_in_equity  NUMERIC NOT NULL,
  in_profit      NUMERIC NOT NULL,
  PRIMARY KEY (entity, fiscal_year, account, asset_group),
  FOREIGN KEY (entity, fiscal_year, account, asset_group) REFERENCES tangible_asset
);
```

# Data Dictionary

Columns not listed here are [common columns](../Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `tangible_asset` | `asset_group` | Assets with the same account and the same facts in [Asset Use](<../Outside Financial Statements/Asset Use.md>). It keeps its name from year to year. |
| | `carrying_open`, `carrying_close` | Carrying value at the start and end of the year |
| | `revalued_open`, `revalued_close` | Part of it that exists only because of revaluation, 0 under the cost model |
| `revaluation` | `in_equity` | Revaluation of the year recorded in other comprehensive income, before tax |
| | `tax_in_equity` | Tax recorded there on it, expense positive |
| | `in_profit` | Effect of all revaluations on the profit of the year, such as extra depreciation: gain positive, loss negative |

# What the Group Decides

| Data | Decision |
| --- | --- |
| `in_equity`, `tax_in_equity` | Added to GloBE Income before tax, with the tax counted as a Covered Tax where the gain is taxable (Article 3.2.1(d); Commentary, paras. 58 to 61) |
| `revalued_open`, `revalued_close` | Left out of the Substance-based Income Exclusion (Commentary on Article 5.3.5, para. 52) |

**From the group's accounting team.** The exclusion uses the values in the Consolidated Financial Statements: with purchase accounting, and without the profit on sales between group Entities (Commentary on Article 5.3.5, para. 49). What a subsidiary has recorded itself is in [Push-down Accounting](<Push-down Accounting.md>). The accounting team reports the entries held in the consolidation by Entity and `asset_group`, at the start and end of the year.

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Both questions are answered, and each yes has a row | Ask again |
| `carrying_close` of all groups adds up to the accounts of the trial balance | Ask for the missing assets |
| The change of `revalued_close` agrees with `revaluation` | Ask for the valuation report |
| Opening values equal last year's closing values | Ask what changed |
