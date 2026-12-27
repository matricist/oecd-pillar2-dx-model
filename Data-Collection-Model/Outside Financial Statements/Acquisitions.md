# Acquisitions

The facts about acquisitions that no balance sheet shows, as part of the [Subsidiary Data Collection Model](../Model.md).

**Explains:** the amounts in [Push-down Accounting](<../Financial Statements/Push-down Accounting.md>).

**May exist without a trace in the accounts:** an acquisition whose fair values are held only in the group's consolidation, or not recorded at all. The Entity answers this question in [Links](../Links.md).

# Tables

```sql
CREATE TABLE acquisition (
  entity            TEXT NOT NULL,
  acquisition       TEXT NOT NULL,
  acquisition_date  DATE NOT NULL,
  records_kept      BOOLEAN NOT NULL,
  PRIMARY KEY (entity, acquisition),
  FOREIGN KEY (entity) REFERENCES entity
);
```

# Data Dictionary

Columns not listed here are [common columns](../Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `acquisition` | `entity` | The acquired company, or the one that now holds the acquired business |
| | `acquisition_date` | Day on which control passed |
| | `records_kept` | Whether the values without purchase accounting are known from records |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Every acquisition named in `push_down` has a row | Ask for the purchase contract |
| An acquisition without a row in `push_down` | Confirm with the group's accounting team where its fair values are held |
| The date agrees with the group's list of acquisitions | Ask both |
