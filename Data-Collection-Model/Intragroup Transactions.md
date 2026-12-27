# Intragroup Transactions

The data that subsidiaries report about their transactions with other group Entities, as part of the [Subsidiary Data Collection Model](Model.md). Dividends are in [Dividend Income](<Dividend Income.md>), sales of shares in [Gains and Losses on Shares](<Gains and Losses on Shares.md>).

**Starts from:** the accounts for income, expenses, receivables, payables and loans with group Entities.

# Questions

Every Entity answers all four for the Fiscal Year. An unanswered question is not a no.

1. Did you **trade** with a group Entity: goods, services, licences, leases, guarantees or other charges?
2. Did you **transfer an asset** to a group Entity, or acquire one from it, other than inventory?
3. Did you **lend** to a group Entity, or borrow from one?
4. Was a price between you and a group Entity **adjusted for tax**, in your return, in an audit or in an agreement with a tax authority?

Both parties report each transaction, and the group compares the two sides. Entities in the same jurisdiction are included.

# Tables

```sql
CREATE TABLE intragroup_answer (
  entity          TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  traded          BOOLEAN NOT NULL,
  transferred     BOOLEAN NOT NULL,
  financed        BOOLEAN NOT NULL,
  adjusted        BOOLEAN NOT NULL,
  PRIMARY KEY (entity, fiscal_year)
);

CREATE TABLE intragroup_trade (
  entity          TEXT    NOT NULL,
  counterparty    TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  kind            TEXT    NOT NULL CHECK (kind IN ('goods', 'services', 'licence', 'lease', 'guarantee', 'other')),
  side            TEXT    NOT NULL CHECK (side IN ('income', 'expense')),
  currency        TEXT    NOT NULL,
  account         TEXT    NOT NULL,
  amount          NUMERIC NOT NULL,
  price_method    TEXT    NOT NULL,
  PRIMARY KEY (entity, counterparty, fiscal_year, kind, side, currency, account),
  FOREIGN KEY (entity, fiscal_year) REFERENCES intragroup_answer
);

CREATE TABLE asset_sold (
  seller          TEXT    NOT NULL,
  buyer           TEXT    NOT NULL,
  asset           TEXT    NOT NULL,
  transfer_date   DATE    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  kind            TEXT    NOT NULL,
  currency        TEXT    NOT NULL,
  price           NUMERIC NOT NULL,
  price_method    TEXT    NOT NULL,
  carrying        NUMERIC NOT NULL,
  gain            NUMERIC NOT NULL,
  account         TEXT    NOT NULL,
  PRIMARY KEY (seller, buyer, asset, transfer_date),
  FOREIGN KEY (seller, fiscal_year) REFERENCES intragroup_answer (entity, fiscal_year)
);

CREATE TABLE asset_bought (
  seller          TEXT    NOT NULL,
  buyer           TEXT    NOT NULL,
  asset           TEXT    NOT NULL,
  transfer_date   DATE    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  currency        TEXT    NOT NULL,
  price           NUMERIC NOT NULL,
  recorded        NUMERIC NOT NULL,
  tax_basis       NUMERIC NOT NULL,
  account         TEXT    NOT NULL,
  PRIMARY KEY (seller, buyer, asset, transfer_date),
  FOREIGN KEY (buyer, fiscal_year) REFERENCES intragroup_answer (entity, fiscal_year)
);

CREATE TABLE intragroup_loan (
  entity          TEXT    NOT NULL,
  lender          TEXT    NOT NULL,
  borrower        TEXT    NOT NULL,
  loan            TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  start_date      DATE    NOT NULL,
  end_date        DATE    NOT NULL,
  currency        TEXT    NOT NULL,
  principal       NUMERIC NOT NULL CHECK (principal >= 0),
  interest_rate   NUMERIC NOT NULL,
  interest        NUMERIC NOT NULL,
  interest_taxed  NUMERIC NOT NULL,
  on_lent         BOOLEAN NOT NULL,
  account         TEXT    NOT NULL,
  PRIMARY KEY (entity, lender, borrower, loan, fiscal_year),
  FOREIGN KEY (entity, fiscal_year) REFERENCES intragroup_answer,
  CHECK (entity IN (lender, borrower))
);

CREATE TABLE price_adjustment (
  entity          TEXT    NOT NULL,
  counterparty    TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  tax_year        INTEGER NOT NULL,
  kind            TEXT    NOT NULL,
  source          TEXT    NOT NULL CHECK (source IN ('own return', 'audit', 'unilateral agreement', 'bilateral agreement')),
  currency        TEXT    NOT NULL,
  amount          NUMERIC NOT NULL CHECK (amount <> 0),
  in_accounts     BOOLEAN NOT NULL,
  PRIMARY KEY (entity, counterparty, fiscal_year, tax_year, kind, source),
  FOREIGN KEY (entity, fiscal_year) REFERENCES intragroup_answer
);
```

# Data Dictionary

Columns not listed here are [common columns](<Model.md#common-columns>).

| Table | Column | Meaning |
| --- | --- | --- |
| `intragroup_trade` | `amount` | Total of the year with this counterparty, before eliminations |
| | `price_method` | How the price was set: the method of the transfer pricing policy, or `none` |
| `asset_sold`, `asset_bought` | `asset` | Name or number of the asset, the same for both sides |
| | `kind` | Tangible, intangible, financial asset, liability, or business as a whole |
| | `price` | Price agreed |
| `asset_sold` | `carrying` | Carrying value in the seller's accounts just before the transfer |
| | `gain` | Gain recorded by the seller, loss negative |
| `asset_bought` | `recorded` | Value at which the buyer recorded the asset |
| | `tax_basis` | Value of the asset for the buyer's income tax |
| `intragroup_loan` | `loan` | Number of the contract, the same for both sides |
| | `principal` | Amount outstanding at the end of the year |
| | `interest` | Interest of the year recorded by `entity`, positive for lender and borrower alike |
| | `interest_taxed` | For the lender, the part included in taxable income that no exclusion, exemption, deduction, credit or other benefit linked to it offsets; for the borrower, the part deducted |
| | `on_lent` | For the lender, whether it borrowed the money in order to lend it on; for the borrower, whether it lent the money on |
| `price_adjustment` | `tax_year` | Year whose price was changed |
| | `amount` | Change in the taxable income of `entity`: increase positive |
| | `in_accounts` | Whether the accounts were changed too |

# What the Group Decides

| Data | Decision |
| --- | --- |
| Both sides of a trade | Cross-border transactions must be in the same amount and at arm's length for both parties (Article 3.2.3). Within a jurisdiction the amounts must agree too (Commentary, para. 109). |
| `asset_sold`, `asset_bought` | Arm's length price and the buyer's carrying value for GloBE purposes (Commentary on Article 3.2.3, paras. 104.1 to 104.3); for a loss within one jurisdiction, whether to recompute it (para. 107) |
| `price_adjustment` | Whether the counterparty's GloBE Income changes as well, which depends on the tax rates of both jurisdictions (paras. 98 to 103) |
| `intragroup_loan` | Whether interest paid by a Low-Tax Entity is left out of its expenses (Article 3.2.7) |

Subsidiaries do not judge whether they are low-taxed or whether a price is at arm's length.

**Once only.** Transfers of assets other than inventory after 30 November 2021 and before the Transition Year of the seller's jurisdiction are reported in the first year, since the seller's carrying value can apply to them (Article 9.1.3).

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| All four questions are answered, and each yes has a row | Ask again |
| Income of one Entity equals the expense of the other, by kind | Ask both for the invoices and the period |
| Every asset and every loan has a row from both sides, with the same price, principal and rate | Ask the side that did not report it |
| `price` less `carrying` equals `gain` | Ask what else was recorded |
| The rows add up to the intragroup accounts of the trial balance | Ask for the missing counterparty |
