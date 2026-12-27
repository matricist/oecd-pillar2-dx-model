# Links

How the data [from the financial statements](Model.md#subjects) and the facts outside them meet, as part of the [Subsidiary Data Collection Model](Model.md). An amount in the accounts does not say why it is there, and a fact outside them does not say whether it was recorded. Each side is therefore checked against the other.

# From the Accounts to the Facts

| In the accounts | Shared key | Outside the accounts | An amount without a fact |
| --- | --- | --- | --- |
| `trial_balance` | `entity`, through `annual_cover` | `entity` | Ask who the company is |
| `push_down` | `entity`, `acquisition` | `acquisition` | Ask for the purchase contract |
| `dividend_received` | `payer`, `share_class`, `receiver`, on `dist_date` | `share_rights` | Ask for the holding |
| `share_result` | `holder`, `issuer`, `share_class`, on `result_date` | `share_rights`; `share_movement` for a sale | Ask for the holding or the sale |
| `tangible_asset` | `entity`, `fiscal_year`, `asset_group` | `asset_use` | Ask what the assets are used for |
| `payroll_cost` | `entity`, `fiscal_year`, `staff_group` | `staff_group` | Ask who the staff are |
| `intragroup_trade` | `supplier`, `customer`, `kind`, `fiscal_year` | `trade_terms` | Ask for the contract |
| `asset_sold`, `asset_bought` | `seller`, `buyer`, `asset`, `transfer_date` | `transfer_contract` | Ask for the contract |
| `intragroup_loan` | `lender`, `borrower`, `loan` | `loan_contract` | Ask for the contract |
| `tax_credit` | `entity`, `fiscal_year`, `credit`, `jurisdiction` | `credit_terms` | Ask for the law |
| `tax_charge` | `entity`, `tax`, `jurisdiction`, `tax_year` | `tax_return` | Ask for the return, unless the tax has none, such as tax withheld |
| `deferred_tax` with cause `tax loss` | `entity`, `fiscal_year`, `jurisdiction` | `tax_loss` | Ask for the return |

Inside the accounts, `balance_account` and `profit_account` refer to a line of `trial_balance`. The accounts named in all other files are checked against it on receipt.

The tax treatment of a recorded item refers back to it: `dividend_taxation` to `dividend_received`, `loan_taxation` to `intragroup_loan`, `asset_taxation` to `asset_bought`, and `tax_price_adjustment` to `profit_account`.

Where the key is the same on both sides, the tables enforce the link: a row in the accounts is not accepted without its fact. Links on a date, and those to `tax_return` and `tax_loss`, are checked on receipt.

# From the Facts to the Accounts

A fact with no amount in the accounts is either an error or something that the accounts cannot show. Every Entity therefore answers, for each file outside the accounts:

Is there anything in this subject for which **nothing is recorded** in your accounts?

```sql
CREATE TABLE unrecorded_answer (
  entity          TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  subject         TEXT    NOT NULL CHECK (subject IN ('shareholdings', 'acquisitions', 'asset use', 'staff',
                    'intragroup contracts', 'tax returns')),
  unrecorded      BOOLEAN NOT NULL,
  explanation     TEXT    NOT NULL,
  PRIMARY KEY (entity, fiscal_year, subject),
  CHECK (NOT unrecorded OR explanation <> 'none')
);
```

| Column | Meaning |
| --- | --- |
| `subject` | The file; each Entity has one row for every one of the six |
| `explanation` | What it is and why nothing is recorded, `none` if there is nothing |

| Check | If it fails |
| --- | --- |
| All six subjects are answered | Ask again |
| Every fact without an amount in the accounts is covered by a yes | Ask whether the amount is missing or was never recorded |

# Order

The [Company File](<File Set.md>) is loaded first, then the cover of the Annual Package. Facts follow: shareholdings, asset use, staff, contracts and credit terms. Then come the trial balance, the other sheets from the accounts, and last the tax treatment of recorded items.
