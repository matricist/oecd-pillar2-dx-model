# Dividend Income

The data that subsidiaries report about dividends, as part of the [Subsidiary Data Collection Model](Model.md). What to report in which case is in the [Guide](<Dividends and Shares Guide.md>).

**Starts from:** dividend income in the trial balance; for the payer, the dividends declared in its equity.

**Leads to:** the [holding](Shareholdings.md) on which the dividend was paid, the tax withheld, and the receiver's income tax.

# Questions

Every Entity answers both for the Fiscal Year. An unanswered question is not a no.

1. Did you **receive** or accrue a dividend, from any company?
2. Did you **distribute** a dividend to a group Entity?

A dividend within the group is reported by both sides, and the group compares the two.

# Tables

```sql
CREATE TABLE dividend_answer (
  entity          TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  received        BOOLEAN NOT NULL,
  distributed     BOOLEAN NOT NULL,
  PRIMARY KEY (entity, fiscal_year)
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
  FOREIGN KEY (receiver, fiscal_year) REFERENCES dividend_answer (entity, fiscal_year)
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
  FOREIGN KEY (payer, fiscal_year) REFERENCES dividend_answer (entity, fiscal_year)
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

Columns not listed here are [common columns](<Model.md#common-columns>).

| Table | Column | Meaning |
| --- | --- | --- |
| `dividend_received`, `dividend_distributed` | `dist_date` | Date of the distribution, the same for both sides |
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
| Both questions are answered, and each yes has a row | Ask again |
| Dividends received add up to the dividend income accounts of the trial balance | Ask for the missing dividend |
| Every company that paid a dividend is in [Shareholdings](Shareholdings.md) for that date | Ask for the holding |
| Each dividend between group Entities has a row from both sides | Ask the side that did not report it |
| Both sides report the same gross amount, currency and tax withheld | Ask both for the resolution and the tax receipt |
| Both sides record the dividend in the same Fiscal Year | Not an error by itself: keep both years, and ask for the reason |
