# Dividends

What subsidiaries report about dividends, as part of the [Subsidiary Data Collection Model](Model.md). Subsidiaries report facts. The group decides whether a dividend is an Excluded Dividend, whether a holding is a Portfolio Shareholding, which elections apply, and how taxes are allocated.

# Questions

Every Entity answers both questions, also when the answer is no. An unanswered question is not a no.

1. Did you **distribute** a dividend to a group Entity in this Fiscal Year?
2. Did you **receive** or accrue a dividend in this Fiscal Year, from a group Entity or from any other?

Each yes leads to one row per dividend. A dividend within the group is therefore reported twice, once from each side, and the group compares the two. A dividend from outside the group has only the receiver's row.

For each dividend, both sides also state whether tax was **withheld**. No tax withheld is reported as 0.

# Tables

```sql
CREATE TABLE dividend_answer (
  entity        TEXT    NOT NULL,
  fiscal_year   INTEGER NOT NULL,
  distributed   BOOLEAN NOT NULL,      -- question 1
  received      BOOLEAN NOT NULL,      -- question 2
  PRIMARY KEY (entity, fiscal_year)
);

-- One dividend, as recorded by the Entity that distributed it
CREATE TABLE dividend_distributed (
  payer         TEXT    NOT NULL,
  share_class   TEXT    NOT NULL,
  dist_date     DATE    NOT NULL,      -- date of the distribution
  receiver      TEXT    NOT NULL,
  kind          TEXT    NOT NULL,      -- cash, in kind, deemed
  fiscal_year   INTEGER NOT NULL,      -- year in which the payer records it
  currency      TEXT    NOT NULL,
  gross         NUMERIC NOT NULL CHECK (gross > 0),      -- before tax withheld
  withheld      NUMERIC NOT NULL CHECK (withheld >= 0),  -- 0 if none
  account       TEXT    NOT NULL,      -- account in which the payer records it
  PRIMARY KEY (payer, share_class, dist_date, receiver, kind),
  FOREIGN KEY (payer, fiscal_year) REFERENCES dividend_answer (entity, fiscal_year)
);

-- One dividend, as recorded by the Entity that received it
CREATE TABLE dividend_received (
  payer         TEXT    NOT NULL,      -- group Entity or other company
  share_class   TEXT    NOT NULL,
  dist_date     DATE    NOT NULL,
  receiver      TEXT    NOT NULL,
  kind          TEXT    NOT NULL,
  fiscal_year   INTEGER NOT NULL,      -- year in which the receiver records it
  currency      TEXT    NOT NULL,
  gross         NUMERIC NOT NULL CHECK (gross > 0),
  withheld      NUMERIC NOT NULL CHECK (withheld >= 0),
  account       TEXT    NOT NULL,      -- account in which the receiver records it
  PRIMARY KEY (payer, share_class, dist_date, receiver, kind),
  FOREIGN KEY (receiver, fiscal_year) REFERENCES dividend_answer (entity, fiscal_year)
);

-- How the receiver's income tax treats the dividend
CREATE TABLE dividend_taxation (
  payer         TEXT    NOT NULL,
  share_class   TEXT    NOT NULL,
  dist_date     DATE    NOT NULL,
  receiver      TEXT    NOT NULL,
  kind          TEXT    NOT NULL,
  taxable       NUMERIC NOT NULL CHECK (taxable >= 0),   -- part included in taxable income, 0 if exempt
  tax_rate      NUMERIC NOT NULL CHECK (tax_rate BETWEEN 0 AND 1),
  credit        NUMERIC NOT NULL CHECK (credit >= 0),    -- foreign tax credit claimed, 0 if none
  PRIMARY KEY (payer, share_class, dist_date, receiver, kind),
  FOREIGN KEY (payer, share_class, dist_date, receiver, kind) REFERENCES dividend_received
);

-- Purchases and sales, only for holdings that the group asks about
CREATE TABLE share_movement (
  holder        TEXT    NOT NULL,
  issuer        TEXT    NOT NULL,
  share_class   TEXT    NOT NULL,
  move_date     DATE    NOT NULL,
  shares        NUMERIC NOT NULL CHECK (shares <> 0),    -- purchase positive, sale negative
  PRIMARY KEY (holder, issuer, share_class, move_date)
);
```

# Why Each Fact Is Asked

| Fact | The group uses it to decide |
| --- | --- |
| Payer, receiver, amount | Dividends left out of the Country-by-Country figures; Excluded Dividends (Article 3.2.1(b)) |
| Account | Whether the instrument is equity in the accounts, and where the dividend sits in the income statement |
| Share class and purchase dates | Whether a holding of less than 10% was held for a year. The year is tested for each receiver and class, and the shares bought last count as sold first (Commentary on Article 3.2.1(b), paras. 43 and 44). |
| Tax withheld, tax treatment | The taxes allocated to the distributing Entity: withholding tax and tax on a net basis (Article 4.3.2(e); Commentary, para. 60) |

- **Tax withheld** is a fact of each dividend, so subsidiaries report the amount.
- **Income tax on a dividend** is part of a tax on all the receiver's income. Subsidiaries report only how the dividend was treated, and the group works out its share. This applies with or without tax withheld, since a dividend can bear both.
- **Purchases and sales** are asked for only where the group as a whole holds less than 10%. At 10% or more, the holding period does not matter.

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Both questions are answered | Ask again |
| A yes has at least one row, and a no has none | Ask which is right |
| Each dividend between group Entities has a row from both sides | Ask the side that did not report it |
| Both sides report the same gross amount, currency and tax withheld | Ask both for the resolution and the tax receipt |
| Both sides record it in the same Fiscal Year | Not an error by itself: keep both years, and ask for the reason |
| The receiver's rows add up to its dividend income accounts | Ask for the missing dividend |
