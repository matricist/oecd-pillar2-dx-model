# Tangible Assets

The data that subsidiaries report about tangible assets, what they are used for and where they are, as part of the [Subsidiary Data Collection Model](Model.md).

# Questions

The questions go from the general to the specific. Every Entity answers those of the first level each year, whether or not anything is recorded. A question below is asked only after a yes to the one above it.

| | Question | After a yes |
| --- | --- | --- |
| 1 | Do you own or use any **tangible assets**, natural resources, or government licences to use land or resources? | `asset_use`, 1.1 to 1.4 |
| 1.1 | Are they **recorded** in your balance sheet, owned or leased? Assets used free of charge or leased for a short time may not be. | `tangible_asset` |
| 1.2 | Do you hold any of them for something **other than your own use**: leased out, as an investment, for sale, or in international shipping? | An asset group of its own for each use |
| 1.3 | Are any of them in **another country**, all year or part of it? | An asset group of its own for each country |
| 1.4 | Are any of them carried at a **revalued** amount? | `revaluation` |

**Accounts that test the answers:** property, plant and equipment, right-of-use assets, natural resources, government licences to use land or resources, investment property, assets held for sale; the revaluation reserve; lease expense.

# Tables

| Table | One row per | Checked against |
| --- | --- | --- |
| `asset_use` | Asset group | Fixed asset register, lease |
| `tangible_asset` | Account and asset group | Accounts; fixed asset register |
| `revaluation` | Account and revalued asset group | Accounts; valuation report |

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
| `used_for` is `leased out` | How much of an asset under an operating lease the lessor may count (Commentary on Article 5.3.4, para. 43.5). The group asks for the lease only where this matters. |

**From the group's accounting team.** The exclusion uses the values in the Consolidated Financial Statements: with purchase accounting, and without the profit on sales between group Entities (Commentary on Article 5.3.5, para. 49). What a subsidiary has recorded itself is in [Acquisitions](Acquisitions.md). The accounting team reports the entries held in the consolidation by Entity and `asset_group`, at the start and end of the year.

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Every question of the first level is answered, and every one below a yes; each yes has its rows, and a `note` where nothing is recorded in the accounts | Ask again |
| A yes that opens only further questions is followed by a yes to one of them | Ask what it refers to |
| Where the answer is no, the accounts named above have no such balance | Ask what the balance is |
| `carrying_close` of all groups adds up to the accounts of the trial balance | Ask for the missing assets |
| `carrying_close` of each group agrees with the fixed asset register, and with the lease schedule for right-of-use assets | Ask for the reconciliation |
| The change of `revalued_close` agrees with `revaluation`, and `revaluation` with the valuation report and the accounts | Ask for the entries |
| Opening values equal last year's closing values | Ask what changed |
| Every asset group in `asset_use` is in `tangible_asset`, unless nothing is recorded for it | Ask for the fixed asset register |
