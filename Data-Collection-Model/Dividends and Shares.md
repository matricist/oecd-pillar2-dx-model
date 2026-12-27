# Dividends and Shares

The data that subsidiaries report about dividends and about gains and losses on shares and other equity interests, as part of the [Subsidiary Data Collection Model](Model.md). What to report in which case is in the [Guide](<Dividends and Shares Guide.md>).

The holdings themselves are not part of this subject. The group collects them apart, in [Shareholdings](Shareholdings.md).

# Questions

The questions go from the general to the specific: 1.1 is a part of 1 and applies only where 1 exists. Every Entity answers those of the first level each year, whether or not anything is recorded.

| | Question | Where it exists |
| --- | --- | --- |
| 1 | Did an **interest in a company**, in or outside the group, bring you income, a gain or a loss? | |
| 1.1 | Did a company **distribute a dividend to you**? | `dividend`, `dividend_taxation` |
| 1.2 | Did you **sell** or otherwise give up an interest? | `share_result` |
| 1.3 | Did its **value** change in your accounts: by fair value, under the equity method, or by impairment? | `share_result` |
| 2 | Did you **distribute a dividend** to a group Entity? | `dividend` |

A dividend within the group is reported by both sides, and the group compares the two.

**Accounts that test the answers:** dividend income; dividends declared in equity; changes in fair value, share of profit under the equity method, impairment, and gains and losses on sale, in profit or loss and in other comprehensive income.

# Tables

| Table | One row per | Checked against |
| --- | --- | --- |
| `dividend` | Dividend, from each side | Accounts; resolution, tax receipt |
| `dividend_taxation` | Dividend received | Tax return |
| `share_result` | Account, company and kind of result | Accounts; valuation, sale contract |

```sql
CREATE TABLE dividend (
  entity       TEXT NOT NULL,
  account      TEXT NOT NULL,
  payer        TEXT NOT NULL,
  receiver     TEXT NOT NULL,
  dist_date    DATE NOT NULL,
  gross        NUMERIC NOT NULL CHECK (gross > 0),
  withheld     NUMERIC NOT NULL CHECK (withheld >= 0),
  PRIMARY KEY (entity, payer, receiver, dist_date),
  FOREIGN KEY (entity, account) REFERENCES trial_balance,
  CHECK (entity IN (payer, receiver))
);

CREATE TABLE dividend_taxation (
  entity      TEXT NOT NULL,
  payer       TEXT NOT NULL,
  receiver    TEXT NOT NULL,
  dist_date   DATE NOT NULL,
  taxable     NUMERIC NOT NULL CHECK (taxable >= 0),
  creditable  NUMERIC NOT NULL CHECK (creditable >= 0),
  basket      TEXT NOT NULL,
  PRIMARY KEY (entity, payer, receiver, dist_date),
  FOREIGN KEY (entity, payer, receiver, dist_date) REFERENCES dividend,
  CHECK (entity = receiver)
);

CREATE TABLE share_result (
  entity       TEXT NOT NULL,
  account      TEXT NOT NULL,
  issuer       TEXT NOT NULL,
  kind         TEXT NOT NULL CHECK (kind IN ('equity method', 'fair value', 'impairment', 'disposal')),
  result_date  DATE NOT NULL,
  amount       NUMERIC NOT NULL,
  PRIMARY KEY (entity, account, issuer, kind, result_date),
  FOREIGN KEY (entity, account) REFERENCES trial_balance
);
```

# Data Dictionary

Columns not listed here are [common columns](Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `dividend` | `entity` | The company that reports the row: the receiver or the payer |
| | `dist_date` | Date of the distribution, the same for both |
| | `gross` | Amount before tax withheld |
| | `withheld` | Tax withheld at source, 0 if none |
| `dividend_taxation` | `taxable` | Amount included in the receiver's taxable income because of the dividend, with any gross-up and after any deduction or exemption tied to it; 0 if exempt |
| | `creditable` | Foreign tax on the dividend or on the profits behind it that the law allows as a credit |
| | `basket` | Name of the category of income within which credits may be used for one another, `none` if the law does not allow that |
| `share_result` | `kind` | Share of profit under the equity method, change in fair value, impairment or its reversal, or gain or loss on a sale |
| | `result_date` | Day of the sale; otherwise the last day of the year |
| | `amount` | Gain positive, loss negative |

Whether a gain or loss is in profit or loss or in other comprehensive income follows from its account.

What the group decides from these data is in the [Guide](<Dividends and Shares Guide.md#for-the-group>).

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Every question of the first level is answered, and every part of what exists; what exists has its rows, and a `note` where nothing is recorded in the accounts | Ask again |
| What exists has at least one part, where the question itself has no table | Ask what it refers to |
| Where the answer is no, the accounts named above have no such balance | Ask what the balance is |
| Dividends received add up to the dividend income accounts of the trial balance | Ask for the missing dividend |
| Every company outside the group that paid a dividend is in the [Shareholding File](Shareholdings.md) for that date | Ask for the holding |
| Each dividend between group Entities has a row from both sides | Ask the side that did not report it |
| Both sides report the same gross amount and tax withheld, at the exchange rate of the day, as in the resolution and the tax receipt | Ask both for the documents |
| Both sides record the dividend in the same Fiscal Year | Not an error by itself: keep both years, and ask for the reason |
| `share_result` adds up to the accounts it starts from | Ask for the missing company |
| Changes in fair value agree with the valuation, gains and losses on sale with the contract | Ask for the document |
| Every issuer outside the group is in the Shareholding File for the `result_date` | Ask for the holding |
| Every dividend received has a row in `dividend_taxation` | Ask for the working papers of the return |
