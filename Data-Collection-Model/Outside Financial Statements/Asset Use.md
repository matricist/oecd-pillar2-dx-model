# Asset Use

The facts about tangible assets that no balance sheet shows, as part of the [Subsidiary Data Collection Model](../Model.md).

**Explains:** the asset groups in [Tangible Assets](<../Financial Statements/Tangible Assets.md>). Every group has one row for each year.

**May exist without a trace in the accounts:** assets used free of charge, or leased for a short time, for which nothing is recorded in the balance sheet. The Entity answers this question in [Links](../Links.md).

# Tables

```sql
CREATE TABLE asset_use (
  entity        TEXT NOT NULL,
  fiscal_year   INTEGER NOT NULL,
  asset_group   TEXT NOT NULL,
  used_for      TEXT NOT NULL CHECK (used_for IN ('own use', 'leased out', 'investment', 'held for sale', 'international shipping')),
  jurisdiction  TEXT NOT NULL,
  time_there    NUMERIC NOT NULL CHECK (time_there > 0 AND time_there <= 1),
  PRIMARY KEY (entity, fiscal_year, asset_group),
  FOREIGN KEY (entity, fiscal_year) REFERENCES annual_cover
);

CREATE TABLE asset_leased_out (
  entity          TEXT NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  asset_group     TEXT NOT NULL,
  lessee          TEXT NOT NULL,
  short_term      BOOLEAN NOT NULL,
  payments_open   NUMERIC NOT NULL,
  payments_close  NUMERIC NOT NULL,
  PRIMARY KEY (entity, fiscal_year, asset_group, lessee),
  FOREIGN KEY (entity, fiscal_year, asset_group) REFERENCES asset_use
);
```

# Data Dictionary

Columns not listed here are [common columns](../Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `asset_use` | `used_for` | Property held to earn rent or to gain in value is `investment`. An asset used partly by the Entity and partly leased out is split between two groups, for example by floor area. |
| | `jurisdiction`, `time_there` | Where the assets are, and the part of the year they were there |
| `asset_leased_out` | `short_term` | Leased several times in the year for 30 days or less on average |
| | `payments_open`, `payments_close` | Payments still due under the lease at the start and end of the year, not discounted |

# What the Group Decides

| Data | Decision |
| --- | --- |
| `jurisdiction`, `time_there` | Full value if an asset is in the Entity's jurisdiction for more than half of the year, otherwise the part of the time it was there (Commentary on Article 5.3.4, para. 38.1) |
| `used_for` | Investment property, assets held for sale and shipping assets are left out (Article 5.3.4) |
| `asset_leased_out` | How much of an asset under an operating lease the lessor may count (Commentary on Article 5.3.4, para. 43.5) |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Every asset group of the accounts has a row, and every row an asset group unless it is one without a trace in the accounts | Ask for the fixed asset register |
| Every group with `leased out` has a row in `asset_leased_out` | Ask for the lease |
