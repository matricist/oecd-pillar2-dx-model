# Deferred Tax

The data that subsidiaries report about deferred taxes, as part of the [Subsidiary Data Collection Model](Model.md). Current tax is in [Current Tax](<Current Tax.md>).

**Starts from:** deferred tax expense, and the deferred tax asset and liability accounts.

# Questions

Every Entity answers all four for the Fiscal Year. An unanswered question is not a no.

1. Do you have any **temporary difference**, tax loss or tax credit carried forward, recorded or not?
2. Is any deferred tax asset **not recorded**, in full or in part, because its use is doubtful?
3. Did a **tax rate** change that affects your deferred tax?
4. Is any deferred tax recorded for an **uncertain tax position**, or for profits that a subsidiary has **not yet distributed**?

# Tables

```sql
CREATE TABLE deferred_tax_answer (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  differences       BOOLEAN NOT NULL,
  unrecorded        BOOLEAN NOT NULL,
  rate_changed      BOOLEAN NOT NULL,
  uncertain_or_undistributed BOOLEAN NOT NULL,
  PRIMARY KEY (entity, fiscal_year)
);

CREATE TABLE deferred_tax (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  item              TEXT    NOT NULL,
  jurisdiction      TEXT    NOT NULL,
  cause             TEXT    NOT NULL CHECK (cause IN ('tangible assets', 'government licence', 'research and development',
                      'decommissioning', 'fair value', 'exchange gains', 'insurance', 'reinvested property gains',
                      'intangible assets', 'provisions', 'leases', 'shares held', 'undistributed profits',
                      'tax loss', 'tax credit', 'other')),
  uncertain         BOOLEAN NOT NULL,
  account           TEXT    NOT NULL,
  tax_rate          NUMERIC NOT NULL CHECK (tax_rate BETWEEN 0 AND 1),
  difference_open   NUMERIC NOT NULL,
  difference_close  NUMERIC NOT NULL,
  recorded_open     NUMERIC NOT NULL,
  recorded_close    NUMERIC NOT NULL,
  unrecorded_open   NUMERIC NOT NULL CHECK (unrecorded_open >= 0),
  unrecorded_close  NUMERIC NOT NULL CHECK (unrecorded_close >= 0),
  PRIMARY KEY (entity, fiscal_year, item),
  FOREIGN KEY (entity, fiscal_year) REFERENCES deferred_tax_answer
);

CREATE TABLE deferred_tax_movement (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  item              TEXT    NOT NULL,
  reason            TEXT    NOT NULL CHECK (reason IN ('arising', 'reversing', 'rate change', 'recognition',
                      'earlier year', 'acquisition or sale', 'currency translation')),
  place             TEXT    NOT NULL CHECK (place IN ('income tax', 'equity', 'balance sheet')),
  amount            NUMERIC NOT NULL CHECK (amount <> 0),
  PRIMARY KEY (entity, fiscal_year, item, reason, place),
  FOREIGN KEY (entity, fiscal_year, item) REFERENCES deferred_tax
);

CREATE TABLE tax_loss (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  jurisdiction      TEXT    NOT NULL,
  loss_year         INTEGER NOT NULL,
  loss_open         NUMERIC NOT NULL CHECK (loss_open >= 0),
  added             NUMERIC NOT NULL CHECK (added >= 0),
  used              NUMERIC NOT NULL CHECK (used >= 0),
  lapsed            NUMERIC NOT NULL CHECK (lapsed >= 0),
  last_year         INTEGER,
  PRIMARY KEY (entity, fiscal_year, jurisdiction, loss_year),
  FOREIGN KEY (entity, fiscal_year) REFERENCES deferred_tax_answer
);
```

# Data Dictionary

Amounts are in the currency of the Entity's accounts. Deferred tax assets and their increases are positive, deferred tax liabilities and their increases negative. Columns not listed here are [common columns](<Model.md#common-columns>).

| Table | Column | Meaning |
| --- | --- | --- |
| `deferred_tax` | `item` | One temporary difference, tax loss or tax credit. Assets and liabilities are not netted. An item covers one balance sheet account at most, one cause and one tax rate. It keeps its name from year to year. |
| | `cause` | What the difference comes from |
| | `uncertain` | Recorded for a tax position that the authority may not accept |
| | `account` | Balance sheet account of the asset or liability that differs, not the deferred tax account |
| | `tax_rate` | Rate at which the deferred tax is recorded |
| | `difference_open`, `difference_close` | The difference or loss itself, before multiplying by the rate; for a tax credit, the credit |
| | `recorded_open`, `recorded_close` | Deferred tax in the balance sheet |
| | `unrecorded_open`, `unrecorded_close` | Deferred tax asset not recorded because its use is doubtful |
| `deferred_tax_movement` | `reason` | `recognition` is a deferred tax asset recorded, or written off, because the expected use changed |
| | `place` | Where the other side of the entry is: income tax expense, equity or other comprehensive income, or another balance sheet account |
| `tax_loss` | `loss_year` | Year in which the loss arose |
| | `last_year` | Last year in which it can be used, empty if it never lapses |

# What the Group Decides

| Data | Decision |
| --- | --- |
| `tax_rate` | Deferred tax above 15% is recast at 15% (Article 4.4.1); a loss recorded below 15% may be raised to it (Article 4.4.3) |
| `cause`, `uncertain` | Deferred tax left out: on excluded income, on uncertain positions and distributions, and on tax credits (Articles 4.4.1 and 4.4.6) |
| `reason` | Deferred tax left out: changes in recognition and in tax rates (Article 4.4.1(c) and (d)) |
| `unrecorded_*`, `tax_loss` | The deferred tax asset of a loss counts in the year of the loss, even if it was not recorded (Article 4.4.2(c)) |
| `cause`, `account`, opening and closing balances | Deferred tax liabilities that must reverse within five years, and those excepted (Articles 4.4.4 and 4.4.5) |

The group follows liabilities for the five years by item, by account or by group of accounts (Commentary on Article 4.4.4, para. 90). Reporting by item within one account keeps all three possible.

**Once only.** For the first year in which a jurisdiction does not use the safe harbour, the opening balances are the starting point, including assets that are disclosed but not recorded (Article 9.1.1). They are reported with the transaction date of each item that arose after 30 November 2021 (Article 9.1.2).

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| All four questions are answered, and each yes has a row | Ask again |
| `recorded_open` plus the movements gives `recorded_close` | Ask for the missing movement |
| `recorded_close` and `unrecorded_close` together equal `difference_close` at `tax_rate`, except for tax credits | Ask for the rate or the difference |
| Opening balances equal last year's closing balances | Ask what changed |
| Movements with place `income tax` add up to the deferred tax expense in the trial balance, with the opposite sign | Ask for the missing item |
| `loss_open`, `added`, `used` and `lapsed` agree with the `tax loss` items and the tax return | Ask for the tax return |
