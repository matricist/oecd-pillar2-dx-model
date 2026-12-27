# Dividends and Shareholdings

The data that subsidiaries report about the shares they hold and the dividends they distribute and receive, as part of the [Subsidiary Data Collection Model](Model.md). This document gives the tables and the meaning of each column. What to report in which case, and what the group does with it, is in the [Guide](<Dividends and Shareholdings Guide.md>).

# Questions

Every Entity answers all three, also when the answer is no. An unanswered question is not a no.

1. Did you **hold** shares or other equity interests in any company at any time in this Fiscal Year?
2. Did you **distribute** a dividend to a group Entity in this Fiscal Year?
3. Did you **receive** or accrue a dividend in this Fiscal Year, from any company?

# Tables

```sql
CREATE TABLE equity_answer (
  entity          TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  held            BOOLEAN NOT NULL,
  distributed     BOOLEAN NOT NULL,
  received        BOOLEAN NOT NULL,
  PRIMARY KEY (entity, fiscal_year)
);

CREATE TABLE shareholding (
  holder          TEXT    NOT NULL,
  issuer          TEXT    NOT NULL,
  share_class     TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  accounting      TEXT    NOT NULL CHECK (accounting IN ('cost', 'equity method', 'fair value')),
  currency        TEXT    NOT NULL,
  shares_open     NUMERIC NOT NULL CHECK (shares_open >= 0),
  shares_close    NUMERIC NOT NULL CHECK (shares_close >= 0),
  carrying_open   NUMERIC NOT NULL,
  carrying_close  NUMERIC NOT NULL,
  PRIMARY KEY (holder, issuer, share_class, fiscal_year),
  FOREIGN KEY (holder, fiscal_year) REFERENCES equity_answer (entity, fiscal_year)
);

CREATE TABLE share_rights (
  holder          TEXT    NOT NULL,
  issuer          TEXT    NOT NULL,
  share_class     TEXT    NOT NULL,
  from_date       DATE    NOT NULL,
  profit          NUMERIC NOT NULL CHECK (profit   BETWEEN 0 AND 1),
  capital         NUMERIC NOT NULL CHECK (capital  BETWEEN 0 AND 1),
  reserves        NUMERIC NOT NULL CHECK (reserves BETWEEN 0 AND 1),
  voting          NUMERIC NOT NULL CHECK (voting   BETWEEN 0 AND 1),
  PRIMARY KEY (holder, issuer, share_class, from_date)
);

CREATE TABLE share_movement (
  holder          TEXT    NOT NULL,
  issuer          TEXT    NOT NULL,
  share_class     TEXT    NOT NULL,
  move_date       DATE    NOT NULL,
  shares          NUMERIC NOT NULL CHECK (shares <> 0),
  counterparty    TEXT    NOT NULL,
  PRIMARY KEY (holder, issuer, share_class, move_date, counterparty)
);

CREATE TABLE share_result (
  holder          TEXT    NOT NULL,
  issuer          TEXT    NOT NULL,
  share_class     TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  kind            TEXT    NOT NULL CHECK (kind IN ('equity method', 'fair value', 'impairment', 'disposal')),
  result_date     DATE    NOT NULL,
  account         TEXT    NOT NULL,
  in_profit       BOOLEAN NOT NULL,
  amount          NUMERIC NOT NULL,
  PRIMARY KEY (holder, issuer, share_class, fiscal_year, kind, result_date, account),
  FOREIGN KEY (holder, issuer, share_class, fiscal_year) REFERENCES shareholding
);

CREATE TABLE dividend_distributed (
  payer           TEXT    NOT NULL,
  share_class     TEXT    NOT NULL,
  dist_date       DATE    NOT NULL,
  receiver        TEXT    NOT NULL,
  kind            TEXT    NOT NULL CHECK (kind IN ('cash', 'in kind')),
  fiscal_year     INTEGER NOT NULL,
  currency        TEXT    NOT NULL,
  gross           NUMERIC NOT NULL CHECK (gross > 0),
  withheld        NUMERIC NOT NULL CHECK (withheld >= 0),
  account         TEXT    NOT NULL,
  PRIMARY KEY (payer, share_class, dist_date, receiver, kind),
  FOREIGN KEY (payer, fiscal_year) REFERENCES equity_answer (entity, fiscal_year)
);

CREATE TABLE dividend_received (
  payer           TEXT    NOT NULL,
  share_class     TEXT    NOT NULL,
  dist_date       DATE    NOT NULL,
  receiver        TEXT    NOT NULL,
  kind            TEXT    NOT NULL CHECK (kind IN ('cash', 'in kind')),
  fiscal_year     INTEGER NOT NULL,
  currency        TEXT    NOT NULL,
  gross           NUMERIC NOT NULL CHECK (gross > 0),
  withheld        NUMERIC NOT NULL CHECK (withheld >= 0),
  account         TEXT    NOT NULL,
  PRIMARY KEY (payer, share_class, dist_date, receiver, kind),
  FOREIGN KEY (receiver, fiscal_year) REFERENCES equity_answer (entity, fiscal_year)
);

CREATE TABLE dividend_taxation (
  payer           TEXT    NOT NULL,
  share_class     TEXT    NOT NULL,
  dist_date       DATE    NOT NULL,
  receiver        TEXT    NOT NULL,
  kind            TEXT    NOT NULL,
  taxable         NUMERIC NOT NULL CHECK (taxable >= 0),
  tax_rate        NUMERIC NOT NULL CHECK (tax_rate BETWEEN 0 AND 1),
  foreign_tax     NUMERIC NOT NULL CHECK (foreign_tax >= 0),
  credit          NUMERIC NOT NULL CHECK (credit >= 0),
  basket          TEXT    NOT NULL,
  PRIMARY KEY (payer, share_class, dist_date, receiver, kind),
  FOREIGN KEY (payer, share_class, dist_date, receiver, kind) REFERENCES dividend_received
);
```

# Data Dictionary

Used in several tables:

| Column | Meaning |
| --- | --- |
| `entity`, `holder`, `payer`, `receiver`, `issuer`, `counterparty` | The company: the group's identifier for a group Entity, otherwise its registered name and country |
| `share_class` | Shares that carry the same rights and can replace each other. Common and preferred shares are two classes. |
| `fiscal_year` | The year in whose accounts the reporting Entity records the row |
| `currency` | Currency of the amounts in the row; for `share_result` and `dividend_taxation`, the currency of the Entity's accounts |
| `account` | Code of the account in the Entity's trial balance |

| Table | Column | Meaning |
| --- | --- | --- |
| `shareholding` | `accounting` | How the Entity's accounts measure the holding |
| | `shares_open`, `shares_close` | Number of shares at the start and end of the year |
| | `carrying_open`, `carrying_close` | Carrying value at the start and end of the year |
| `share_rights` | `from_date` | First day on which the percentages apply: one row for the start of the year, and one for each later change |
| | `profit`, `capital`, `reserves`, `voting` | Share of all such rights in the issuer that this holding carries, 0.25 for 25% |
| `share_movement` | `move_date` | Day on which the economic ownership passed |
| | `shares` | Purchase positive, sale negative |
| | `counterparty` | Seller or buyer |
| `share_result` | `kind` | Share of profit under the equity method, change in fair value, impairment or its reversal, or gain or loss on a sale |
| | `result_date` | Day of the sale; otherwise the last day of the year |
| | `in_profit` | Yes if recorded in profit or loss, no if in other comprehensive income or equity |
| | `amount` | Gain positive, loss negative |
| `dividend_distributed`, `dividend_received` | `dist_date` | Date of the distribution, the same for both sides |
| | `gross` | Amount before tax withheld; for a dividend in kind, the value in the accounts |
| | `withheld` | Tax withheld at source, 0 if none |
| `dividend_taxation` | `taxable` | Amount included in the receiver's taxable income because of the dividend, with any gross-up and after any deduction or exemption tied to it; 0 if exempt |
| | `tax_rate` | Rate of the receiver's corporate income tax on it |
| | `foreign_tax` | Foreign tax on the dividend or on the profits behind it that the law allows as a credit |
| | `credit` | Credit actually used against the tax on this dividend |
| | `basket` | Name of the category of income within which credits may be used for one another, `none` if the law does not allow that |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| All three questions are answered | Ask again |
| A yes has at least one row, and a no has none | Ask which is right |
| Opening shares and the year's movements give the closing shares | Ask for the missing purchase or sale |
| Opening shares and carrying value equal last year's closing | Ask what changed |
| Every company that paid a dividend is in `shareholding`, this year or last | Ask for the holding |
| Each dividend between group Entities has a row from both sides | Ask the side that did not report it |
| Both sides report the same gross amount, currency and tax withheld | Ask both for the resolution and the tax receipt |
| Both sides record the dividend in the same Fiscal Year | Not an error by itself: keep both years, and ask for the reason |
| Dividends received and share results add up to their accounts | Ask for the missing row |
| The owners that a group Entity names agree with the holdings that they report | Ask both |
