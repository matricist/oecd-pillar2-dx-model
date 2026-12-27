# Intragroup Contracts

What group Entities agreed with each other, as part of the [Subsidiary Data Collection Model](../Model.md).

**Explains:** the rows of [Intragroup Transactions](<../Financial Statements/Intragroup Transactions.md>). Both parties submit a contract, and it is stored once, when both agree.

**May exist without a trace in the accounts:** services, licences, guarantees or leases without a charge, and loans without interest. The Entity answers this question in [Links](../Links.md).

# Tables

```sql
CREATE TABLE trade_terms (
  supplier        TEXT    NOT NULL,
  customer        TEXT    NOT NULL,
  kind            TEXT    NOT NULL CHECK (kind IN ('goods', 'services', 'licence', 'lease', 'guarantee', 'other')),
  fiscal_year     INTEGER NOT NULL,
  charged         BOOLEAN NOT NULL,
  price_method    TEXT    NOT NULL,
  PRIMARY KEY (supplier, customer, kind, fiscal_year)
);

CREATE TABLE transfer_contract (
  seller          TEXT    NOT NULL,
  buyer           TEXT    NOT NULL,
  asset           TEXT    NOT NULL,
  transfer_date   DATE    NOT NULL,
  kind            TEXT    NOT NULL CHECK (kind IN ('tangible', 'intangible', 'financial asset', 'liability', 'business')),
  currency        TEXT    NOT NULL,
  price           NUMERIC NOT NULL,
  price_method    TEXT    NOT NULL,
  PRIMARY KEY (seller, buyer, asset, transfer_date)
);

CREATE TABLE loan_contract (
  lender          TEXT    NOT NULL,
  borrower        TEXT    NOT NULL,
  loan            TEXT    NOT NULL,
  start_date      DATE    NOT NULL,
  end_date        DATE    NOT NULL,
  currency        TEXT    NOT NULL,
  interest_rate   NUMERIC NOT NULL,
  borrowed_for_it BOOLEAN NOT NULL,
  lent_on         BOOLEAN NOT NULL,
  PRIMARY KEY (lender, borrower, loan)
);
```

# Data Dictionary

Columns not listed here are [common columns](../Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `trade_terms` | `charged` | Whether a price was agreed; no for a service or guarantee given for nothing |
| `trade_terms`, `transfer_contract` | `price_method` | How the price was set: the method of the transfer pricing policy, or `none` |
| `transfer_contract` | `price` | Price agreed, whatever the accounts record |
| `loan_contract` | `interest_rate` | Rate at the end of the year, 0 for a loan without interest |
| | `borrowed_for_it` | Whether the lender borrowed the money in order to lend it |
| | `lent_on` | Whether the borrower lent the money on |

# What the Group Decides

| Data | Decision |
| --- | --- |
| `price_method`, `charged` | Whether the price is at arm's length (Article 3.2.3) |
| `loan_contract` | Whether interest paid by a Low-Tax Entity is left out of its expenses (Article 3.2.7) |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Both parties submit the same terms | Ask both for the contract |
| Every contract with a charge has a row in the accounts of both parties | Ask the side without one |
| Interest recorded is in line with `interest_rate` and the principal | Ask for the interest calculation |
