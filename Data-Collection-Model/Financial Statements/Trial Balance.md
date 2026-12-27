# Trial Balance

The accounts of each Entity, as part of the [Subsidiary Data Collection Model](../Model.md). Every other document on the financial statements starts from an account of this one.

**Facts outside the accounts:** the company itself, in [Entities](../Entities.md).

# What Is Assumed

The trial balance arrives **under the standard of the Consolidated Financial Statements**. Who converted it, the Entity or the group, and how, is not part of this model. It must only meet these conditions:

- **Each Entity apart.** Income is determined for each Entity under that standard (Article 3.1.2). A conversion of the group's total does not meet this, unless every entry is traced to its Entity (Commentary on Article 3.1.2, para. 3; Commentary on Article 4.4.1, para. 71.1).
- **Deferred tax included.** The deferred tax on each conversion entry is part of the balances.
- **Before the consolidation.** Transactions between group Entities are not eliminated.
- **Before closing entries.** Income and expenses still have balances.

It is the same trial balance that is used for the Consolidated Financial Statements, not a second one.

# Table

```sql
CREATE TABLE trial_balance (
  entity          TEXT NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  account         TEXT NOT NULL,
  account_name    TEXT NOT NULL,
  group_account   TEXT NOT NULL,
  type            TEXT NOT NULL CHECK (type IN ('asset', 'liability', 'equity', 'other comprehensive income', 'income', 'expense')),
  opening         NUMERIC NOT NULL,
  closing         NUMERIC NOT NULL,
  pushed_down     BOOLEAN,
  price_adjusted  BOOLEAN,
  PRIMARY KEY (entity, fiscal_year, account),
  FOREIGN KEY (entity, fiscal_year) REFERENCES annual_cover,
  CHECK ((pushed_down IS NULL) = (type IN ('income', 'expense', 'other comprehensive income'))),
  CHECK ((price_adjusted IS NULL) = (type NOT IN ('income', 'expense')))
);
```

Every table on the financial statements begins with `entity`, `fiscal_year` and `account`, and refers to a line of this one.

# Data Dictionary

Debits are positive, credits negative. Columns not listed here are [common columns](../Model.md#common-columns).

| Column | Meaning |
| --- | --- |
| `group_account` | The one account of the group's chart that it belongs to |
| `opening`, `closing` | Balance at the start and end of the year; `opening` is 0 for income and expenses |
| `pushed_down` | For balance sheet accounts: whether the balance contains an amount of [push-down accounting](<Push-down Accounting.md>) |
| `price_adjusted` | For income and expenses: whether a [transfer pricing adjustment](<Intragroup Transactions.md>) changed the amount, in the accounts or for tax only |

# What the Group Decides

| Data | Decision |
| --- | --- |
| An Entity that cannot be converted | Where converting is not reasonably practicable, Article 3.1.3 allows the Entity's own standard if it is an accepted one and the accounts are reliable; permanent differences above EUR 1 million are then still conformed |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| `opening` and `closing` add up to 0 | Ask for the missing line |
| Profit and tax agree with the financial statements under the group's standard | Ask for the reconciliation |
| `opening` equals last year's `closing`, with last year's profit moved to equity | Ask what changed |
| The trial balances of all Entities add up to the consolidated accounts before consolidation entries | Ask which entry was made on the total only, and trace it to its Entity |
