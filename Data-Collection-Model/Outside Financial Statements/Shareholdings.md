# Shareholdings

The facts about holdings that the accounts do not show, as part of the [Subsidiary Data Collection Model](../Model.md).

**Explains:** the rows of [Dividend Income](<../Financial Statements/Dividend Income.md>) and [Gains and Losses on Shares](<../Financial Statements/Gains and Losses on Shares.md>). Holdings are reported for the companies that appear there, and by every group Entity that holds shares in such a company, since the rights of the whole group are added up. The owners of the Entity itself are reported in the same table, once with the [Company File](<../File Set.md>).

**May exist without a trace in the accounts:** a holding without income, options, or an agreement on voting rights. The Entity answers this question in [Links](../Links.md).

# Tables

```sql
CREATE TABLE share_rights (
  holder     TEXT NOT NULL,
  issuer     TEXT NOT NULL,
  from_date  DATE NOT NULL,
  rights     TEXT NOT NULL CHECK (rights IN ('all', 'profit', 'capital', 'reserves', 'voting')),
  share      NUMERIC NOT NULL CHECK (share BETWEEN 0 AND 1),
  PRIMARY KEY (holder, issuer, from_date, rights)
);

CREATE TABLE share_movement (
  holder       TEXT NOT NULL,
  issuer       TEXT NOT NULL,
  share_class  TEXT NOT NULL,
  move_date    DATE NOT NULL,
  shares       NUMERIC NOT NULL CHECK (shares <> 0),
  PRIMARY KEY (holder, issuer, share_class, move_date)
);
```

# Data Dictionary

Columns not listed here are [common columns](../Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `share_rights` | `from_date` | First day on which the share applies: one row for the start, and one for each later change |
| | `rights` | `all` if the holding carries the same share of profits, capital, reserves and votes, which is the usual case; otherwise one row for each |
| | `share` | Share of all such rights in the issuer, 0.25 for 25% |
| `share_movement` | `shares` | Purchase positive, sale negative |

`share_movement` is asked for only where the whole group holds less than 10% of the issuer. Only there does the length of the holding matter.

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| The rights of all group Entities in an issuer add up to no more than 1 | Ask the holders |
| The owners that a group Entity names agree with the holdings that they report | Ask both |
