# Deferred Tax

The data that subsidiaries report about deferred taxes and the tax losses behind them, as part of the [Subsidiary Data Collection Model](Model.md). Current tax is in [Current Tax](<Current Tax.md>).

**Starts from:** deferred tax expense, and the deferred tax asset and liability accounts.

# Questions

Every Entity answers all five for the Fiscal Year. An unanswered question is not a no.

1. Do you have any **temporary difference**, tax loss or tax credit carried forward, recorded or not?
2. Is any deferred tax asset **not recorded**, in full or in part, because its use is doubtful?
3. Did a **tax rate** change that affects your deferred tax?
4. Is any deferred tax recorded for an **uncertain tax position**, or for profits that a subsidiary has **not yet distributed**?
5. Is any deferred tax recorded for the **income of another company or of a branch** that you will be taxed on, such as a controlled foreign company?

# Tables

| Table | One row per | Checked against |
| --- | --- | --- |
| `deferred_tax` | Temporary difference, tax loss or tax credit | Accounts |
| `deferred_tax_movement` | Item, reason and place | Accounts |
| `tax_loss` | Country and year of the loss | Evidence: tax return |

```sql
CREATE TABLE deferred_tax (
  entity            TEXT NOT NULL,
  account           TEXT NOT NULL,
  item              TEXT NOT NULL,
  cause             TEXT NOT NULL CHECK (cause IN ('tangible assets', 'government licence', 'research and development', 'decommissioning',
                     'fair value', 'exchange gains', 'insurance', 'reinvested property gains', 'intangible assets', 'provisions',
                     'leases', 'shares held', 'undistributed profits', 'uncertain tax position', 'income of another company',
                     'tax loss', 'tax credit', 'other')),
  tax_rate          NUMERIC NOT NULL CHECK (tax_rate BETWEEN 0 AND 1),
  recorded_open     NUMERIC NOT NULL,
  recorded_close    NUMERIC NOT NULL,
  unrecorded_open   NUMERIC NOT NULL,
  unrecorded_close  NUMERIC NOT NULL,
  PRIMARY KEY (entity, item),
  FOREIGN KEY (entity, account) REFERENCES trial_balance
);

CREATE TABLE deferred_tax_movement (
  entity       TEXT NOT NULL,
  item         TEXT NOT NULL,
  reason       TEXT NOT NULL CHECK (reason IN ('arising', 'reversing', 'rate change', 'recognition', 'earlier year',
                     'acquisition or sale', 'currency translation')),
  place        TEXT NOT NULL CHECK (place IN ('income tax', 'equity', 'balance sheet')),
  amount       NUMERIC NOT NULL CHECK (amount <> 0),
  PRIMARY KEY (entity, item, reason, place),
  FOREIGN KEY (entity, item) REFERENCES deferred_tax
);

CREATE TABLE tax_loss (
  entity        TEXT NOT NULL,
  jurisdiction  TEXT NOT NULL,
  loss_year     INTEGER NOT NULL,
  closing       NUMERIC NOT NULL CHECK (closing >= 0),
  last_year     INTEGER,
  PRIMARY KEY (entity, jurisdiction, loss_year),
  FOREIGN KEY (entity) REFERENCES meta
);
```

# Data Dictionary

Deferred tax assets and their increases are positive, deferred tax liabilities and their increases negative. Columns not listed here are [common columns](Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `deferred_tax` | `account` | Balance sheet account of the asset or liability that differs; for a tax loss or credit, the deferred tax account |
| | `item` | One temporary difference, tax loss or tax credit. Assets and liabilities are not netted. An item covers one account, one cause and one tax rate, and keeps its name from year to year. With cause `income of another company`, it covers one company and is named after it. |
| | `tax_rate` | Rate at which the deferred tax is recorded |
| | `recorded_open`, `recorded_close` | Deferred tax in the balance sheet |
| | `unrecorded_open`, `unrecorded_close` | Deferred tax asset not recorded because its use is doubtful |
| `deferred_tax_movement` | `reason` | `recognition` is a deferred tax asset recorded, or written off, because the expected use changed |
| | `place` | Where the other side of the entry is: income tax expense, equity or other comprehensive income, or another balance sheet account |
| `tax_loss` | `closing` | Loss of `loss_year` that is still unused at the end of the year |
| | `last_year` | Last year in which it can be used, empty if it never lapses |

# What the Group Decides

| Data | Decision |
| --- | --- |
| `tax_rate` | Deferred tax above 15% is recast at 15% (Article 4.4.1); a loss recorded below 15% may be raised to it (Article 4.4.3) |
| `cause` | Deferred tax left out: on excluded income, on uncertain positions and distributions, and on tax credits (Articles 4.4.1 and 4.4.6) |
| `reason` | Deferred tax left out: changes in recognition and in tax rates (Article 4.4.1(c) and (d)) |
| Cause `income of another company` | Deferred tax under a CFC regime is allocated like the current tax; under a regime that adds up all CFCs it is left out everywhere. The group may elect to leave out all deferred tax on the income of others (Commentary on Article 4.4.1, paras. 71.4 to 71.17). |
| `unrecorded_*`, `tax_loss` | The deferred tax asset of a loss counts in the year of the loss, even if it was not recorded (Article 4.4.2(c)) |
| `cause`, `account`, opening and closing balances | Deferred tax liabilities that must reverse within five years, and those excepted (Articles 4.4.4 and 4.4.5) |

The group follows liabilities for the five years by item, by account or by group of accounts (Commentary on Article 4.4.4, para. 90). Reporting by item within one account keeps all three possible.

**Once only.** For the first year in which a jurisdiction does not use the safe harbour, the opening balances are the starting point, including assets that are disclosed but not recorded (Article 9.1.1). They are reported with the transaction date of each item that arose after 30 November 2021 (Article 9.1.2).

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| All five questions are answered, and each yes has a row | Ask again |
| `recorded_open` plus the movements gives `recorded_close` | Ask for the missing movement |
| Opening balances equal last year's closing balances | Ask what changed |
| Movements with place `income tax` add up to the deferred tax expense in the trial balance, with the opposite sign | Ask for the missing item |
| Losses in `tax_loss` agree with the items with cause `tax loss`, recorded or not | Ask for the tax return |
