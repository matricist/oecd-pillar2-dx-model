# Deferred Tax

The data that subsidiaries report about deferred taxes and the tax losses behind them, as part of the [Subsidiary Data Collection Model](Model.md). Current tax is in [Current Tax](<Current Tax.md>).

# Questions

The questions go from the general to the specific. Every Entity answers those of the first level each year, whether or not anything is recorded. A question below is asked only after a yes to the one above it.

| | Question | After a yes |
| --- | --- | --- |
| 1 | Will your tax of **later years** be higher or lower because of what has happened up to now? | 1.1 to 1.4 |
| 1.1 | Do you have **tax losses** or unused tax credits that you can still use? | `tax_loss`, `deferred_tax` |
| 1.2 | Do you have assets or liabilities whose value for **tax differs** from your accounts? | `deferred_tax`, `deferred_tax_movement` |
| 1.3 | Will you be taxed on **other income**: profits that a subsidiary has not yet distributed, or income of another company or of a branch? | `deferred_tax` with that cause |
| 1.4 | Is any of this **uncertain or changed**? | 1.4.1 to 1.4.3 |
| 1.4.1 | Is the use of a deferred tax asset **doubtful**, so that it is not recorded in full? | The unrecorded part in `deferred_tax` |
| 1.4.2 | Does any of it depend on an **uncertain tax position**? | `deferred_tax` with that cause |
| 1.4.3 | Did a **tax rate** that applies to it change? | `deferred_tax_movement` with reason `rate change` |

**Accounts that test the answers:** deferred tax expense, deferred tax assets and liabilities.

# Tables

| Table | One row per | Checked against |
| --- | --- | --- |
| `tax_loss` | Country and year of the loss | Tax return |
| `deferred_tax` | Temporary difference, tax loss or tax credit | Accounts; deferred tax calculation |
| `deferred_tax_movement` | Item, reason and place | Accounts; deferred tax calculation |

```sql
CREATE TABLE tax_loss (
  entity        TEXT NOT NULL,
  jurisdiction  TEXT NOT NULL,
  loss_year     INTEGER NOT NULL,
  closing       NUMERIC NOT NULL CHECK (closing >= 0),
  last_year     INTEGER,
  PRIMARY KEY (entity, jurisdiction, loss_year),
  FOREIGN KEY (entity) REFERENCES meta
);

CREATE TABLE deferred_tax (
  entity            TEXT NOT NULL,
  account           TEXT NOT NULL,
  item              TEXT NOT NULL,
  cause             TEXT NOT NULL CHECK (cause IN ('asset or liability', 'undistributed profits', 'uncertain tax position',
                     'income of another company', 'tax loss', 'tax credit')),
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
```

# Data Dictionary

Deferred tax assets and their increases are positive, deferred tax liabilities and their increases negative. Columns not listed here are [common columns](Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `tax_loss` | `closing` | Loss of `loss_year` that is still unused at the end of the year |
| | `last_year` | Last year in which it can be used, empty if it never lapses |
| `deferred_tax` | `account` | Balance sheet account of the asset or liability that differs; for a tax loss or credit, the deferred tax account |
| | `item` | One temporary difference, tax loss or tax credit, with a name that shows what it is about. Assets and liabilities are not netted. An item covers one account, one cause and one tax rate, and keeps its name from year to year. With cause `income of another company`, it covers one company and is named after it. |
| | `tax_rate` | Rate at which the deferred tax is recorded |
| | `recorded_open`, `recorded_close` | Deferred tax in the balance sheet |
| | `unrecorded_open`, `unrecorded_close` | Deferred tax asset not recorded because its use is doubtful |
| `deferred_tax_movement` | `reason` | `recognition` is a deferred tax asset recorded, or written off, because the expected use changed |
| | `place` | Where the other side of the entry is: income tax expense, equity or other comprehensive income, or another balance sheet account |

# What the Group Decides

| Data | Decision |
| --- | --- |
| `tax_rate` | Deferred tax above 15% is recast at 15% (Article 4.4.1); a loss recorded below 15% may be raised to it (Article 4.4.3) |
| `cause` | Deferred tax left out: on excluded income, on uncertain positions and distributions, and on tax credits (Articles 4.4.1 and 4.4.6) |
| `reason` | Deferred tax left out: changes in recognition and in tax rates (Article 4.4.1(c) and (d)) |
| Cause `income of another company` | Allocated like the current tax on that income, or left out: always under a blended CFC regime, otherwise if the group so elects (Commentary on Article 4.4.1, paras. 71.4 to 71.17) |
| `unrecorded_*`, `tax_loss` | The deferred tax asset of a loss counts in the year of the loss, even if it was not recorded (Article 4.4.2(c)) |
| `item`, `account`, opening and closing balances | Deferred tax liabilities that must reverse within five years, and those excepted, such as on tangible assets or research and development (Articles 4.4.4 and 4.4.5). The Entity does not classify them. |

The group follows liabilities for the five years by item, by account or by group of accounts (Commentary on Article 4.4.4, para. 90). Reporting by item within one account keeps all three possible.

**Once only.** For the first year in which a jurisdiction does not use the safe harbour, the opening balances are the starting point, including assets that are disclosed but not recorded (Article 9.1.1). They are reported with the transaction date of each item that arose after 30 November 2021 (Article 9.1.2).

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Every question of the first level is answered, and every one below a yes; each yes has its rows, and a `note` where nothing is recorded in the accounts | Ask again |
| A yes that opens only further questions is followed by a yes to one of them | Ask what it refers to |
| Where the answer is no, the accounts named above have no such balance | Ask what the balance is |
| `recorded_open` plus the movements gives `recorded_close` | Ask for the missing movement |
| `recorded_close` of all items adds up to the deferred tax accounts of the trial balance, and each item agrees with the deferred tax calculation | Ask for the calculation |
| Opening balances equal last year's closing balances | Ask what changed |
| Movements with place `income tax` add up to the deferred tax expense in the trial balance, with the opposite sign | Ask for the missing item |
| Losses in `tax_loss` agree with the items with cause `tax loss`, recorded or not | Ask for the tax return |
