# Tangible Assets

The data that subsidiaries report about tangible assets, what they are used for and where they are, as part of the [Subsidiary Data Collection Model](Model.md).

**Starts from:** the balance sheet accounts for property, plant and equipment, right-of-use assets, natural resources, government licences to use land or resources, investment property, and assets held for sale.

# Questions

Every Entity answers all three for the Fiscal Year. An unanswered question is not a no.

1. Did you hold any **tangible asset**, owned or leased?
2. Do you carry any of them at a **revalued** amount?
3. Did you use tangible assets for which **nothing is recorded** in your balance sheet, such as assets used free of charge or leased for a short time?

# Tables

| Table | One row per | Checked against |
| --- | --- | --- |
| `asset_use` | Asset group | Evidence: fixed asset register, lease |
| `asset_leased_out` | Asset group and lessee | Evidence: lease |
| `tangible_asset` | Account and asset group | Accounts |
| `revaluation` | Account and revalued asset group | Accounts |

```sql
CREATE TABLE asset_use (
  entity        TEXT NOT NULL,
  asset_group   TEXT NOT NULL,
  used_for      TEXT NOT NULL CHECK (used_for IN ('own use', 'leased out', 'investment', 'held for sale', 'international shipping')),
  jurisdiction  TEXT NOT NULL,
  time_there    NUMERIC NOT NULL CHECK (time_there > 0 AND time_there <= 1),
  PRIMARY KEY (entity, asset_group),
  FOREIGN KEY (entity) REFERENCES meta
);

CREATE TABLE asset_leased_out (
  entity          TEXT NOT NULL,
  asset_group     TEXT NOT NULL,
  lessee          TEXT NOT NULL,
  short_term      BOOLEAN NOT NULL,
  payments_open   NUMERIC NOT NULL,
  payments_close  NUMERIC NOT NULL,
  PRIMARY KEY (entity, asset_group, lessee),
  FOREIGN KEY (entity, asset_group) REFERENCES asset_use
);

CREATE TABLE tangible_asset (
  entity          TEXT NOT NULL,
  account         TEXT NOT NULL,
  asset_group     TEXT NOT NULL,
  carrying_open   NUMERIC NOT NULL,
  carrying_close  NUMERIC NOT NULL,
  revalued_open   NUMERIC NOT NULL,
  revalued_close  NUMERIC NOT NULL,
  PRIMARY KEY (entity, account, asset_group),
  FOREIGN KEY (entity, account) REFERENCES trial_balance,
  FOREIGN KEY (entity, asset_group) REFERENCES asset_use
);

CREATE TABLE revaluation (
  entity         TEXT NOT NULL,
  account        TEXT NOT NULL,
  asset_group    TEXT NOT NULL,
  in_equity      NUMERIC NOT NULL,
  tax_in_equity  NUMERIC NOT NULL,
  in_profit      NUMERIC NOT NULL,
  PRIMARY KEY (entity, account, asset_group),
  FOREIGN KEY (entity, account, asset_group) REFERENCES tangible_asset
);
```

# Data Dictionary

Columns not listed here are [common columns](Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `asset_use` | `used_for` | Property held to earn rent or to gain in value is `investment`. An asset used partly by the Entity and partly leased out is split between two groups, for example by floor area. |
| | `jurisdiction`, `time_there` | Where the assets are, and the part of the year they were there |
| `asset_leased_out` | `short_term` | Leased several times in the year for 30 days or less on average |
| | `payments_open`, `payments_close` | Payments still due under the lease at the start and end of the year, not discounted |
| `tangible_asset` | `asset_group` | Assets with the same account and the same facts in `asset_use`. It keeps its name from year to year. |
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
| `jurisdiction`, `time_there` | Full value if an asset is in the Entity's jurisdiction for more than half of the year, otherwise the part of the time it was there (Commentary on Article 5.3.4, para. 38.1) |
| `used_for` | Investment property, assets held for sale and shipping assets are left out (Article 5.3.4) |
| `asset_leased_out` | How much of an asset under an operating lease the lessor may count (Commentary on Article 5.3.4, para. 43.5) |

**From the group's accounting team.** The exclusion uses the values in the Consolidated Financial Statements: with purchase accounting, and without the profit on sales between group Entities (Commentary on Article 5.3.5, para. 49). What a subsidiary has recorded itself is in [Acquisitions](Acquisitions.md). The accounting team reports the entries held in the consolidation by Entity and `asset_group`, at the start and end of the year.

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| All three questions are answered; each yes has a row, or a note where nothing is recorded | Ask again |
| `carrying_close` of all groups adds up to the accounts of the trial balance | Ask for the missing assets |
| The change of `revalued_close` agrees with `revaluation` | Ask for the valuation report |
| Opening values equal last year's closing values | Ask what changed |
| Every asset group in `asset_use` is in `tangible_asset`, unless nothing is recorded for it | Ask for the fixed asset register |
| Every group with `leased out` has a row in `asset_leased_out` | Ask for the lease |
