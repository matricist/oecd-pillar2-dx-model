# Shareholdings

The facts about holdings that the accounts do not show, as part of the [Subsidiary Data Collection Model](../Model.md).

**Explains:** the rows of [Dividend Income](<../Financial Statements/Dividend Income.md>) and [Gains and Losses on Shares](<../Financial Statements/Gains and Losses on Shares.md>). Holdings are reported for the companies that appear there, and by every group Entity that holds shares in such a company, since the rights of the whole group are added up.

**May exist without a trace in the accounts:** a holding without income, options, or an agreement on voting rights. The Entity answers this question in [Links](../Links.md).

# Tables

```sql
CREATE TABLE share_rights (
  holder          TEXT    NOT NULL,
  issuer          TEXT    NOT NULL,
  share_class     TEXT    NOT NULL,
  from_date       DATE    NOT NULL,
  profit          NUMERIC NOT NULL CHECK (profit   BETWEEN 0 AND 1),
  capital         NUMERIC NOT NULL CHECK (capital  BETWEEN 0 AND 1),
  reserves        NUMERIC NOT NULL CHECK (reserves BETWEEN 0 AND 1),
  voting          NUMERIC NOT NULL CHECK (voting   BETWEEN 0 AND 1),
  PRIMARY KEY (holder, issuer, share_class, from_date)
);

CREATE TABLE share_movement (
  holder          TEXT    NOT NULL,
  issuer          TEXT    NOT NULL,
  share_class     TEXT    NOT NULL,
  move_date       DATE    NOT NULL,
  shares          NUMERIC NOT NULL CHECK (shares <> 0),
  counterparty    TEXT    NOT NULL,
  PRIMARY KEY (holder, issuer, share_class, move_date, counterparty)
);
```

# Data Dictionary

Columns not listed here are [common columns](../Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `share_rights` | `from_date` | First day on which the percentages apply: one row for the start of the year, and one for each later change |
| | `profit`, `capital`, `reserves`, `voting` | Share of all such rights in the issuer that this holding carries, 0.25 for 25% |
| `share_movement` | `move_date` | Day on which the economic ownership passed |
| | `shares` | Purchase positive, sale negative |
| | `counterparty` | Seller or buyer |

`share_movement` holds the purchases and sales of the Fiscal Year. Earlier ones are asked for only where the whole group holds less than 10% of the issuer.

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| The rights of all group Entities in an issuer add up to no more than 1 | Ask the holders |
| Every movement of the year has a row in `share_rights` from that day | Ask for the new percentages |
| The owners that a group Entity names agree with the holdings that they report | Ask both |
