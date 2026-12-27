# Links

How the tables checked against the accounts and those checked against evidence ([Subjects](Model.md#subjects)) meet, as part of the [Subsidiary Data Collection Model](Model.md). An amount in the accounts does not say why it is there, and a fact beyond them does not say whether it was recorded. Each side is therefore checked against the other.

# From the Accounts to the Facts

| In the accounts | Shared key | Beyond the accounts | An amount without a fact |
| --- | --- | --- | --- |
| `trial_balance` | `entity`, through `meta` | `entity` | Ask who the company is |
| `push_down` | `entity`, `acquisition` | `acquisition` | Ask for the purchase contract |
| `dividend` | `payer`, `receiver`, on `dist_date` | `share_rights` | Ask for the holding |
| `share_result` | `entity` as holder, `issuer`, on `result_date` | `share_rights` | Ask for the holding or the sale |
| `tangible_asset` | `entity`, `asset_group` | `asset_use` | Ask what the assets are used for |
| `payroll_cost` | `entity`, `staff_group` | `staff_group` | Ask who the staff are |
| `intragroup_trade` | `supplier`, `customer`, `kind` | `trade_terms` | Ask for the contract |
| `asset_transfer` | `seller`, `buyer`, `asset`, `transfer_date` | `transfer_contract` | Ask for the contract |
| `intragroup_loan` | `lender`, `borrower`, `loan` | `loan_contract` | Ask for the contract |
| `tax_credit` | `jurisdiction`, `credit` | `credit_terms` | Ask for the law |
| `tax_charge` | `entity`, `tax`, `jurisdiction`, `tax_year` | `tax_return` | Ask for the return, unless the tax has none, such as tax withheld |
| `tax_charge` on the income of a CFC, permanent establishment or transparent entity | `entity`, `tax`, `jurisdiction`, `tax_year`, `charged_on` | `attributed_income` | Ask for the schedules of the return |
| `deferred_tax` with cause `tax loss` | `entity` | `tax_loss` | Ask for the return |

Every table checked against the accounts refers to a line of `trial_balance` by `entity` and `account`; `deferred_tax_movement` does so through its item.

The tax treatment of a recorded item refers back to it: `dividend_taxation` to `dividend`, `loan_taxation` to `intragroup_loan`, `asset_taxation` to `asset_transfer`, and `tax_price_adjustment` to `trial_balance`.

Where the key is the same on both sides, the tables enforce the link: a row in the accounts is not accepted without its fact. Links on a date, and those to `tax_return`, `attributed_income` and `tax_loss`, are checked on receipt.

# From the Facts to the Accounts

A fact with no amount in the accounts is either an error or something that the accounts cannot show. Each subject with facts beyond the accounts therefore asks whether there is anything for which **nothing is recorded**; in [Deferred Tax](<Deferred Tax.md>) the first two questions do so.

The answer is a row of `answer`, like every other ([File Set](<File Set.md#meta-and-answers>)). A yes needs a `note`: what it is, and why nothing is recorded.

| Check | If it fails |
| --- | --- |
| Every fact without an amount in the accounts is covered by a yes | Ask whether the amount is missing or was never recorded |

# Order

The [Company File](<File Set.md>) is loaded first, then the meta sheet of the Annual Package. The facts and the trial balance follow, then the other sheets checked against the accounts, and last the tax treatment of recorded items.
