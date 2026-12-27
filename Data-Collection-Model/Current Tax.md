# Current Tax

The data that subsidiaries report about current taxes, as part of the [Subsidiary Data Collection Model](Model.md). Deferred tax is in [Deferred Tax](<Deferred Tax.md>).

**Starts from:** current tax expense, taxes recorded in operating expenses or equity, and the tax payable account.

# Questions

Every Entity answers all five for the Fiscal Year. An unanswered question is not a no.

1. Did you record a tax on income **outside** the income tax line: in operating expenses, equity or other comprehensive income?
2. Is any tax recorded for an **uncertain tax position**, or was one released or paid?
3. Did you record tax of an **earlier year**, or receive a refund?
4. Did you receive or use a **tax credit** or a grant given through the tax system?
5. Is any tax of this year **not expected to be paid** within three years after its end?

# Tables

```sql
CREATE TABLE current_tax_answer (
  entity          TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  elsewhere       BOOLEAN NOT NULL,
  uncertain       BOOLEAN NOT NULL,
  earlier_year    BOOLEAN NOT NULL,
  credit          BOOLEAN NOT NULL,
  late            BOOLEAN NOT NULL,
  PRIMARY KEY (entity, fiscal_year)
);

CREATE TABLE tax_charge (
  entity          TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  tax             TEXT    NOT NULL,
  jurisdiction    TEXT    NOT NULL,
  tax_year        INTEGER NOT NULL,
  charged_on      TEXT    NOT NULL CHECK (charged_on IN ('own income', 'dividend', 'deemed distribution',
                    'permanent establishment', 'controlled foreign company', 'transparent entity',
                    'sale of shares', 'other')),
  income_of       TEXT    NOT NULL,
  uncertain       BOOLEAN NOT NULL,
  late            BOOLEAN NOT NULL,
  place           TEXT    NOT NULL CHECK (place IN ('income tax', 'operating expense', 'equity')),
  account         TEXT    NOT NULL,
  amount          NUMERIC NOT NULL,
  PRIMARY KEY (entity, fiscal_year, tax, jurisdiction, tax_year, charged_on, income_of, uncertain, late, account),
  FOREIGN KEY (entity, fiscal_year) REFERENCES current_tax_answer
);

CREATE TABLE tax_payment (
  entity          TEXT    NOT NULL,
  tax             TEXT    NOT NULL,
  jurisdiction    TEXT    NOT NULL,
  tax_year        INTEGER NOT NULL,
  pay_date        DATE    NOT NULL,
  uncertain       BOOLEAN NOT NULL,
  amount          NUMERIC NOT NULL CHECK (amount <> 0),
  PRIMARY KEY (entity, tax, jurisdiction, tax_year, pay_date, uncertain)
);

CREATE TABLE tax_credit (
  entity          TEXT    NOT NULL,
  fiscal_year     INTEGER NOT NULL,
  credit          TEXT    NOT NULL,
  jurisdiction    TEXT    NOT NULL,
  law             TEXT    NOT NULL,
  cash_years      INTEGER CHECK (cash_years >= 0),
  transferable    BOOLEAN NOT NULL,
  recorded_as     TEXT    NOT NULL CHECK (recorded_as IN ('lower income tax', 'income', 'lower cost', 'not recorded')),
  granted         NUMERIC NOT NULL CHECK (granted >= 0),
  used            NUMERIC NOT NULL CHECK (used >= 0),
  PRIMARY KEY (entity, fiscal_year, credit, jurisdiction),
  FOREIGN KEY (entity, fiscal_year) REFERENCES current_tax_answer
);

CREATE TABLE tax_return (
  entity          TEXT    NOT NULL,
  tax             TEXT    NOT NULL,
  jurisdiction    TEXT    NOT NULL,
  tax_year        INTEGER NOT NULL,
  status          TEXT    NOT NULL CHECK (status IN ('estimate', 'filed', 'assessed')),
  tax_group       TEXT    NOT NULL,
  taxable_income  NUMERIC NOT NULL,
  tax_rate        NUMERIC NOT NULL CHECK (tax_rate BETWEEN 0 AND 1),
  tax_due         NUMERIC NOT NULL,
  PRIMARY KEY (entity, tax, jurisdiction, tax_year, status)
);
```

# Data Dictionary

Amounts are in the currency of the Entity's accounts. Columns not listed here are [common columns](<Model.md#common-columns>).

| Table | Column | Meaning |
| --- | --- | --- |
| All | `tax` | Name of the tax in its own law. National, state and local income taxes, withholding taxes and minimum taxes each have their own name. |
| | `jurisdiction` | Country that charges the tax |
| | `tax_year` | Year to which the tax relates, which may differ from the year in which it is recorded |
| `tax_charge` | `charged_on` | The income that was taxed |
| | `income_of` | The company that earned or distributed that income; the Entity itself for its own income |
| | `uncertain` | Recorded for a tax position that the authority may not accept |
| | `late` | Not expected to be paid within three years after the end of `fiscal_year` |
| | `amount` | Expense positive, income negative |
| `tax_payment` | `amount` | Payment positive, refund negative |
| `tax_credit` | `law` | The provision that grants the credit |
| | `cash_years` | Years after which an unused credit must be paid in cash or an equivalent; empty if it never is |
| | `transferable` | Whether the law lets the holder sell it |
| `tax_return` | `status` | One row at closing, one when filed, and one for each later assessment |
| | `tax_group` | Name of the tax consolidation group, `none` if the Entity files alone |

`cash_years` is the one column that may be empty, and an empty value means "never".

# What the Group Decides

| Data | Decision |
| --- | --- |
| `tax` | Whether it is a Covered Tax (Article 4.2). Top-up taxes are not. |
| `place` | Covered Taxes in operating expenses are added (Article 4.1.2(a)); those in equity count if the income does (Article 4.1.1(c)) |
| `uncertain`, `tax_payment` | Left out when recorded, added when paid (Articles 4.1.3(d) and 4.1.2(c)) |
| `late`, `tax_payment` | Left out if payment is not expected within three years (Article 4.1.3(e)); the earlier year is recalculated if more than EUR 1 million stays unpaid (Article 4.6.4) |
| `charged_on`, `income_of` | Tax on excluded income is removed (Article 4.1.3(a)); tax on the income of another Entity is allocated to it (Article 4.3.2) |
| `tax_year` | Whether a change in an earlier year's tax belongs to this year or leads to a recalculation (Article 4.6.1) |
| `tax_credit` | Whether the credit counts as income or lowers the tax (Articles 3.2.4 and 4.1.2(d)) |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| All five questions are answered, and each yes has a row | Ask again |
| Charges with place `income tax` add up to the current tax expense in the trial balance | Ask for the missing tax |
| The charge for the year agrees with `tax_due` of the return | Ask for the reconciliation |
| A filed or assessed return that differs from the estimate has a charge for that `tax_year` | Ask when the difference will be recorded |
| Charges on a `dividend` have a dividend from the same company | Ask for the dividend |
| Charges less payments explain the change in the tax payable | Ask for the missing payment |
