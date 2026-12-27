# Shareholdings

The holdings of group Entities in companies outside the group, as part of the [Subsidiary Data Collection Model](Model.md). They are collected apart from the yearly questions, in the [Shareholding File](<File Set.md#shareholding-file>). The group makes the 10% test from this file alone.

The owners of a group Entity are reported in the same form, in the `Owners` sheet of the [Company File](<File Set.md#company-file>), so holdings in group Entities are not asked for again here.

# Tables

| Table | One row per | Checked against |
| --- | --- | --- |
| `share_rights` | Holding, and each change of it | Share register, shareholder agreement |
| `share_movement` | Purchase or sale | Purchase or sale contract |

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

Columns not listed here are [common columns](Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `share_rights` | `from_date` | First day on which the share applies: one row for the start, and one for each later change |
| | `rights` | `all` if the holding carries the same share of profits, capital, reserves and votes, which is the usual case; otherwise one row for each |
| | `share` | Share of all such rights in the issuer, 0.25 for 25% |
| `share_movement` | `shares` | Purchase positive, sale negative |

Options and voting agreements on shares are reported too. An instrument that the accounts treat as debt is not. If an instrument has an equity and a debt part, only the equity part is reported.

`share_movement` is asked for only where the whole group holds less than 10% of the issuer. Only there does the length of the holding matter.

How the group makes the test is in the [Guide](<Dividends and Shares Guide.md#classifying-a-holding>).

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| The rights of all group Entities in an issuer add up to no more than 1 | Ask the holders |
| `share_rights` agrees with the share register | Ask for the register |
| The movements of an issuer agree with the changes in `share_rights` | Ask for the contracts |
