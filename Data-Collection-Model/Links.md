# Links

How the data [from the financial statements](Model.md#subjects) and the facts outside them meet, as part of the [Subsidiary Data Collection Model](Model.md). An amount in the accounts does not say why it is there, and a fact outside them does not say whether it was recorded. Each side is therefore checked against the other.

# From the Accounts to the Facts

| In the accounts | Shared key | Outside the accounts | An amount without a fact |
| --- | --- | --- | --- |
| `trial_balance` | `entity`, through `annual_cover` | `entity` | Ask who the company is |
| `push_down` | `entity`, `acquisition` | `acquisition` | Ask for the purchase contract |
| `dividend` | `payer`, `receiver`, on `dist_date` | `share_rights` | Ask for the holding |
| `share_result` | `entity` as holder, `issuer`, on `result_date` | `share_rights` | Ask for the holding or the sale |
| `tangible_asset` | `entity`, `fiscal_year`, `asset_group` | `asset_use` | Ask what the assets are used for |
| `payroll_cost` | `entity`, `fiscal_year`, `staff_group` | `staff_group` | Ask who the staff are |
| `intragroup_trade` | `supplier`, `customer`, `kind`, `fiscal_year` | `trade_terms` | Ask for the contract |
| `asset_transfer` | `seller`, `buyer`, `asset`, `transfer_date` | `transfer_contract` | Ask for the contract |
| `intragroup_loan` | `lender`, `borrower`, `loan` | `loan_contract` | Ask for the contract |
| `tax_credit` | `jurisdiction`, `credit` | `credit_terms` | Ask for the law |
| `tax_charge` | `entity`, `tax`, `jurisdiction`, `tax_year` | `tax_return` | Ask for the return, unless the tax has none, such as tax withheld |
| `deferred_tax` with cause `tax loss` | `entity`, `fiscal_year` | `tax_loss` | Ask for the return |

Every table in the accounts refers to a line of `trial_balance` by `entity`, `fiscal_year` and `account`; `deferred_tax_movement` does so through its item.

The tax treatment of a recorded item refers back to it: `dividend_taxation` to `dividend`, `loan_taxation` to `intragroup_loan`, `asset_taxation` to `asset_transfer`, and `tax_price_adjustment` to `trial_balance`.

Where the key is the same on both sides, the tables enforce the link: a row in the accounts is not accepted without its fact. Links on a date, and those to `tax_return` and `tax_loss`, are checked on receipt.

# From the Facts to the Accounts

A fact with no amount in the accounts is either an error or something that the accounts cannot show. Every Entity therefore answers, for each file outside the accounts:

Is there anything in this subject for which **nothing is recorded** in your accounts?

The answers are rows of `answer`, like those to the questions of each document ([File Set](<File Set.md#cover-and-answers>)). A yes needs a `note`: what it is, and why nothing is recorded.

| Check | If it fails |
| --- | --- |
| Every document outside the financial statements has an answer | Ask again |
| Every fact without an amount in the accounts is covered by a yes | Ask whether the amount is missing or was never recorded |

# Order

The [Company File](<File Set.md>) is loaded first, then the cover of the Annual Package. The facts and the trial balance follow, then the other sheets from the accounts, and last the tax treatment of recorded items.
