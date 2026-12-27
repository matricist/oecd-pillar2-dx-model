# Entities

Who each company is, as part of the [Subsidiary Data Collection Model](Model.md). Every other document identifies a company by the name given here.

This is reported **once**, in the [Company File](<File Set.md>), before anything else. Afterwards only changes are reported, when the yearly question on changes is answered with yes.

# Questions

The questions go from the general to the specific. Every Entity answers those of the first level, whether or not anything is recorded. A question below is asked only after a yes to the one above it.

| | Question | After a yes |
| --- | --- | --- |
| 1 | Is any of your income **taxed elsewhere**, or in someone else's hands? | 1.1, 1.2 |
| 1.1 | Are you taxed on business carried on in **another country**, or do you have a branch there, with or without accounts of its own? | A row in `entity` for each branch |
| 1.2 | Is any of your income taxed in the hands of your **owners** instead of yours? | Which owners, in a `note` |
| 2 | Is your activity one that has **rules of its own**? | 2.1, 2.2 |
| 2.1 | Do you operate ships in **international traffic**, or lease them out for it? | The shipping schedule in the [Model](Model.md#schedules) |
| 2.2 | Do you hold investments for **insurance policyholders**, or assets for **investors outside the group**? | `activity`, and for whom in a `note` |

# Tables

All three are checked against evidence: the company register, certificates of residence, tax registrations.

```sql
CREATE TABLE entity (
  entity             TEXT NOT NULL,
  legal_name         TEXT NOT NULL,
  form               TEXT NOT NULL CHECK (form IN ('company', 'partnership', 'trust', 'permanent establishment', 'other')),
  main_entity        TEXT NOT NULL,
  created_in         TEXT NOT NULL,
  activity           TEXT NOT NULL CHECK (activity IN ('business', 'holding', 'insurance', 'investment fund', 'real estate fund',
                     'pension fund', 'government', 'international organisation', 'non-profit')),
  accounts_currency  TEXT NOT NULL,
  tax_currency       TEXT NOT NULL,
  consolidated       TEXT NOT NULL,
  PRIMARY KEY (entity),
  CHECK ((form = 'permanent establishment') = (main_entity <> 'none'))
);

CREATE TABLE entity_residence (
  entity        TEXT NOT NULL,
  jurisdiction  TEXT NOT NULL,
  from_date     DATE NOT NULL,
  basis         TEXT NOT NULL CHECK (basis IN ('resident', 'treaty establishment', 'local establishment', 'not taxed')),
  tax_number    TEXT NOT NULL,
  PRIMARY KEY (entity, jurisdiction, from_date, tax_number),
  FOREIGN KEY (entity) REFERENCES entity
);

CREATE TABLE entity_change (
  entity       TEXT NOT NULL,
  change_date  DATE NOT NULL,
  changed      TEXT NOT NULL,
  before       TEXT NOT NULL,
  after        TEXT NOT NULL,
  PRIMARY KEY (entity, change_date, changed),
  FOREIGN KEY (entity) REFERENCES entity
);
```

# Data Dictionary

Columns not listed here are [common columns](Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `entity` | `entity` | Identifier given by the group. It never changes and is never used again for another company. |
| | `main_entity` | For a permanent establishment, the company it belongs to; otherwise `none` |
| | `created_in` | Country under whose law the Entity was founded |
| | `accounts_currency`, `tax_currency` | Functional currency of the accounts, and currency in which taxable income is computed |
| | `consolidated` | `line by line`, `equity method`, or the reason why the Entity is left out of the Consolidated Financial Statements |
| `entity_residence` | `basis` | `resident` if the country taxes the Entity as its resident; an establishment is recognised under a tax treaty or under local law only. An Entity that is resident nowhere has one row for `created_in` with `not taxed`. |
| | `tax_number` | Tax identification number, `none` if there is none |
| `entity_change` | `changed` | The column that changed, or `group` when the Entity joins or leaves the group |
| | `before`, `after` | Old and new value |

The owners of an Entity are in `share_rights` of [Dividends and Shares](<Dividends and Shares.md>), as the holders of its shares.

# What the Group Decides

| Data | Decision |
| --- | --- |
| `entity_residence`, `created_in` | Location of the Entity, also where it has two residences or none (Article 10.3) |
| `consolidated` | Whether it is a Constituent Entity. One left out only for its size, for materiality or because it is held for sale still belongs to the group (Article 1.2.2). |
| `activity`, question 2.2 | Whether it is an Excluded Entity (Article 1.5) or an Investment Entity |
| Owners | Which Parent Entity is taxed for it, and whether it is a Joint Venture or a Minority-Owned Constituent Entity |
| Question 1.2, `main_entity` | How income and tax are divided between the Entity, its owners and its permanent establishments |
| `accounts_currency`, `tax_currency` | If they differ, exchange gains and losses are adjusted (Article 3.2.1(f)) |
| `entity_change` | Income and tax of the year in which an Entity joins or leaves (Article 6.2). An Entity that moves stays for that year where it was at its start (Article 10.3). |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Every company in the consolidation, and every group company in any other file, has a row in `entity` | Ask for the company |
| Both questions of the first level are answered, and every one below a yes | Ask again |
| On every day, the rights of all owners add up to 1 | Ask for the missing owner |
| A yes to question 1.1 has a permanent establishment with that `main_entity` | Ask for the facts |
| A yes to the yearly question on changes has a row in `entity_change` | Ask what changed and when |
| The accounts of the year agree with the Company File, such as the owners and the currency | Ask whether a change was not reported |
