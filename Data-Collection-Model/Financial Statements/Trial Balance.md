# Trial Balance

The accounts of each subsidiary as recorded, and their conversion to the group's standard, as part of the [Subsidiary Data Collection Model](../Model.md). Every other file from the financial statements starts from an account of this one.

**Facts outside the accounts:** the company itself, in [Entities](../Entities.md).

# Who Does What

| Part | Filled in by | File |
| --- | --- | --- |
| Accounts with their recorded balances | The Entity | Annual File |
| Answers to the group's questions on the conversion | The Entity | Annual File |
| Conversion columns | The group | [Conversion File](<../File Set.md#conversion-file>) |

An Entity reports its accounts as they are, and does not convert them. The group knows its own standard, and converts every Entity in the same way. What it cannot know are the facts behind the accounts, so it asks for those.

# Form

The group adds the conversion to the submitted trial balance, line by line: one column for each difference between the standards, and the converted balance. An example, with debits positive and credits negative:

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

The answers on [push-down](<Push-down Accounting.md>) and [price adjustments](<Intragroup Transactions.md>), which are asked for every account, are filled in by the Entity on the same lines.

An Entity whose accounts already use the group's standard has no conversion columns and gets no questions.

# Questions on the Conversion

The group sends its questions with the Annual File, for the topics that concern the Entity. Examples:

| Topic | Facts asked for |
| --- | --- |
| Leases | Each contract: start, end, payments, extension options, discount rate |
| Development costs | Costs by project, the day on which it became feasible, start and length of use |
| Impairment | Impairments of earlier years, and whether their reason still exists |
| Pensions | Actuarial report: obligation, plan assets, gains and losses |
| Stock-based compensation | Plans, grant dates, vesting by instalment |
| Inventory | Cost formula used, and the amount under the group's formula |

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
  converted_open    NUMERIC,
  PRIMARY KEY (entity, fiscal_year, account),
  FOREIGN KEY (entity, fiscal_year) REFERENCES annual_cover,
  CHECK (NOT added OR (recorded_open = 0 AND recorded_close = 0))
);

CREATE TABLE conversion_topic (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  topic             TEXT    NOT NULL,
  difference        TEXT    NOT NULL,
  kind              TEXT    NOT NULL CHECK (kind IN ('timing', 'permanent')),
  source            TEXT    NOT NULL CHECK (source IN ('traced', 'allocated')),
  allocation_basis  TEXT    NOT NULL,
  PRIMARY KEY (entity, fiscal_year, topic),
  FOREIGN KEY (entity, fiscal_year) REFERENCES annual_cover,
  CHECK (source <> 'allocated' OR allocation_basis <> 'none')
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

CREATE TABLE conversion_question (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  topic             TEXT    NOT NULL,
  question          TEXT    NOT NULL,
  item              TEXT    NOT NULL,
  answer            TEXT    NOT NULL,
  PRIMARY KEY (entity, fiscal_year, topic, question, item),
  FOREIGN KEY (entity, fiscal_year) REFERENCES annual_cover
);
```

# Data Dictionary

Debits are positive, credits negative. Columns not listed here are [common columns](../Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `trial_balance` | `account_name` | Name of the account, with an English translation if it is in another language |
| | `group_account` | The one account of the group's chart that it belongs to |
| | `added` | Whether the group added the account because it exists only under its standard; no for every line that the Entity submits |
| | `recorded_open`, `recorded_close` | Balance in the Entity's accounts at the start of the year and at its end; 0 at the start for income and expenses |
| | `converted_open` | Balance at the start of the year under the group's standard, filled in by the group |
| `conversion_topic` | `topic` | Short name of the difference and heading of its column, the same for all Entities and every year |
| | `difference` | What the two standards do differently |
| | `kind` | `timing` if the difference reverses in later years, otherwise `permanent` |
| | `source` | `traced` if the amounts come from the Entity's own transactions, `allocated` if they are its part of a total |
| | `allocation_basis` | How a total was allocated, `none` if it was not |
| `conversion` | `amount` | What is added to `recorded_close` |
| `conversion_question` | `topic`, `question` | Filled in by the group |
| | `item` | The contract, project or plan that the answer is about, `all` if it is about none in particular |
| | `answer` | Filled in by the Entity |

`converted_open` is empty until the group has converted the Entity. The converted balance is not a column: it is `recorded_close` plus the amounts of all topics.

# What the Group Decides

| Data | Decision |
| --- | --- |
| Topics | The list of differences and their names |
| Converted balances | Starting point of the full calculation: income is determined for each Entity under the standard of the Consolidated Financial Statements (Article 3.1.2) |
| `source` | Whether an allocated amount is accepted. An item recorded only in the consolidated accounts must be traced to its Entity (Commentary on Article 3.1.2, para. 3; Commentary on Article 4.4.1, para. 71.1). |
| `kind` | Where converting is not reasonably practicable, Article 3.1.3 allows the Entity's own standard if it is an accepted one and the accounts are reliable; permanent differences above EUR 1 million are then still conformed |

# Checks

On receipt from the Entity:

| Check | If it fails |
| --- | --- |
| `recorded_open` and `recorded_close` add up to 0 | Ask for the missing line |
| Profit and tax as recorded agree with the financial statements | Ask for the reconciliation |
| `recorded_open` equals last year's `recorded_close`, with last year's profit moved to equity | Ask what changed |
| An account used in another file has a line here | Ask for the account |
| Every question on the conversion has an answer | Ask again |

After the conversion by the group:

| Check | If it fails |
| --- | --- |
| Each topic, and `converted_open`, add up to 0 | Find the missing line |
| `converted_open` equals last year's converted balance, with last year's profit moved to equity | Find what changed |
| Each topic of all Entities adds up to the entry in the consolidated accounts | List the remainder with its reason |
| A timing difference has deferred tax in its column | Add the tax, or the reason why there is none |
