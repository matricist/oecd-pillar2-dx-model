# Gains and Losses on Shares

The data that subsidiaries report about gains and losses on shares and other equity interests, as part of the [Subsidiary Data Collection Model](../Model.md). What to report in which case is in the [Guide](<../Dividends and Shares Guide.md>).

**Starts from:** the accounts for changes in fair value, share of profit under the equity method, impairment, and gains and losses on sale, in profit or loss and in other comprehensive income.

**Facts outside the accounts:** the holding, in [Shareholdings](<../Outside Financial Statements/Shareholdings.md>).

# Questions

Every Entity answers all four for the Fiscal Year. An unanswered question is not a no.

1. Did you record a change in **fair value** on shares, in profit or loss or in other comprehensive income?
2. Did you record a share of profit or loss under the **equity method**?
3. Did you record an **impairment** of shares, or reverse one?
4. Did you **sell** or otherwise give up shares?

# Tables

```sql
CREATE TABLE share_result (
  entity       TEXT NOT NULL,
  fiscal_year  INTEGER NOT NULL,
  account      TEXT NOT NULL,
  issuer       TEXT NOT NULL,
  kind         TEXT NOT NULL CHECK (kind IN ('equity method', 'fair value', 'impairment', 'disposal')),
  result_date  DATE NOT NULL,
  amount       NUMERIC NOT NULL,
  PRIMARY KEY (entity, fiscal_year, account, issuer, kind, result_date),
  FOREIGN KEY (entity, fiscal_year, account) REFERENCES trial_balance
);
```

# Data Dictionary

Columns not listed here are [common columns](../Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `share_result` | `kind` | Share of profit under the equity method, change in fair value, impairment or its reversal, or gain or loss on a sale |
| | `result_date` | Day of the sale; otherwise the last day of the year |
| | `amount` | Gain positive, loss negative |

Whether an amount is in profit or loss or in other comprehensive income follows from its account.

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| All four questions are answered, and each yes has a row | Ask again |
| The rows add up to the accounts they start from | Ask for the missing company |
| Every issuer is in [Shareholdings](<../Outside Financial Statements/Shareholdings.md>) for the `result_date` | Ask for the holding |
