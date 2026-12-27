# Payroll

The data that subsidiaries report about the cost of their staff, as part of the [Subsidiary Data Collection Model](../Model.md).

**Starts from:** every account that contains staff costs: wages, bonuses, benefits, pensions, stock-based compensation, employer social security contributions and payroll taxes, whether in cost of sales, administrative expenses or research; staff costs recorded in assets; and fees of independent contractors.

**Facts outside the accounts:** how many people are behind the cost and where they work, in [Staff](<../Outside Financial Statements/Staff.md>).

# Questions

Every Entity answers all four for the Fiscal Year. An unanswered question is not a no.

1. Did you have **employees**, full-time or part-time?
2. Did **independent contractors** work in your ordinary operations under the direction and control of the group? Only natural persons count, including those employed by a staffing company. Employees of a company that supplies you with goods or services do not.
3. Did you record staff costs in **assets**, such as inventory, construction in progress or development costs?
4. Did you **recharge** staff costs to a group Entity, or were you charged for its staff?

# Tables

```sql
CREATE TABLE payroll_cost (
  entity       TEXT NOT NULL,
  fiscal_year  INTEGER NOT NULL,
  account      TEXT NOT NULL,
  staff_group  TEXT NOT NULL,
  amount       NUMERIC NOT NULL,
  PRIMARY KEY (entity, fiscal_year, account, staff_group),
  FOREIGN KEY (entity, fiscal_year, account) REFERENCES trial_balance,
  FOREIGN KEY (entity, fiscal_year, staff_group) REFERENCES staff_group
);
```

# Data Dictionary

Columns not listed here are [common columns](../Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `payroll_cost` | `account` | Account in which the cost was first recorded. Its type shows whether that is an expense, inventory or another asset. |
| | `amount` | Cost accrued in the year, not the amount paid |

Staff costs charged between group Entities are reported in [Intragroup Transactions](<Intragroup Transactions.md>), with kind `staff`.

A permanent establishment is an Entity of its own: its staff are reported there, and not by the head office.

# What the Group Decides

| Data | Decision |
| --- | --- |
| `account` | Costs in Eligible Tangible Assets are left out, since those assets count themselves. Costs in inventory and other assets are kept (Commentary on Article 5.3.3, para. 35). |
| Stock-based compensation | Counted as in the accounts, whatever is elected under Article 3.2.2 (para. 34) |
| Trade of kind `staff` | Which Entity's cost counts, so that the same staff are not counted twice |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| All four questions are answered, and each yes has a row | Ask again |
| `payroll_cost` adds up to the staff cost accounts of the trial balance | Ask for the missing account |
| Employees have a cost for wages and for social security contributions or payroll taxes | Ask whether the country has none, or in which account they are |
