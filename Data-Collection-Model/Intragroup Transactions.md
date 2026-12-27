# Intragroup Transactions

The data that subsidiaries report about their transactions with other group Entities: what was recorded, agreed and taxed, as part of the [Subsidiary Data Collection Model](Model.md). Dividends and sales of shares are in [Dividends and Shares](<Dividends and Shares.md>).

# Questions

The questions go from the general to the specific. Every Entity answers those of the first level each year, whether or not anything is recorded. A question below is asked only after a yes to the one above it.

| | Question | After a yes |
| --- | --- | --- |
| 1 | Do you have any **dealings with a group Entity**, with or without a charge? | 1.1 to 1.4 |
| 1.1 | Do you **supply** it, or does it supply you: goods, services, staff, licences, leases, guarantees or anything else? | `trade_terms`, `intragroup_trade` |
| 1.2 | Did an **asset** other than inventory pass between you? | `transfer_contract`, `asset_transfer`; for the buyer `asset_taxation` |
| 1.3 | Is there a **loan** between you, with or without interest? | `loan_contract`, `intragroup_loan`, `loan_taxation` |
| 1.4 | Was a **price** between you changed afterwards? | 1.4.1, 1.4.2 |
| 1.4.1 | Was it changed **in your accounts**, such as to reach a target margin? | `price_adjusted` for each profit or loss account in the [Trial Balance](<Trial Balance.md>), `price_adjustment` |
| 1.4.2 | Was it changed **for tax only**: in a return, an audit or an agreement with a tax authority? | `price_adjusted` for each profit or loss account in the [Trial Balance](<Trial Balance.md>), `tax_price_adjustment` |

Both parties report each transaction, and the group compares the two sides. Entities in the same jurisdiction are included. Both also submit each contract, and it is stored once, when both agree.

**Accounts that test the answers:** income, expenses, receivables, payables and loans with group Entities; for price adjustments, every profit or loss account.

# Tables

| Table | One row per | Checked against |
| --- | --- | --- |
| `trade_terms` | Supplier, customer and kind | Contract, transfer pricing policy |
| `intragroup_trade` | Account, supplier, customer and kind | Accounts; invoices |
| `transfer_contract` | Asset transferred | Contract |
| `asset_transfer` | Asset transferred, from each side | Accounts; contract |
| `loan_contract` | Loan | Contract |
| `intragroup_loan` | Loan, from each side | Accounts; contract, interest calculation |
| `price_adjustment` | Account, counterparty and year | Accounts; transfer pricing calculation |
| `tax_price_adjustment` | Account, counterparty and year | Tax return, assessment, agreement with a tax authority |
| `loan_taxation` | Loan, from each side | Tax return |
| `asset_taxation` | Asset bought | Tax return |

```sql
CREATE TABLE trade_terms (
  supplier      TEXT NOT NULL,
  customer      TEXT NOT NULL,
  kind          TEXT NOT NULL CHECK (kind IN ('goods', 'services', 'staff', 'licence', 'lease', 'guarantee', 'other')),
  price_method  TEXT NOT NULL,
  PRIMARY KEY (supplier, customer, kind)
);

CREATE TABLE intragroup_trade (
  entity       TEXT NOT NULL,
  account      TEXT NOT NULL,
  supplier     TEXT NOT NULL,
  customer     TEXT NOT NULL,
  kind         TEXT NOT NULL,
  amount       NUMERIC NOT NULL,
  PRIMARY KEY (entity, account, supplier, customer, kind),
  FOREIGN KEY (entity, account) REFERENCES trial_balance,
  FOREIGN KEY (supplier, customer, kind) REFERENCES trade_terms,
  CHECK (entity IN (supplier, customer))
);

CREATE TABLE transfer_contract (
  seller         TEXT NOT NULL,
  buyer          TEXT NOT NULL,
  asset          TEXT NOT NULL,
  transfer_date  DATE NOT NULL,
  price          NUMERIC NOT NULL,
  price_method   TEXT NOT NULL,
  PRIMARY KEY (seller, buyer, asset, transfer_date)
);

CREATE TABLE asset_transfer (
  entity         TEXT NOT NULL,
  account        TEXT NOT NULL,
  seller         TEXT NOT NULL,
  buyer          TEXT NOT NULL,
  asset          TEXT NOT NULL,
  transfer_date  DATE NOT NULL,
  carrying       NUMERIC NOT NULL,
  gain           NUMERIC NOT NULL,
  PRIMARY KEY (entity, seller, buyer, asset, transfer_date),
  FOREIGN KEY (entity, account) REFERENCES trial_balance,
  FOREIGN KEY (seller, buyer, asset, transfer_date) REFERENCES transfer_contract,
  CHECK (entity = seller OR (entity = buyer AND gain = 0))
);

CREATE TABLE loan_contract (
  lender         TEXT NOT NULL,
  borrower       TEXT NOT NULL,
  loan           TEXT NOT NULL,
  end_date       DATE NOT NULL,
  interest_rate  NUMERIC NOT NULL,
  PRIMARY KEY (lender, borrower, loan)
);

CREATE TABLE intragroup_loan (
  entity       TEXT NOT NULL,
  account      TEXT NOT NULL,
  lender       TEXT NOT NULL,
  borrower     TEXT NOT NULL,
  loan         TEXT NOT NULL,
  interest     NUMERIC NOT NULL,
  PRIMARY KEY (entity, lender, borrower, loan),
  FOREIGN KEY (entity, account) REFERENCES trial_balance,
  FOREIGN KEY (lender, borrower, loan) REFERENCES loan_contract,
  CHECK (entity IN (lender, borrower))
);

CREATE TABLE price_adjustment (
  entity        TEXT NOT NULL,
  account       TEXT NOT NULL,
  counterparty  TEXT NOT NULL,
  price_year    INTEGER NOT NULL,
  amount        NUMERIC NOT NULL CHECK (amount <> 0),
  PRIMARY KEY (entity, account, counterparty, price_year),
  FOREIGN KEY (entity, account) REFERENCES trial_balance
);

CREATE TABLE tax_price_adjustment (
  entity          TEXT NOT NULL,
  account         TEXT NOT NULL,
  counterparty    TEXT NOT NULL,
  price_year      INTEGER NOT NULL,
  agreed_by_both  BOOLEAN NOT NULL,
  amount          NUMERIC NOT NULL CHECK (amount <> 0),
  PRIMARY KEY (entity, account, counterparty, price_year, agreed_by_both),
  FOREIGN KEY (entity, account) REFERENCES trial_balance
);

CREATE TABLE loan_taxation (
  entity          TEXT NOT NULL,
  lender          TEXT NOT NULL,
  borrower        TEXT NOT NULL,
  loan            TEXT NOT NULL,
  interest_taxed  NUMERIC NOT NULL,
  PRIMARY KEY (entity, lender, borrower, loan),
  FOREIGN KEY (entity, lender, borrower, loan) REFERENCES intragroup_loan
);

CREATE TABLE asset_taxation (
  entity         TEXT NOT NULL,
  seller         TEXT NOT NULL,
  buyer          TEXT NOT NULL,
  asset          TEXT NOT NULL,
  transfer_date  DATE NOT NULL,
  tax_basis      NUMERIC NOT NULL,
  PRIMARY KEY (entity, seller, buyer, asset, transfer_date),
  FOREIGN KEY (entity, seller, buyer, asset, transfer_date) REFERENCES asset_transfer,
  CHECK (entity = buyer)
);
```

# Data Dictionary

Columns not listed here are [common columns](Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| All | `entity` | The company that reports the row; each party reports its own |
| `trade_terms`, `transfer_contract` | `price_method` | How the price was set: the method of the transfer pricing policy, or `none` if nothing is charged |
| `intragroup_trade` | `amount` | Total of the year, before eliminations, positive for both parties |
| `transfer_contract` | `price` | Price agreed, whatever the accounts record |
| `asset_transfer` | `asset` | Name or number of the asset, the same for both parties |
| | `carrying` | For the seller, the carrying value just before the transfer; for the buyer, the value at which it recorded the asset |
| | `gain` | Gain recorded by the seller, loss negative; 0 for the buyer |
| `loan_contract` | `loan` | Number of the contract, the same for both parties |
| | `interest_rate` | Rate at the end of the year, 0 for a loan without interest |
| `intragroup_loan` | `interest` | Interest of the year, positive for both parties; 0 for a loan without interest |
| `price_adjustment` | `price_year` | Year whose price was changed |
| | `amount` | Change in the profit of the Fiscal Year: increase positive |
| `tax_price_adjustment` | `account` | The account whose amount the tax return corrects |
| | `agreed_by_both` | Whether the tax authorities of both parties agreed on the price |
| | `amount` | Change in the taxable income of `price_year` that the accounts of that year do not contain: increase positive |
| `loan_taxation` | `interest_taxed` | For the lender, the part included in taxable income that no exclusion, exemption, deduction, credit or other benefit linked to it offsets; for the borrower, the part deducted |
| `asset_taxation` | `tax_basis` | Value of the asset for the buyer's income tax |

# What the Group Decides

| Data | Decision |
| --- | --- |
| Both sides of a trade | Cross-border transactions must be in the same amount and at arm's length for both parties (Article 3.2.3). Within a jurisdiction the amounts must agree too (Commentary, para. 109). |
| `asset_transfer` | Arm's length price and the buyer's carrying value for GloBE purposes (Commentary on Article 3.2.3, paras. 104.1 to 104.3); for a loss within one jurisdiction, whether to recompute it (para. 107) |
| `price_adjustment` | Where the tax return uses the price in the accounts, no adjustment is expected unless a tax authority requires one (para. 97). A price that differs for tax is in `tax_price_adjustment`. |
| `price_method` | Whether the price is at arm's length (Article 3.2.3) |
| `loan_contract`, `loan_taxation` | Whether interest paid by a Low-Tax Entity is left out of its expenses (Article 3.2.7). Loans that pass money on from one Entity to the next are found by comparing the loans of all Entities. |
| `tax_price_adjustment` | Whether the GloBE Income of the Entity and of the counterparty changes. Unless both authorities agreed, this depends on the tax rates of the jurisdictions (Commentary on Article 3.2.3, paras. 98 to 103). For an earlier year Article 4.6.1 applies (para. 99). |

Subsidiaries do not judge whether they are low-taxed or whether a price is at arm's length.

**Once only.** Transfers of assets other than inventory after 30 November 2021 and before the Transition Year of the seller's jurisdiction are reported in the first year, since the seller's carrying value can apply to them (Article 9.1.3).

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Every question of the first level is answered, and every one below a yes; each yes has its rows, and a `note` where nothing is recorded in the accounts | Ask again |
| A yes that opens only further questions is followed by a yes to one of them | Ask what it refers to |
| Where the answer is no, the accounts named above have no such balance | Ask what the balance is |
| Every yes in `price_adjusted` has a row in `price_adjustment` or `tax_price_adjustment` | Ask for the adjustment |
| `price_adjustment` agrees with the transfer pricing calculation | Ask for the calculation |
| The other party reports the same adjustment with the opposite sign | Not an error by itself: ask whether only one side was adjusted |
| Income of one Entity equals the expense of the other, by kind | Ask both for the invoices and the period |
| Every asset and every loan has a row from both sides | Ask the side that did not report it |
| `price` of the contract less the seller's `carrying` equals `gain`, and `price` equals the buyer's `carrying` | Ask at which value the transfer was recorded, and why |
| The rows add up to the intragroup accounts of the trial balance | Ask for the missing counterparty |
| Both parties submit the same terms | Ask both for the contract |
| Every contract with a price has a row in the accounts of both parties | Ask the side without one |
| Interest recorded is in line with `interest_rate` and the principal | Ask for the interest calculation |
| Every intragroup loan and every asset bought from the group has its row on taxation | Ask for the working papers of the return |
