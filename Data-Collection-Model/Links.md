# Links

How the tables checked against the accounts and those checked only against evidence ([Subjects](Model.md#subjects)) meet, as part of the [Subsidiary Data Collection Model](Model.md). An amount in the accounts does not say why it is there, and a fact beyond them does not say whether it was recorded. Each side is therefore checked against the other.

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
| `tax_charge` on `income of another company` | `entity`, `tax`, `jurisdiction`, `tax_year` | `attributed_income`, through its regime | Ask for the schedules of the return |
| `deferred_tax` with cause `tax loss` | `entity` | `tax_loss` | Ask for the return |

Every table checked against the accounts refers to a line of `trial_balance` by `entity` and `account`; `deferred_tax_movement` does so through its item.

The tax treatment of a recorded item refers back to it: `dividend_taxation` to `dividend`, `loan_taxation` to `intragroup_loan`, `asset_taxation` to `asset_transfer`, and `tax_price_adjustment` to `trial_balance`.

Where the key is the same on both sides, the tables enforce the link: a row in the accounts is not accepted without its fact. Links on a date, and those to `tax_return`, `attributed_income` and `tax_loss`, are checked on receipt.

# From the Facts to the Accounts

The questions ask whether something exists, not whether it is recorded. A fact with no amount in the accounts is therefore either an error or something that the accounts cannot show, such as a service without a charge. The yes then needs a `note` in `answer`: what it is, and why nothing is recorded ([File Set](<File Set.md#meta-and-answers>)).

| Check | If it fails |
| --- | --- |
| Every fact without an amount in the accounts has a `note` with its yes | Ask whether the amount is missing or was never recorded |

# From a No to the Accounts

A no leaves no rows that could be checked, so the accounts are. The [Router](Router.md) names for each subject the accounts that test its answers.

| Check | If it fails |
| --- | --- |
| After a no, these accounts have no balance and no movement that belongs to the subject | Ask what the balance is, and correct the answer |
| A no agrees with the answers of other Entities: a dividend, loan or supply that one side reports exists for the other too | Ask both |
| A no that was a yes last year is explained | Ask what ended |

# Order

The [Company File](<File Set.md>) and the Shareholding File are loaded first, then the meta sheet and the answers of the Annual Package. The facts and the trial balance follow, then the other sheets checked against the accounts, and last the tax treatment of recorded items.
