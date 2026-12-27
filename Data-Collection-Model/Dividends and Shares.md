# Dividends and Shares

The data that subsidiaries report about dividends, about gains and losses on shares and other equity interests, and about the holdings behind them, as part of the [Subsidiary Data Collection Model](Model.md). What to report in which case is in the [Guide](<Dividends and Shares Guide.md>).

**Starts from:** dividend income; for the payer, the dividends declared in its equity; and the accounts for changes in fair value, share of profit under the equity method, impairment, and gains and losses on sale, in profit or loss and in other comprehensive income.

**Holdings** are reported for the companies that appear there, and by every group Entity that holds shares in such a company, since the rights of the whole group are added up. The owners of the Entity itself are reported in the same table, once with the [Company File](<File Set.md>).

# Questions

Every Entity answers all seven for the Fiscal Year. An unanswered question is not a no.

1. Did you **receive** or accrue a dividend, from any company?
2. Did you **distribute** a dividend to a group Entity?
3. Did you record a change in **fair value** on shares, in profit or loss or in other comprehensive income?
4. Did you record a share of profit or loss under the **equity method**?
5. Did you record an **impairment** of shares, or reverse one?
6. Did you **sell** or otherwise give up shares?
7. Do you have a holding for which **nothing is recorded** in your accounts this year, such as one without income, an option, or an agreement on voting rights?

A dividend within the group is reported by both sides, and the group compares the two.

# Tables

| Table | One row per | Checked against |
| --- | --- | --- |
| `dividend` | Dividend, from each side | Accounts; resolution, tax receipt |
| `share_result` | Account, company and kind of result | Accounts; valuation, sale contract |
| `share_rights` | Holding, and each change of it | Share register, shareholder agreement |
| `share_movement` | Purchase or sale | Purchase or sale contract |
| `dividend_taxation` | Dividend received | Tax return |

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

CREATE TABLE share_rights (
  holder     TEXT NOT NULL,
  issuer     TEXT NOT NULL,
  from_date  DATE NOT NULL,
  rights     TEXT NOT NULL CHECK (rights IN ('all', 'profit', 'capital', 'reserves', 'voting')),
  share      NUMERIC NOT NULL CHECK (share BETWEEN 0 AND 1),
  PRIMARY KEY (holder, issuer, from_date, rights)
);

CREATE TABLE share_movement (
  holder       TEXT NOT NULL,
  issuer       TEXT NOT NULL,
  share_class  TEXT NOT NULL,
  move_date    DATE NOT NULL,
  shares       NUMERIC NOT NULL CHECK (shares <> 0),
  PRIMARY KEY (holder, issuer, share_class, move_date)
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
```

# Data Dictionary

Columns not listed here are [common columns](Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `dividend` | `entity` | The company that reports the row: the receiver or the payer |
| | `dist_date` | Date of the distribution, the same for both |
| | `gross` | Amount before tax withheld |
| | `withheld` | Tax withheld at source, 0 if none |
| `share_result` | `kind` | Share of profit under the equity method, change in fair value, impairment or its reversal, or gain or loss on a sale |
| | `result_date` | Day of the sale; otherwise the last day of the year |
| | `amount` | Gain positive, loss negative |
| `share_rights` | `from_date` | First day on which the share applies: one row for the start, and one for each later change |
| | `rights` | `all` if the holding carries the same share of profits, capital, reserves and votes, which is the usual case; otherwise one row for each |
| | `share` | Share of all such rights in the issuer, 0.25 for 25% |
| `share_movement` | `shares` | Purchase positive, sale negative |
| `dividend_taxation` | `taxable` | Amount included in the receiver's taxable income because of the dividend, with any gross-up and after any deduction or exemption tied to it; 0 if exempt |
| | `creditable` | Foreign tax on the dividend or on the profits behind it that the law allows as a credit |
| | `basket` | Name of the category of income within which credits may be used for one another, `none` if the law does not allow that |

Whether a gain or loss is in profit or loss or in other comprehensive income follows from its account.

`share_movement` is asked for only where the whole group holds less than 10% of the issuer. Only there does the length of the holding matter.

What the group decides from these data is in the [Guide](<Dividends and Shares Guide.md#for-the-group>).

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| All seven questions are answered; each yes has a row, or a note where nothing is recorded | Ask again |
| Dividends received add up to the dividend income accounts of the trial balance | Ask for the missing dividend |
| Every company that paid a dividend is in `share_rights` for that date | Ask for the holding |
| Each dividend between group Entities has a row from both sides | Ask the side that did not report it |
| Both sides report the same gross amount and tax withheld, at the exchange rate of the day, as in the resolution and the tax receipt | Ask both for the documents |
| Both sides record the dividend in the same Fiscal Year | Not an error by itself: keep both years, and ask for the reason |
| `share_result` adds up to the accounts it starts from | Ask for the missing company |
| Changes in fair value agree with the valuation, gains and losses on sale with the contract | Ask for the document |
| Every issuer is in `share_rights` for the `result_date` | Ask for the holding |
| The rights of all group Entities in an issuer add up to no more than 1 | Ask the holders |
| The owners that a group Entity names agree with the holdings that they report | Ask both |
| Every dividend received has a row in `dividend_taxation` | Ask for the working papers of the return |
