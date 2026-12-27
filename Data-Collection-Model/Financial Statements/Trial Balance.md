# Trial Balance

The accounts of each subsidiary, from its own standard to the group's, as part of the [Subsidiary Data Collection Model](../Model.md). Every other file from the financial statements starts from an account of this one.

**Facts outside the accounts:** the company itself, in [Entities](<../Outside Financial Statements/Entities.md>).

# Form

One trial balance, line by line. Each account has its balance as recorded, one column for each difference between the standards, and the converted balance. An example, with debits positive and credits negative:

| Account | As recorded | Development costs | Leases | Converted |
| --- | ---: | ---: | ---: | ---: |
| Equipment | 500 | | | 500 |
| Development assets (added) | 0 | 100 | | 100 |
| Right-of-use assets (added) | 0 | | 40 | 40 |
| Lease liabilities (added) | 0 | | −40 | −40 |
| Deferred tax | −20 | −25 | | −45 |
| Equity at the start of the year | −400 | −60 | | −460 |
| Revenue | −200 | | | −200 |
| Research expense | 120 | −20 | | 100 |
| Deferred tax expense | 0 | 5 | | 5 |
| **Total** | **0** | **0** | **0** | **0** |

- **One column for each topic**, not one net column, so that the reason for every amount stays visible.
- **Added accounts** exist only under the group's standard. Their recorded balance is 0.
- **Earlier years** are in equity at the start of the year, and only this year's effect is in profit.
- **Deferred tax** on a difference is in the same column as the difference.
- **The trial balance is taken before closing entries**, so income and expenses still have balances, and before the elimination of transactions between group Entities.

The answers on [push-down](<Push-down Accounting.md>) and [price adjustments](<Intragroup Transactions.md>), which are asked for every account, are filled in on the same lines.

An Entity whose accounts already use the group's standard has no topic columns. Where the group converts a total, the group's accounting team fills in the topic columns for each Entity.

# Tables

In the tables, each filled cell of a topic column is one row of `conversion`.

```sql
CREATE TABLE trial_balance (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  account           TEXT    NOT NULL,
  account_name      TEXT    NOT NULL,
  group_account     TEXT    NOT NULL,
  type              TEXT    NOT NULL CHECK (type IN ('asset', 'liability', 'equity', 'other comprehensive income',
                      'income', 'expense')),
  added             BOOLEAN NOT NULL,
  recorded_open     NUMERIC NOT NULL,
  recorded_close    NUMERIC NOT NULL,
  converted_open    NUMERIC NOT NULL,
  PRIMARY KEY (entity, fiscal_year, account),
  FOREIGN KEY (entity, fiscal_year) REFERENCES entity,
  CHECK (NOT added OR (recorded_open = 0 AND recorded_close = 0))
);

CREATE TABLE conversion_topic (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  topic             TEXT    NOT NULL,
  difference        TEXT    NOT NULL,
  kind              TEXT    NOT NULL CHECK (kind IN ('timing', 'permanent')),
  source            TEXT    NOT NULL CHECK (source IN ('entity', 'group, traced', 'group, allocated')),
  allocation_basis  TEXT    NOT NULL,
  PRIMARY KEY (entity, fiscal_year, topic),
  FOREIGN KEY (entity, fiscal_year) REFERENCES entity,
  CHECK (source <> 'group, allocated' OR allocation_basis <> 'none')
);

CREATE TABLE conversion (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  account           TEXT    NOT NULL,
  topic             TEXT    NOT NULL,
  amount            NUMERIC NOT NULL CHECK (amount <> 0),
  PRIMARY KEY (entity, fiscal_year, account, topic),
  FOREIGN KEY (entity, fiscal_year, account) REFERENCES trial_balance,
  FOREIGN KEY (entity, fiscal_year, topic) REFERENCES conversion_topic
);
```

# Data Dictionary

Debits are positive, credits negative. Columns not listed here are [common columns](../Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `trial_balance` | `account_name` | Name of the account, with an English translation if it is in another language |
| | `group_account` | The one account of the group's chart that it belongs to |
| | `added` | Whether the account exists only under the group's standard |
| | `recorded_open`, `recorded_close` | Balance in the Entity's accounts at the start of the year and at its end; 0 at the start for income and expenses |
| | `converted_open` | Balance at the start of the year under the group's standard |
| `conversion_topic` | `topic` | Short name of the difference and heading of its column, the same for all Entities and every year |
| | `difference` | What the two standards do differently |
| | `kind` | `timing` if the difference reverses in later years, otherwise `permanent` |
| | `source` | Who determined the amounts: the Entity, or the group, either traced to the Entity's own transactions or allocated from a total |
| | `allocation_basis` | How a total was allocated, `none` if it was not |
| `conversion` | `amount` | What is added to `recorded_close` |

The converted balance is not a column: it is `recorded_close` plus the amounts of all topics.

# What the Group Decides

| Data | Decision |
| --- | --- |
| Topics | The list of differences and their names |
| Converted balances | Starting point of the full calculation: income is determined for each Entity under the standard of the Consolidated Financial Statements (Article 3.1.2) |
| `source` | Whether an allocated amount is accepted. An item recorded only in the consolidated accounts must be traced to its Entity (Commentary on Article 3.1.2, para. 3; Commentary on Article 4.4.1, para. 71.1). |
| `kind` | Where converting is not reasonably practicable, Article 3.1.3 allows the Entity's own standard if it is an accepted one and the accounts are reliable; permanent differences above EUR 1 million are then still conformed |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| `recorded_open`, `recorded_close`, `converted_open` and each topic add up to 0 | Ask for the missing line |
| Profit and tax as recorded agree with the financial statements | Ask for the reconciliation |
| `recorded_open` and `converted_open` equal last year's closing balances, with last year's profit moved to equity | Ask what changed |
| Each topic of all Entities adds up to the entry in the consolidated accounts | List the remainder with its reason |
| A timing difference has deferred tax in its column | Ask for the tax, or why there is none |
| An account used in another file has a line here | Ask for the account |
