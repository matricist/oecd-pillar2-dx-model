# Current Tax

The data that subsidiaries report about current taxes: what was recorded, and what was declared to and granted by tax authorities, as part of the [Subsidiary Data Collection Model](Model.md). The two may differ, and the return shows why. Deferred tax is in [Deferred Tax](<Deferred Tax.md>).

**Starts from:** current tax expense, taxes recorded in operating expenses or equity, and the tax payable account.

# Questions

Every Entity answers all six for the Fiscal Year. An unanswered question is not a no.

1. Did you record a tax on income **outside** the income tax line: in operating expenses, equity or other comprehensive income?
2. Is any tax recorded for an **uncertain tax position**, or was one released or paid?
3. Did you record tax of an **earlier year**, or receive a refund?
4. Did you record a **tax credit** or a grant given through the tax system?
5. Is any tax of this year **not expected to be paid** within three years after its end?
6. Is there an assessment, an open audit or a tax credit for which **nothing is recorded** in your accounts?

# Tables

| Table | One row per | Checked against |
| --- | --- | --- |
| `tax_charge` | Account, tax, country, year and income taxed | Accounts |
| `tax_payment` | Account, tax, country and year | Accounts |
| `credit_terms` | Credit | Evidence: law |
| `tax_credit` | Account and credit | Accounts |
| `tax_return` | Tax, country, year and status | Evidence: return, assessment |

```sql
CREATE TABLE tax_charge (
  entity        TEXT NOT NULL,
  account       TEXT NOT NULL,
  tax           TEXT NOT NULL,
  jurisdiction  TEXT NOT NULL,
  tax_year      INTEGER NOT NULL,
  charged_on    TEXT NOT NULL CHECK (charged_on IN ('own income', 'dividend', 'deemed distribution', 'permanent establishment',
                     'controlled foreign company', 'transparent entity', 'sale of shares', 'other')),
  income_of     TEXT NOT NULL,
  status        TEXT NOT NULL CHECK (status IN ('normal', 'uncertain', 'late')),
  amount        NUMERIC NOT NULL,
  PRIMARY KEY (entity, account, tax, jurisdiction, tax_year, charged_on, income_of, status),
  FOREIGN KEY (entity, account) REFERENCES trial_balance
);

CREATE TABLE tax_payment (
  entity        TEXT NOT NULL,
  account       TEXT NOT NULL,
  tax           TEXT NOT NULL,
  jurisdiction  TEXT NOT NULL,
  tax_year      INTEGER NOT NULL,
  status        TEXT NOT NULL CHECK (status IN ('normal', 'uncertain', 'late')),
  amount        NUMERIC NOT NULL,
  PRIMARY KEY (entity, account, tax, jurisdiction, tax_year, status),
  FOREIGN KEY (entity, account) REFERENCES trial_balance
);

CREATE TABLE credit_terms (
  jurisdiction  TEXT NOT NULL,
  credit        TEXT NOT NULL,
  cash_years    INTEGER CHECK (cash_years >= 0),
  transferable  BOOLEAN NOT NULL,
  PRIMARY KEY (jurisdiction, credit)
);

CREATE TABLE tax_credit (
  entity        TEXT NOT NULL,
  account       TEXT NOT NULL,
  jurisdiction  TEXT NOT NULL,
  credit        TEXT NOT NULL,
  amount        NUMERIC NOT NULL,
  PRIMARY KEY (entity, account, jurisdiction, credit),
  FOREIGN KEY (entity, account) REFERENCES trial_balance,
  FOREIGN KEY (jurisdiction, credit) REFERENCES credit_terms
);

CREATE TABLE tax_return (
  entity          TEXT NOT NULL,
  tax             TEXT NOT NULL,
  jurisdiction    TEXT NOT NULL,
  tax_year        INTEGER NOT NULL,
  status          TEXT NOT NULL CHECK (status IN ('estimate', 'filed', 'assessed')),
  tax_group       TEXT NOT NULL,
  taxable_income  NUMERIC NOT NULL,
  tax_rate        NUMERIC NOT NULL CHECK (tax_rate BETWEEN 0 AND 1),
  tax_due         NUMERIC NOT NULL,
  PRIMARY KEY (entity, tax, jurisdiction, tax_year, status),
  FOREIGN KEY (entity) REFERENCES entity
);
```

# Data Dictionary

Columns not listed here are [common columns](Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `tax_charge`, `tax_payment`, `tax_credit` | `tax` | Name of the tax in its own law. National, state and local income taxes, withholding taxes and minimum taxes each have their own name. |
| | `jurisdiction` | Country that charges the tax or grants the credit |
| | `tax_year` | Year to which the tax relates, which may differ from the year in which it is recorded |
| | `status` | `uncertain` for a tax position that the authority may not accept; `late` for tax not expected to be paid within three years after the end of the year; otherwise `normal` |
| `tax_charge` | `charged_on`, `income_of` | The income that was taxed, and the company that earned or distributed it |
| | `amount` | Expense positive, income negative |
| `tax_payment` | `amount` | Payment positive, refund negative |
| `credit_terms` | `cash_years` | Years after which an unused credit must be paid in cash or an equivalent; empty if it never is |
| | `transferable` | Whether the law lets the holder sell it |
| `tax_credit` | `amount` | Benefit recorded in the year, positive |
| `tax_return` | `tax`, `jurisdiction`, `tax_year` | As in `tax_charge`, so that charge and return meet |
| | `status` | One row at closing, one when filed, and one for each later assessment |
| | `tax_group` | Name of the tax consolidation group, `none` if the Entity files alone |

Whether a tax is recorded as income tax, as an operating expense or in equity follows from its account.

How the return treats single items is reported with them: in [Dividends and Shares](<Dividends and Shares.md>), [Intragroup Transactions](<Intragroup Transactions.md>) and [Deferred Tax](<Deferred Tax.md>).

# What the Group Decides

| Data | Decision |
| --- | --- |
| `tax` | Whether it is a Covered Tax (Article 4.2). Top-up taxes are not. |
| `account` | Covered Taxes in operating expenses are added (Article 4.1.2(a)); those in equity count if the income does (Article 4.1.1(c)) |
| `uncertain` tax, and its payment | Left out when recorded, added when paid (Articles 4.1.3(d) and 4.1.2(c)) |
| `late` tax, and its payment | Left out if payment is not expected within three years (Article 4.1.3(e)); the earlier year is recalculated if more than EUR 1 million stays unpaid (Article 4.6.4) |
| `charged_on`, `income_of` | Tax on excluded income is removed (Article 4.1.3(a)); tax on the income of another Entity is allocated to it (Article 4.3.2) |
| `tax_year` | Whether a change in an earlier year's tax belongs to this year or leads to a recalculation (Article 4.6.1) |
| `credit_terms` | Whether the credit counts as income or lowers the tax (Articles 3.2.4 and 4.1.2(d)) |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| All six questions are answered; each yes has a row, or a note where nothing is recorded | Ask again |
| Charges in the income tax accounts add up to the current tax expense in the trial balance | Ask for the missing tax |
| The charge for the year agrees with `tax_due` of the return | Ask for the reconciliation |
| A filed or assessed return that differs from the estimate has a charge for that `tax_year` | Ask when the difference will be recorded |
| Charges on a `dividend` have a dividend from the same company | Ask for the dividend |
| Charges less payments explain the change in the tax payable | Ask for the missing payment |
