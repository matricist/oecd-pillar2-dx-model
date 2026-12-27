# Staff

The facts about staff that the accounts do not show, as part of the [Subsidiary Data Collection Model](../Model.md).

**Explains:** the costs in [Payroll](<../Financial Statements/Payroll.md>). Every cost belongs to one group of staff.

**May exist without a trace in the accounts:** people who work for the Entity but whose cost is borne by another company, without a charge. The Entity answers this question in [Links](../Links.md).

# Tables

```sql
CREATE TABLE staff_group (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  staff_group       TEXT    NOT NULL,
  status            TEXT    NOT NULL CHECK (status IN ('employee', 'independent contractor')),
  time_home         NUMERIC NOT NULL CHECK (time_home BETWEEN 0 AND 1),
  other_place       TEXT    NOT NULL,
  shipping          BOOLEAN NOT NULL,
  fte               NUMERIC NOT NULL CHECK (fte >= 0),
  PRIMARY KEY (entity, fiscal_year, staff_group)
);
```

# Data Dictionary

Columns not listed here are [common columns](../Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `staff_group` | `staff_group` | Group of staff with the same status, `time_home`, `other_place` and `shipping`. Everyone who works in the Entity's jurisdiction for more than half of the time can be in one group. No names are reported. |
| | `time_home` | Part of their working time for the group spent in the Entity's jurisdiction; for the group above half, the average |
| | `other_place` | Jurisdiction where they work for the rest of the time, `none` if there is none, `various` if there are several |
| | `shipping` | Whether they work for international shipping |
| | `fte` | Number in full-time equivalents, on the basis that the group sets |

# What the Group Decides

| Data | Decision |
| --- | --- |
| Basis of `fte` | Year-end or average, the same for all Entities and every year (Commentary on Article 10.1, para. 78) |
| `fte` for the UTPR | Counted where the Entity that employs the staff is located, wherever they work (Commentary on Article 10.1, para. 80) |
| `time_home` | Full cost for staff who work in the Entity's jurisdiction for more than half of the time, otherwise the part of the time spent there (Commentary on Article 5.3.3, para. 33.1) |
| `shipping` | Costs that belong to excluded shipping income are left out (Commentary on Article 5.3.3, para. 36) |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Every group of staff has a cost in `payroll_cost`, and every cost a group | Ask who bears the cost |
| Cost for each `fte` is in line with last year and with Entities in the same country | Ask for the reason |
| `fte` agrees with the payroll records | Ask for the list by month |
