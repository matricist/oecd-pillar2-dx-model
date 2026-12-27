# Tangible Assets

The data that subsidiaries report about tangible assets, as part of the [Subsidiary Data Collection Model](Model.md).

**Starts from:** the balance sheet accounts for property, plant and equipment, right-of-use assets, natural resources, government licences to use land or resources, investment property, and assets held for sale.

**Leads to:** revaluations, which change GloBE Income, and the Substance-based Income Exclusion, which leaves revaluations out.

# Questions

Every Entity answers all five for the Fiscal Year. An unanswered question is not a no.

1. Did you hold any **tangible asset**, owned or leased?
2. Do you carry any of them at a **revalued** amount?
3. Was any of them outside your country for **half of the year or more**?
4. Do you **lease out** any of them, or hold any for **investment** or for **sale**?
5. Did you acquire any of them from a **group Entity**?

# Tables

```sql
CREATE TABLE tangible_answer (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  held              BOOLEAN NOT NULL,
  revalued          BOOLEAN NOT NULL,
  abroad            BOOLEAN NOT NULL,
  leased_or_for_sale BOOLEAN NOT NULL,
  from_group        BOOLEAN NOT NULL,
  PRIMARY KEY (entity, fiscal_year)
);

CREATE TABLE tangible_asset (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  asset_group       TEXT    NOT NULL,
  account           TEXT    NOT NULL,
  class             TEXT    NOT NULL CHECK (class IN ('land', 'buildings', 'machinery and equipment', 'other equipment',
                      'natural resources', 'right-of-use', 'government licence')),
  used_for          TEXT    NOT NULL CHECK (used_for IN ('own use', 'leased out', 'investment', 'held for sale',
                      'international shipping')),
  jurisdiction      TEXT    NOT NULL,
  time_there        NUMERIC NOT NULL CHECK (time_there > 0 AND time_there <= 1),
  from_group        BOOLEAN NOT NULL,
  carrying_open     NUMERIC NOT NULL,
  carrying_close    NUMERIC NOT NULL,
  revalued_open     NUMERIC NOT NULL,
  revalued_close    NUMERIC NOT NULL,
  PRIMARY KEY (entity, fiscal_year, asset_group),
  FOREIGN KEY (entity, fiscal_year) REFERENCES tangible_answer
);

CREATE TABLE tangible_movement (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  asset_group       TEXT    NOT NULL,
  reason            TEXT    NOT NULL CHECK (reason IN ('addition', 'depreciation', 'impairment', 'impairment reversal',
                      'revaluation', 'disposal', 'reclassification', 'currency translation')),
  place             TEXT    NOT NULL CHECK (place IN ('profit or loss', 'equity', 'balance sheet')),
  amount            NUMERIC NOT NULL CHECK (amount <> 0),
  of_revaluation    NUMERIC NOT NULL,
  tax_in_equity     NUMERIC NOT NULL,
  PRIMARY KEY (entity, fiscal_year, asset_group, reason, place),
  FOREIGN KEY (entity, fiscal_year, asset_group) REFERENCES tangible_asset
);

CREATE TABLE asset_leased_out (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  asset_group       TEXT    NOT NULL,
  lessee            TEXT    NOT NULL,
  lease_type        TEXT    NOT NULL CHECK (lease_type IN ('operating', 'short-term rental')),
  payments_open     NUMERIC NOT NULL CHECK (payments_open >= 0),
  payments_close    NUMERIC NOT NULL CHECK (payments_close >= 0),
  PRIMARY KEY (entity, fiscal_year, asset_group, lessee),
  FOREIGN KEY (entity, fiscal_year, asset_group) REFERENCES tangible_asset
);
```

# Data Dictionary

Columns not listed here are [common columns](<Model.md#common-columns>).

| Table | Column | Meaning |
| --- | --- | --- |
| `tangible_asset` | `asset_group` | Assets with the same account, class, use, jurisdiction and `time_there`. Those that are revalued, and those acquired from a group Entity, form groups of their own. |
| | `used_for` | Property held to earn rent or to gain in value is `investment`. An asset used partly by the Entity and partly leased out is split between two groups, for example by floor area. |
| | `jurisdiction` | Where the assets are |
| | `time_there` | Part of the year they were there, 1 for the whole year |
| | `from_group` | Acquired from a group Entity |
| | `carrying_open`, `carrying_close` | Carrying value after depreciation and impairment. An asset acquired in the year has 0 at the start, one disposed of has 0 at the end. |
| | `revalued_open`, `revalued_close` | Part of the carrying value that exists only because of revaluation, 0 under the cost model |
| `tangible_movement` | `place` | Where the other side of the entry is: profit or loss, equity or other comprehensive income, or another balance sheet account |
| | `amount` | Increase of the carrying value positive, decrease negative |
| | `of_revaluation` | Part of `amount` that belongs to an earlier or present revaluation, such as the extra depreciation, 0 if none |
| | `tax_in_equity` | Tax recorded in equity together with the movement, expense positive, 0 if none |
| `asset_leased_out` | `lease_type` | `short-term rental` is an asset leased several times in the year for 30 days or less on average |
| | `payments_open`, `payments_close` | Payments still due under the lease, not discounted |

# What the Group Decides

| Data | Decision |
| --- | --- |
| Movements with reason `revaluation` and place `equity` | Added to GloBE Income before tax, with the tax counted as a Covered Tax where the gain is taxable (Article 3.2.1(d); Commentary, paras. 58 to 61) |
| `revalued_open`, `revalued_close` | Left out of the Substance-based Income Exclusion (Commentary on Article 5.3.5, para. 52) |
| `jurisdiction`, `time_there` | Full value if an asset is in the Entity's jurisdiction for more than half of the year, otherwise the part of the time it was there (Commentary on Article 5.3.4, para. 38.1) |
| `used_for` | Investment property, assets held for sale and shipping assets are left out (Article 5.3.4) |
| `asset_leased_out` | How much of an asset under an operating lease the lessor may count (Commentary on Article 5.3.4, para. 43.5) |

**From the group's accounting team.** The exclusion uses the values in the Consolidated Financial Statements: with purchase accounting, and without the profit on sales between group Entities (Commentary on Article 5.3.5, para. 49). What a subsidiary has recorded itself is in [Push-down Accounting](<Push-down Accounting.md>). The accounting team reports the entries held in the consolidation by Entity and `asset_group`, at the start and end of the year.

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| All five questions are answered, and each yes has a row | Ask again |
| `carrying_close` of all groups adds up to the accounts of the trial balance | Ask for the missing assets |
| `carrying_open` plus the movements gives `carrying_close` | Ask for the missing movement |
| `revalued_open` plus `of_revaluation` of the movements gives `revalued_close` | Ask for the valuation report |
| Opening values equal last year's closing values | Ask what changed |
| Groups with `from_group` agree with `asset_bought` in [Intragroup Transactions](<Intragroup Transactions.md>), this year or earlier | Ask for the contract |
