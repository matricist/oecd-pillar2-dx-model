# Intragroup Transactions

The data that subsidiaries report about their transactions with other group Entities, as part of the [Subsidiary Data Collection Model](../Model.md). Dividends are in [Dividend Income](<Dividend Income.md>), sales of shares in [Gains and Losses on Shares](<Gains and Losses on Shares.md>).

**Starts from:** the accounts for income, expenses, receivables, payables and loans with group Entities, and, for price adjustments, every profit or loss account.

**Facts outside the accounts:** what was agreed, in [Intragroup Contracts](<../Outside Financial Statements/Intragroup Contracts.md>), and what was taxed, in [Tax Returns](<../Outside Financial Statements/Tax Returns.md>).

# Questions

Every Entity answers the first three for the Fiscal Year, and the fourth for **each** profit or loss account. An unanswered question is not a no.

1. Did you **trade** with a group Entity: goods, services, licences, leases, guarantees or other charges?
2. Did you **transfer an asset** to a group Entity, or acquire one from it, other than inventory?
3. Did you **lend** to a group Entity, or borrow from one?
4. Was the amount in this account changed by a **transfer pricing adjustment**, or was it changed for tax only?
   - in the accounts, such as a year-end adjustment to reach a target margin;
   - for tax only, in your return, in an audit or in an agreement with a tax authority.

Both parties report each transaction, and the group compares the two sides. Entities in the same jurisdiction are included.

# Tables

```sql
CREATE TABLE intragroup_answer (
  entity          TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  traded          BOOLEAN NOT NULL,
  transferred     BOOLEAN NOT NULL,
  financed        BOOLEAN NOT NULL,
  PRIMARY KEY (entity, fiscal_year)
);

CREATE TABLE intragroup_trade (
  entity          TEXT    NOT NULL,
  supplier        TEXT    NOT NULL,
  customer        TEXT    NOT NULL,
  kind            TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  account         TEXT    NOT NULL,
  currency        TEXT    NOT NULL,
  amount          NUMERIC NOT NULL,
  PRIMARY KEY (entity, supplier, customer, kind, fiscal_year, account, currency),
  FOREIGN KEY (entity, fiscal_year) REFERENCES intragroup_answer,
  FOREIGN KEY (supplier, customer, kind, fiscal_year) REFERENCES trade_terms,
  CHECK (entity IN (supplier, customer))
);

CREATE TABLE asset_sold (
  seller          TEXT    NOT NULL,
  buyer           TEXT    NOT NULL,
  asset           TEXT    NOT NULL,
  transfer_date   DATE    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  account         TEXT    NOT NULL,
  currency        TEXT    NOT NULL,
  carrying        NUMERIC NOT NULL,
  gain            NUMERIC NOT NULL,
  PRIMARY KEY (seller, buyer, asset, transfer_date),
  FOREIGN KEY (seller, fiscal_year) REFERENCES intragroup_answer (entity, fiscal_year),
  FOREIGN KEY (seller, buyer, asset, transfer_date) REFERENCES transfer_contract
);

CREATE TABLE asset_bought (
  seller          TEXT    NOT NULL,
  buyer           TEXT    NOT NULL,
  asset           TEXT    NOT NULL,
  transfer_date   DATE    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  account         TEXT    NOT NULL,
  currency        TEXT    NOT NULL,
  recorded        NUMERIC NOT NULL,
  PRIMARY KEY (seller, buyer, asset, transfer_date),
  FOREIGN KEY (buyer, fiscal_year) REFERENCES intragroup_answer (entity, fiscal_year),
  FOREIGN KEY (seller, buyer, asset, transfer_date) REFERENCES transfer_contract
);

CREATE TABLE intragroup_loan (
  entity          TEXT    NOT NULL,
  lender          TEXT    NOT NULL,
  borrower        TEXT    NOT NULL,
  loan            TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  account         TEXT    NOT NULL,
  currency        TEXT    NOT NULL,
  principal       NUMERIC NOT NULL CHECK (principal >= 0),
  interest        NUMERIC NOT NULL,
  PRIMARY KEY (entity, lender, borrower, loan, fiscal_year),
  FOREIGN KEY (entity, fiscal_year) REFERENCES intragroup_answer,
  FOREIGN KEY (lender, borrower, loan) REFERENCES loan_contract,
  CHECK (entity IN (lender, borrower))
);

CREATE TABLE profit_account (
  entity          TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  account         TEXT    NOT NULL,
  in_accounts     BOOLEAN NOT NULL,
  for_tax         BOOLEAN NOT NULL,
  PRIMARY KEY (entity, fiscal_year, account),
  FOREIGN KEY (entity, fiscal_year, account) REFERENCES trial_balance
);

CREATE TABLE price_adjustment (
  entity          TEXT    NOT NULL,
  counterparty    TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  account         TEXT    NOT NULL,
  price_year      INTEGER NOT NULL,
  source          TEXT    NOT NULL CHECK (source IN ('year-end adjustment', 'audit', 'unilateral agreement',
                    'bilateral agreement')),
  currency        TEXT    NOT NULL,
  amount          NUMERIC NOT NULL CHECK (amount <> 0),
  PRIMARY KEY (entity, counterparty, fiscal_year, account, price_year, source, currency),
  FOREIGN KEY (entity, fiscal_year, account) REFERENCES profit_account
);
```

# Data Dictionary

Columns not listed here are [common columns](../Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `intragroup_trade` | `amount` | Total of the year, before eliminations. The supplier reports it as income, the customer as expense, both as positive amounts. |
| `asset_sold`, `asset_bought` | `asset` | Name or number of the asset, the same for both sides |
| `asset_sold` | `carrying` | Carrying value in the seller's accounts just before the transfer |
| | `gain` | Gain recorded by the seller, loss negative |
| `asset_bought` | `recorded` | Value at which the buyer recorded the asset |
| `intragroup_loan` | `loan` | Number of the contract, the same for both sides |
| | `principal` | Amount outstanding at the end of the year |
| | `interest` | Interest of the year recorded by `entity`, positive for lender and borrower alike |
| `profit_account` | `in_accounts`, `for_tax` | The answers: one row for every profit or loss account, yes or no for each |
| `price_adjustment` | `price_year` | Year whose price was changed |
| | `amount` | Change in the profit of the Fiscal Year: increase positive |

# What the Group Decides

| Data | Decision |
| --- | --- |
| Both sides of a trade | Cross-border transactions must be in the same amount and at arm's length for both parties (Article 3.2.3). Within a jurisdiction the amounts must agree too (Commentary, para. 109). |
| `asset_sold`, `asset_bought` | Arm's length price and the buyer's carrying value for GloBE purposes (Commentary on Article 3.2.3, paras. 104.1 to 104.3); for a loss within one jurisdiction, whether to recompute it (para. 107) |
| `price_adjustment` | Where the tax return uses the price in the accounts, no adjustment is expected unless a tax authority requires one (para. 97). A price that differs for tax is in [Tax Returns](<../Outside Financial Statements/Tax Returns.md>). |

Subsidiaries do not judge whether they are low-taxed or whether a price is at arm's length.

**Once only.** Transfers of assets other than inventory after 30 November 2021 and before the Transition Year of the seller's jurisdiction are reported in the first year, since the seller's carrying value can apply to them (Article 9.1.3).

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| The first three questions are answered, and each yes has a row | Ask again |
| Every profit or loss account of the trial balance has a row in `profit_account`; every yes for `in_accounts` has a row in `price_adjustment`, every yes for `for_tax` one in `tax_price_adjustment` | Ask for the missing accounts |
| The other party reports the same adjustment with the opposite sign | Not an error by itself: ask whether only one side was adjusted |
| Income of one Entity equals the expense of the other, by kind | Ask both for the invoices and the period |
| Every asset and every loan has a row from both sides | Ask the side that did not report it |
| `price` of the contract less `carrying` equals `gain`, and `price` equals `recorded` | Ask at which value the transfer was recorded, and why |
| The rows add up to the intragroup accounts of the trial balance | Ask for the missing counterparty |
