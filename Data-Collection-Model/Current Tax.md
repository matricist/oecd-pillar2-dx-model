# Current Tax

The data that subsidiaries report about current taxes: what was recorded, and what was declared to and granted by tax authorities, as part of the [Subsidiary Data Collection Model](Model.md). The two may differ, and the return shows why. Deferred tax is in [Deferred Tax](<Deferred Tax.md>).

# Questions

The questions go from the general to the specific. Every Entity answers those of the first level each year, whether or not anything is recorded. A question below is asked only after a yes to the one above it.

| | Question | After a yes |
| --- | --- | --- |
| 1 | Are you subject to a **tax on income**, in your country or another? | `tax_return`, `tax_charge`, `tax_payment`, 1.1 to 1.3 |
| 1.1 | Are you taxed on the **income of another company or of a branch** before it is distributed, such as under a controlled foreign company (CFC) regime, even if credits leave no tax to pay? | `inclusion_regime`, `attributed_income`, 1.1.1 |
| 1.1.1 | Is the regime **blended**, that is, does it add up the income, losses and creditable taxes of all these companies? Each regime has an answer. | `blended` |
| 1.2 | Are you entitled to a **tax credit**, or to a grant given through the tax system? | `credit_terms`, `tax_credit` |
| 1.3 | Is any of your tax **not final**? | 1.3.1 to 1.3.3 |
| 1.3.1 | Is there an **uncertain tax position**, or was one settled? | `tax_charge` and `tax_payment` with status `uncertain` |
| 1.3.2 | Was tax of an **earlier year** assessed, corrected or refunded, or is an audit open? | `tax_return` and `tax_charge` for that `tax_year` |
| 1.3.3 | Is there tax that you do **not expect to pay** within three years after the end of the year? | `tax_charge` and `tax_payment` with status `late` |

**Accounts that test the answers:** current tax expense, taxes on income recorded in operating expenses, equity or other comprehensive income, tax payable and receivable, income from grants.

# Tables

| Table | One row per | Checked against |
| --- | --- | --- |
| `tax_return` | Tax, country, year and status | Return, assessment |
| `inclusion_regime` | Regime that taxes an owner on the income of others | Law |
| `attributed_income` | Regime, other company and basket | Return, with its schedules |
| `credit_terms` | Credit | Law |
| `tax_charge` | Account, tax, country, year and income taxed | Accounts; tax calculation, return |
| `tax_payment` | Account, tax, country and year | Accounts; proof of payment |
| `tax_credit` | Account and credit | Accounts; return, grant notice |

```sql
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

CREATE TABLE inclusion_regime (
  jurisdiction  TEXT NOT NULL,
  regime        TEXT NOT NULL,
  tax           TEXT NOT NULL,
  applies_to    TEXT NOT NULL CHECK (applies_to IN ('controlled foreign company', 'permanent establishment', 'transparent entity')),
  blended       BOOLEAN NOT NULL,
  tax_rate      NUMERIC NOT NULL CHECK (tax_rate BETWEEN 0 AND 1),
  PRIMARY KEY (jurisdiction, regime)
);

CREATE TABLE attributed_income (
  entity        TEXT NOT NULL,
  jurisdiction  TEXT NOT NULL,
  regime        TEXT NOT NULL,
  tax_year      INTEGER NOT NULL,
  income_of     TEXT NOT NULL,
  basket        TEXT NOT NULL,
  income        NUMERIC NOT NULL,
  passive       NUMERIC NOT NULL CHECK (passive >= 0),
  creditable    NUMERIC NOT NULL CHECK (creditable >= 0),
  PRIMARY KEY (entity, jurisdiction, regime, tax_year, income_of, basket),
  FOREIGN KEY (entity) REFERENCES meta,
  FOREIGN KEY (jurisdiction, regime) REFERENCES inclusion_regime,
  CHECK (entity <> income_of)
);

CREATE TABLE credit_terms (
  jurisdiction  TEXT NOT NULL,
  credit        TEXT NOT NULL,
  cash_years    INTEGER CHECK (cash_years >= 0),
  transferable  BOOLEAN NOT NULL,
  PRIMARY KEY (jurisdiction, credit)
);

CREATE TABLE tax_charge (
  entity        TEXT NOT NULL,
  account       TEXT NOT NULL,
  tax           TEXT NOT NULL,
  jurisdiction  TEXT NOT NULL,
  tax_year      INTEGER NOT NULL,
  charged_on    TEXT NOT NULL CHECK (charged_on IN ('own income', 'income of another company', 'distribution', 'gain on shares', 'other')),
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
```

# Data Dictionary

Columns not listed here are [common columns](Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `tax_return` | `tax`, `jurisdiction`, `tax_year` | As in `tax_charge`, so that charge and return meet |
| | `status` | One row at closing, one when filed, and one for each later assessment |
| | `tax_group` | Name of the tax consolidation group, `none` if the Entity files alone |
| `inclusion_regime` | `regime` | Name of the regime in its own law |
| | `tax` | The tax it is part of, as in `tax_charge` |
| | `applies_to` | Whose income the owner is taxed on |
| | `blended` | Whether it adds up the income, losses and creditable taxes of all companies under it, instead of taxing the income of each |
| | `tax_rate` | Rate that applies to this income, after any deduction given for it |
| `attributed_income` | `income_of` | The company or branch whose income is taxed in the hands of the Entity, in or outside the group. One row for each, also where the regime is blended. |
| | `basket` | Name of the category of income within which credits may be used for one another, `none` if the law does not allow that |
| | `income` | The Entity's share of that income as the return includes it, before any deduction or credit for foreign tax; a loss that the law sets off is negative |
| | `passive` | Part of it that is dividends, interest, rent, royalties, annuities, or gains on property that produces them |
| | `creditable` | Foreign tax on this income that the law allows as a credit |
| `credit_terms` | `cash_years` | Years after which an unused credit must be paid in cash or an equivalent; empty if it never is |
| | `transferable` | Whether the law lets the holder sell it |
| `tax_charge`, `tax_payment`, `tax_credit` | `tax` | Name of the tax in its own law. National, state and local income taxes, withholding taxes and minimum taxes each have their own name. |
| | `jurisdiction` | Country that charges the tax or grants the credit |
| | `tax_year` | Year to which the tax relates, which may differ from the year in which it is recorded |
| | `status` | `uncertain` for a tax position that the authority may not accept; `late` for tax not expected to be paid within three years after the end of the year; otherwise `normal` |
| `tax_charge` | `charged_on`, `income_of` | The income that was taxed, and the company that earned or distributed it. `distribution` includes deemed distributions. Tax of a blended regime, charged on one total, has `several` in `income_of`. A charge on the Entity's own income that also covers income of others stays `own income`. |
| | `amount` | Expense positive, income negative |
| `tax_payment` | `amount` | Payment positive, refund negative |
| `tax_credit` | `amount` | Benefit recorded in the year, positive |

Whether a tax is recorded as income tax, as an operating expense or in equity follows from its account.

The Entity does not work out how much tax falls on each company. The group does, from these rows and the return. Examples of regimes are in the [Guide](<Current Tax Guide.md>).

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
| `attributed_income` | How much of the tax is allocated to each company (Article 4.3.2(a), (c) and (d)). Where credits are used across companies, the four steps of the cross-crediting mechanism apply (Commentary on Article 4.3.2, paras. 52 to 53). |
| `passive` | Tax on Passive Income of a CFC or an entity looked through is allocated only up to the Top-up Tax Percentage of its jurisdiction; the rest stays with the owner (Article 4.3.3) |
| `blended` | Which method allocates the tax, and whether deferred tax counts, as in the [Guide](<Current Tax Guide.md>) |
| `credit_terms` | Whether the credit counts as income or lowers the tax (Articles 3.2.4 and 4.1.2(d)) |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Every question of the first level is answered, and every one below a yes; each yes has its rows, and a `note` where nothing is recorded in the accounts | Ask again |
| A yes that opens only further questions is followed by a yes to one of them | Ask what it refers to |
| Where the answer is no, the accounts named above have no such balance | Ask what the balance is |
| Charges in the income tax accounts add up to the current tax expense in the trial balance | Ask for the missing tax |
| The charge for the year agrees with `tax_due` of the return | Ask for the reconciliation |
| A filed or assessed return that differs from the estimate has a charge for that `tax_year` | Ask when the difference will be recorded |
| Charges on a `distribution` have a dividend from the same company, unless it was a deemed distribution | Ask for the dividend |
| Every charge on `income of another company` has rows in `attributed_income` | Ask for the schedules of the return |
| All Entities in one country describe a regime in the same way | Ask them for the law |
| `income` and `creditable` agree with the schedules of the return | Ask for the schedules |
| Every permanent establishment in [Entities](Entities.md), and every company taxed in the hands of its owners, is in `attributed_income` of its owner | Ask how the owner's country taxes it, such as by exemption |
| Charges less payments explain the change in the tax payable | Ask for the missing payment |
| `tax_payment` agrees with the proof of payment or refund | Ask for the receipt |
| `tax_credit` agrees with the return or the grant notice | Ask for the reconciliation |
