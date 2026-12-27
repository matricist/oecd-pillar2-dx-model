# Acquisitions

How the Entity was acquired, and what of it is in its own accounts, as part of the [Subsidiary Data Collection Model](Model.md). When a company is acquired, its buyer measures its assets and liabilities at fair value. Push-down accounting records those values in the accounts of the acquired company itself.

# Questions

The questions go from the general to the specific. Every Entity answers those of the first level each year, whether or not anything is recorded. A question below is asked only after a yes to the one above it.

| | Question | After a yes |
| --- | --- | --- |
| 1 | Was your company, or a business that you now hold, **acquired** from outside the group at any time? | `acquisition`, 1.1 |
| 1.1 | Do **your own accounts** contain fair values or goodwill from that acquisition? The price that you yourself paid for an asset does not count. | 1.1.1 |
| 1.1.1 | **Which** balance sheet accounts contain them? Each account has an answer. | `pushed_down` in the [Trial Balance](<Trial Balance.md>), `push_down` |

**Accounts that test the answers:** goodwill, and every balance sheet account whose value comes from an acquisition, including deferred tax and equity.

# Tables

| Table | One row per | Checked against |
| --- | --- | --- |
| `acquisition` | Acquired company or business | Purchase contract |
| `push_down` | Account and acquisition | Accounts; purchase price allocation |

```sql
CREATE TABLE acquisition (
  entity            TEXT NOT NULL,
  acquisition       TEXT NOT NULL,
  acquisition_date  DATE NOT NULL,
  records_kept      BOOLEAN NOT NULL,
  PRIMARY KEY (entity, acquisition),
  FOREIGN KEY (entity) REFERENCES entity
);

CREATE TABLE push_down (
  entity         TEXT NOT NULL,
  account        TEXT NOT NULL,
  acquisition    TEXT NOT NULL,
  closing        NUMERIC NOT NULL,
  profit_effect  NUMERIC NOT NULL,
  PRIMARY KEY (entity, account, acquisition),
  FOREIGN KEY (entity, account) REFERENCES trial_balance,
  FOREIGN KEY (entity, acquisition) REFERENCES acquisition
);
```

# Data Dictionary

Columns not listed here are [common columns](Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `acquisition` | `entity` | The acquired company, or the one that now holds the acquired business |
| | `acquisition_date` | Day on which control passed |
| | `records_kept` | Whether the values without purchase accounting are known from records |
| `push_down` | `acquisition` | Name of the acquired company or business |
| | `closing` | Part of the closing balance that exists only because of push-down |
| | `profit_effect` | Effect of that part on the profit of the year, such as extra depreciation, impairment of goodwill or deferred tax: gain positive, loss negative. 0 for equity accounts |

As in the [Trial Balance](<Trial Balance.md>), debits are positive and credits negative.

# What the Group Decides

| Use | Push-down amounts |
| --- | --- |
| Income, acquisition on or after 1 December 2021 | Removed (Commentary on Article 3.1.2, para. 4) |
| Income, earlier acquisition | Removed, unless the records do not allow it. If they stay, the deferred tax of the acquisition is counted too (para. 4). |
| Substance-based Income Exclusion | Kept: the values of the Consolidated Financial Statements count, with purchase accounting (Commentary on Article 5.3.5, para. 49) |
| Transitional CbCR Safe Harbour | The accounts qualify only under conditions, and an impairment of goodwill may have to be added back (Commentary, Transitional CbCR Safe Harbour, paras. 9.3 to 9.5) |

The same amount is removed for income and kept for the exclusion, so it is reported apart and not corrected by the subsidiary.

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Every question of the first level is answered, and every one below a yes; each yes has its rows, and a `note` where nothing is recorded in the accounts | Ask again |
| Where the answer is no, the accounts named above have no such balance | Ask what the balance is |
| After a yes to question 1.1, every balance sheet account of the trial balance has an answer in `pushed_down` | Ask for the missing accounts |
| Every account with a yes has a row in `push_down`, and a no has none | Ask which is right |
| `closing` of all accounts of one acquisition, equity included, adds up to 0 | Ask for the entries of the acquisition |
| `closing` agrees with the purchase price allocation, less what was depreciated or impaired since | Ask for the calculation |
| An Entity that the group acquired and that answers no to question 1.1 | Confirm with the group's accounting team that the amounts are held in the consolidation |
| The date agrees with the group's list of acquisitions | Ask both |
