# Acquisitions

The facts about acquisitions that no balance sheet shows, as part of the [Subsidiary Data Collection Model](../Model.md).

**Explains:** the amounts in [Push-down Accounting](<../Financial Statements/Push-down Accounting.md>).

**May exist without a trace in the accounts:** an acquisition whose fair values are held only in the group's consolidation, or not recorded at all. The Entity answers this question in [Links](../Links.md).

# Tables

```sql
CREATE TABLE acquisition (
  entity            TEXT    NOT NULL,
  acquisition       TEXT    NOT NULL,
  acquisition_date  DATE    NOT NULL,
  acquired_from     TEXT    NOT NULL,
  form              TEXT    NOT NULL CHECK (form IN ('shares', 'assets and liabilities', 'merger')),
  tax_values        TEXT    NOT NULL CHECK (tax_values IN ('kept', 'raised', 'partly raised')),
  records_kept      BOOLEAN NOT NULL,
  PRIMARY KEY (entity, acquisition)
);
```

# Data Dictionary

Columns not listed here are [common columns](../Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `acquisition` | `entity` | The acquired company, or the one that now holds the acquired business |
| | `acquisition` | Name of the acquired company or business |
| | `acquisition_date` | Day on which control passed |
| | `acquired_from` | Seller |
| | `tax_values` | Whether the values for local income tax stayed as they were or were raised to the purchase price |
| | `records_kept` | Whether the values without purchase accounting are known from records |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Every acquisition named in `push_down` has a row | Ask for the purchase contract |
| An acquisition without a row in `push_down` | Confirm with the group's accounting team where its fair values are held |
| Date and seller agree with the group's list of acquisitions | Ask both |
