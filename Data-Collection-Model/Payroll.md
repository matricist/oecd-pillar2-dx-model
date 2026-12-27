# Payroll

The data that subsidiaries report about their staff: what they cost, how many they are and where they work, as part of the [Subsidiary Data Collection Model](Model.md).

**Starts from:** every account that contains staff costs: wages, bonuses, benefits, pensions, stock-based compensation, employer social security contributions and payroll taxes, whether in cost of sales, administrative expenses or research; staff costs recorded in assets; and fees of independent contractors.

Every cost belongs to one group of staff. A permanent establishment is an Entity of its own: its staff are reported there, and not by the head office.

# Questions

Every Entity answers all five for the Fiscal Year. An unanswered question is not a no.

1. Did you have **employees**, full-time or part-time?
2. Did **independent contractors** work in your ordinary operations under the direction and control of the group? Only natural persons count, including those employed by a staffing company. Employees of a company that supplies you with goods or services do not.
3. Did you record staff costs in **assets**, such as inventory, construction in progress or development costs?
4. Did you **recharge** staff costs to a group Entity, or were you charged for its staff?
5. Did people work for you for whom **nothing is recorded** in your accounts, because another company bears their cost without a charge?

# Tables

| Table | One row per | Checked against |
| --- | --- | --- |
| `staff_group` | Group of staff | Payroll records |
| `payroll_cost` | Account and group of staff | Accounts; payroll records |

```sql
CREATE TABLE staff_group (
  entity       TEXT NOT NULL,
  staff_group  TEXT NOT NULL,
  time_home    NUMERIC NOT NULL CHECK (time_home BETWEEN 0 AND 1),
  fte          NUMERIC NOT NULL CHECK (fte >= 0),
  PRIMARY KEY (entity, staff_group),
  FOREIGN KEY (entity) REFERENCES meta
);

CREATE TABLE payroll_cost (
  entity       TEXT NOT NULL,
  account      TEXT NOT NULL,
  staff_group  TEXT NOT NULL,
  amount       NUMERIC NOT NULL,
  PRIMARY KEY (entity, account, staff_group),
  FOREIGN KEY (entity, account) REFERENCES trial_balance,
  FOREIGN KEY (entity, staff_group) REFERENCES staff_group
);
```

# Data Dictionary

Columns not listed here are [common columns](Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `staff_group` | `staff_group` | Staff with the same `time_home`, employees and independent contractors alike. Everyone who works in the Entity's jurisdiction for more than half of the time can be in one group. No names are reported. |
| | `time_home` | Part of their working time for the group spent in the Entity's jurisdiction; for the group above half, the average |
| | `fte` | Number in full-time equivalents, on the basis that the group sets |
| `payroll_cost` | `account` | Account in which the cost was first recorded. Its type shows whether that is an expense, inventory or another asset. |
| | `amount` | Cost accrued in the year, not the amount paid |

Staff costs charged between group Entities are reported in [Intragroup Transactions](<Intragroup Transactions.md>), with kind `staff`.

# What the Group Decides

| Data | Decision |
| --- | --- |
| `account` | Costs in Eligible Tangible Assets are left out, since those assets count themselves. Costs in inventory and other assets are kept (Commentary on Article 5.3.3, para. 35). |
| Stock-based compensation | Counted as in the accounts, whatever is elected under Article 3.2.2 (para. 34) |
| Trade of kind `staff` | Which Entity's cost counts, so that the same staff are not counted twice |
| Basis of `fte` | Year-end or average, the same for all Entities and every year (Commentary on Article 10.1, para. 78) |
| `fte` for the UTPR | Counted where the Entity that employs the staff is located, wherever they work (Commentary on Article 10.1, para. 80) |
| `time_home` | Full cost for staff who work in the Entity's jurisdiction for more than half of the time, otherwise the part of the time spent there (Commentary on Article 5.3.3, para. 33.1) |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| All five questions are answered; each yes has a row, or a note where nothing is recorded | Ask again |
| `payroll_cost` adds up to the staff cost accounts of the trial balance | Ask for the missing account |
| `payroll_cost` agrees with the payroll records of the year | Ask for the reconciliation, such as bonuses accrued but not paid |
| Employees have a cost for wages and for social security contributions or payroll taxes | Ask whether the country has none, or in which account they are |
| Every group of staff has a cost in `payroll_cost`, unless nothing is recorded for it | Ask who bears the cost |
| Cost for each `fte` is in line with last year and with Entities in the same country | Ask for the reason |
| `fte` agrees with the payroll records | Ask for the list by month |
