# Tax Returns

What was declared to and granted by tax authorities, as part of the [Subsidiary Data Collection Model](../Model.md). The tax may differ from the accounts, and the difference is what this file is for.

**Explains:** the charges and credits in [Current Tax](<../Financial Statements/Current Tax.md>), the losses in [Deferred Tax](<../Financial Statements/Deferred Tax.md>), and the taxation of items in [Dividend Income](<../Financial Statements/Dividend Income.md>) and [Intragroup Transactions](<../Financial Statements/Intragroup Transactions.md>).

**May exist without a trace in the accounts:** an assessment not yet recorded, a tax credit or tax loss for which nothing is recorded, or an open audit. The Entity answers this question in [Links](../Links.md).

# Tables

```sql
CREATE TABLE tax_return (
  entity          TEXT    NOT NULL,
  tax             TEXT    NOT NULL,
  jurisdiction    TEXT    NOT NULL,
  tax_year        INTEGER NOT NULL,
  status          TEXT    NOT NULL CHECK (status IN ('estimate', 'filed', 'assessed')),
  tax_group       TEXT    NOT NULL,
  taxable_income  NUMERIC NOT NULL,
  tax_rate        NUMERIC NOT NULL CHECK (tax_rate BETWEEN 0 AND 1),
  tax_due         NUMERIC NOT NULL,
  PRIMARY KEY (entity, tax, jurisdiction, tax_year, status)
);

CREATE TABLE credit_terms (
  entity          TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  credit          TEXT    NOT NULL,
  jurisdiction    TEXT    NOT NULL,
  law             TEXT    NOT NULL,
  cash_years      INTEGER CHECK (cash_years >= 0),
  transferable    BOOLEAN NOT NULL,
  granted         NUMERIC NOT NULL CHECK (granted >= 0),
  used            NUMERIC NOT NULL CHECK (used >= 0),
  PRIMARY KEY (entity, fiscal_year, credit, jurisdiction)
);

CREATE TABLE tax_loss (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  jurisdiction      TEXT    NOT NULL,
  loss_year         INTEGER NOT NULL,
  loss_open         NUMERIC NOT NULL CHECK (loss_open >= 0),
  added             NUMERIC NOT NULL CHECK (added >= 0),
  used              NUMERIC NOT NULL CHECK (used >= 0),
  lapsed            NUMERIC NOT NULL CHECK (lapsed >= 0),
  last_year         INTEGER,
  PRIMARY KEY (entity, fiscal_year, jurisdiction, loss_year)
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

CREATE TABLE loan_taxation (
  entity          TEXT    NOT NULL,
  lender          TEXT    NOT NULL,
  borrower        TEXT    NOT NULL,
  loan            TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  interest_taxed  NUMERIC NOT NULL,
  PRIMARY KEY (entity, lender, borrower, loan, fiscal_year),
  FOREIGN KEY (entity, lender, borrower, loan, fiscal_year) REFERENCES intragroup_loan
);

CREATE TABLE asset_taxation (
  seller          TEXT    NOT NULL,
  buyer           TEXT    NOT NULL,
  asset           TEXT    NOT NULL,
  transfer_date   DATE    NOT NULL,
  tax_basis       NUMERIC NOT NULL,
  PRIMARY KEY (seller, buyer, asset, transfer_date),
  FOREIGN KEY (seller, buyer, asset, transfer_date) REFERENCES asset_bought
);

CREATE TABLE tax_price_adjustment (
  entity          TEXT    NOT NULL,
  counterparty    TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  account         TEXT    NOT NULL,
  tax_year        INTEGER NOT NULL,
  source          TEXT    NOT NULL CHECK (source IN ('own return', 'audit', 'unilateral agreement', 'bilateral agreement')),
  currency        TEXT    NOT NULL,
  amount          NUMERIC NOT NULL CHECK (amount <> 0),
  PRIMARY KEY (entity, counterparty, fiscal_year, account, tax_year, source, currency),
  FOREIGN KEY (entity, fiscal_year, account) REFERENCES profit_account
);
```

# Data Dictionary

Columns not listed here are [common columns](../Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `tax_return` | `tax`, `jurisdiction`, `tax_year` | As in [Current Tax](<../Financial Statements/Current Tax.md>), so that charge and return meet |
| | `status` | One row at closing, one when filed, and one for each later assessment |
| | `tax_group` | Name of the tax consolidation group, `none` if the Entity files alone |
| `credit_terms` | `law` | The provision that grants the credit |
| | `cash_years` | Years after which an unused credit must be paid in cash or an equivalent; empty if it never is |
| | `transferable` | Whether the law lets the holder sell it |
| `tax_loss` | `loss_year` | Year in which the loss arose |
| | `last_year` | Last year in which it can be used, empty if it never lapses |
| `dividend_taxation` | `taxable` | Amount included in the receiver's taxable income because of the dividend, with any gross-up and after any deduction or exemption tied to it; 0 if exempt |
| | `tax_rate` | Rate of the receiver's corporate income tax on it |
| | `foreign_tax` | Foreign tax on the dividend or on the profits behind it that the law allows as a credit |
| | `credit` | Credit actually used against the tax on this dividend |
| | `basket` | Name of the category of income within which credits may be used for one another, `none` if the law does not allow that |
| `loan_taxation` | `interest_taxed` | For the lender, the part included in taxable income that no exclusion, exemption, deduction, credit or other benefit linked to it offsets; for the borrower, the part deducted |
| `asset_taxation` | `tax_basis` | Value of the asset for the buyer's income tax |
| `tax_price_adjustment` | `account` | The account whose amount the tax return corrects |
| | `amount` | Change in the taxable income of `tax_year` that the accounts of that year do not contain: increase positive |

# What the Group Decides

| Data | Decision |
| --- | --- |
| `credit_terms` | Whether the credit counts as income or lowers the tax (Articles 3.2.4 and 4.1.2(d)) |
| `tax_price_adjustment` | Whether the GloBE Income of the Entity and of the counterparty changes. For a unilateral adjustment this depends on the tax rates of the jurisdictions (Commentary on Article 3.2.3, paras. 98 to 103). For an earlier year Article 4.6.1 applies (para. 99). |
| `loan_taxation` | Article 3.2.7, together with [Intragroup Contracts](<Intragroup Contracts.md>) |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| `tax_due` agrees with the charge for that `tax_year` in the accounts | Ask for the reconciliation |
| Every dividend received, intragroup loan and asset bought has its row on taxation | Ask for the working papers of the return |
| Losses agree with the `tax loss` items of [Deferred Tax](<../Financial Statements/Deferred Tax.md>), recorded or not | Ask for the tax return |
| The other party reports the same price adjustment with the opposite sign | Not an error by itself: ask whether only one side was adjusted |
