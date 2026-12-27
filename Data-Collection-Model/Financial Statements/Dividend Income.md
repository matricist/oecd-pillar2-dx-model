# Dividend Income

The data that subsidiaries report about dividends, as part of the [Subsidiary Data Collection Model](../Model.md). What to report in which case is in the [Guide](<../Dividends and Shares Guide.md>).

**Starts from:** dividend income in the trial balance; for the payer, the dividends declared in its equity.

**Facts outside the accounts:** the holding, in [Shareholdings](<../Outside Financial Statements/Shareholdings.md>), and how the receiver's tax return treats the dividend, in [Tax Returns](<../Outside Financial Statements/Tax Returns.md>).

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
```

# Data Dictionary

Columns not listed here are [common columns](../Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `dividend_received`, `dividend_distributed` | `dist_date` | Date of the distribution, the same for both sides |
| | `gross` | Amount before tax withheld; for a dividend in kind, the value in the accounts |
| | `withheld` | Tax withheld at source, 0 if none |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Both questions are answered, and each yes has a row | Ask again |
| Dividends received add up to the dividend income accounts of the trial balance | Ask for the missing dividend |
| Every company that paid a dividend is in [Shareholdings](<../Outside Financial Statements/Shareholdings.md>) for that date | Ask for the holding |
| Each dividend between group Entities has a row from both sides | Ask the side that did not report it |
| Both sides report the same gross amount, currency and tax withheld | Ask both for the resolution and the tax receipt |
| Both sides record the dividend in the same Fiscal Year | Not an error by itself: keep both years, and ask for the reason |
