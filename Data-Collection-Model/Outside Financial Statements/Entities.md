# Entities

Who each company is, as part of the [Subsidiary Data Collection Model](../Model.md). Every other file identifies a company by the name given here.

**Explains:** the owner of every [Trial Balance](<../Financial Statements/Trial Balance.md>).

**May exist without a trace in the accounts:** a branch or other taxable presence in another country without accounts of its own, or a company left out of the Consolidated Financial Statements. The Entity answers this question in [Links](../Links.md).

# Questions

Every Entity answers all seven for the Fiscal Year. Each yes leads to further questions; without one, nothing more on the subject is asked.

1. Are you taxed on business carried on in **another country**, or do you have a branch there?
2. Is any of your income taxed in the hands of your **owners** instead of yours?
3. Do you operate ships in **international traffic**, or lease them out for it?
4. Are you an **insurance** company, or do you hold investments for policyholders?
5. Was a **debt** of yours released or forgiven?
6. Are you a fund, or do you hold or invest assets for **investors outside the group**?
7. Did your **owners, legal form or country of residence** change during the year?

# Tables

```sql
CREATE TABLE entity (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  legal_name        TEXT    NOT NULL,
  form              TEXT    NOT NULL CHECK (form IN ('company', 'partnership', 'trust', 'permanent establishment', 'other')),
  main_entity       TEXT    NOT NULL,
  created_in        TEXT    NOT NULL,
  activity          TEXT    NOT NULL CHECK (activity IN ('business', 'holding', 'insurance', 'investment fund',
                      'real estate fund', 'pension fund', 'government', 'international organisation', 'non-profit')),
  year_start        DATE    NOT NULL,
  year_end          DATE    NOT NULL,
  standard          TEXT    NOT NULL,
  accounts_currency TEXT    NOT NULL,
  tax_currency      TEXT    NOT NULL,
  consolidated      TEXT    NOT NULL CHECK (consolidated IN ('line by line', 'equity method', 'no: size or materiality',
                      'no: held for sale', 'no: other')),
  PRIMARY KEY (entity, fiscal_year),
  CHECK (year_end > year_start),
  CHECK ((form = 'permanent establishment') = (main_entity <> 'none'))
);

CREATE TABLE entity_answer (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  taxed_abroad      BOOLEAN NOT NULL,
  owners_taxed      BOOLEAN NOT NULL,
  shipping          BOOLEAN NOT NULL,
  insurance         BOOLEAN NOT NULL,
  debt_released     BOOLEAN NOT NULL,
  fund              BOOLEAN NOT NULL,
  changed           BOOLEAN NOT NULL,
  PRIMARY KEY (entity, fiscal_year),
  FOREIGN KEY (entity, fiscal_year) REFERENCES entity
);

CREATE TABLE entity_residence (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  jurisdiction      TEXT    NOT NULL,
  basis             TEXT    NOT NULL CHECK (basis IN ('resident', 'permanent establishment under a treaty',
                      'permanent establishment under local law', 'not taxed there')),
  tax_number        TEXT    NOT NULL,
  PRIMARY KEY (entity, fiscal_year, jurisdiction, tax_number),
  FOREIGN KEY (entity, fiscal_year) REFERENCES entity
);

CREATE TABLE entity_owner (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  owner             TEXT    NOT NULL,
  share_class       TEXT    NOT NULL,
  from_date         DATE    NOT NULL,
  in_group          BOOLEAN NOT NULL,
  profit            NUMERIC NOT NULL CHECK (profit   BETWEEN 0 AND 1),
  capital           NUMERIC NOT NULL CHECK (capital  BETWEEN 0 AND 1),
  reserves          NUMERIC NOT NULL CHECK (reserves BETWEEN 0 AND 1),
  voting            NUMERIC NOT NULL CHECK (voting   BETWEEN 0 AND 1),
  PRIMARY KEY (entity, fiscal_year, owner, share_class, from_date),
  FOREIGN KEY (entity, fiscal_year) REFERENCES entity
);

CREATE TABLE entity_change (
  entity            TEXT    NOT NULL,
  fiscal_year       INTEGER NOT NULL,
  change_date       DATE    NOT NULL,
  kind              TEXT    NOT NULL CHECK (kind IN ('founded', 'joined the group', 'left the group', 'owners', 'legal form',
                      'residence', 'merger or division', 'liquidated')),
  before            TEXT    NOT NULL,
  after             TEXT    NOT NULL,
  PRIMARY KEY (entity, fiscal_year, change_date, kind),
  FOREIGN KEY (entity, fiscal_year) REFERENCES entity
);
```

# Data Dictionary

Columns not listed here are [common columns](../Model.md#common-columns).

| Table | Column | Meaning |
| --- | --- | --- |
| `entity` | `entity` | Identifier given by the group. It never changes and is never used again for another company. |
| | `main_entity` | For a permanent establishment, the company it belongs to; otherwise `none` |
| | `created_in` | Country under whose law the Entity was founded |
| | `activity` | Main activity |
| | `standard` | Accounting standard of the column `recorded_close` in the trial balance |
| | `accounts_currency` | Functional currency of the accounts |
| | `tax_currency` | Currency in which taxable income is computed |
| | `consolidated` | How the Entity is included in the Consolidated Financial Statements |
| `entity_residence` | `basis` | `resident` if the country taxes the Entity as its resident. An Entity resident in two countries has two rows. One that is resident nowhere has one row for `created_in` with `not taxed there`. |
| | `tax_number` | Tax identification number, `none` if there is none |
| `entity_owner` | `owner` | Direct owner. Owners outside the group may be reported as one row, `outside owners`. |
| | `from_date` | First day on which the percentages apply: one row for the start of the year, and one for each later change |
| | `profit`, `capital`, `reserves`, `voting` | Share of all such rights in the Entity, 0.25 for 25% |
| `entity_change` | `before`, `after` | What applied until then and what applies since, `none` if nothing did |

# What the Group Decides

| Data | Decision |
| --- | --- |
| `entity_residence`, `created_in` | Location of the Entity, also where it has two residences or none (Article 10.3) |
| `consolidated` | Whether it is a Constituent Entity. One left out only for its size, for materiality or because it is held for sale still belongs to the group (Article 1.2.2). |
| `activity`, `fund` | Whether it is an Excluded Entity (Article 1.5) or an Investment Entity |
| `entity_owner` | Which Parent Entity is taxed for it, and whether it is a Joint Venture or a Minority-Owned Constituent Entity |
| `owners_taxed`, `main_entity` | How income and tax are divided between the Entity, its owners and its permanent establishments |
| `accounts_currency`, `tax_currency` | If they differ, exchange gains and losses are adjusted (Article 3.2.1(f)) |
| `entity_change` | Income and tax of the year in which an Entity joins or leaves (Article 6.2). An Entity that moves stays for that year where it was at its start (Article 10.3). |

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Every company in the consolidation, and every group company in any other file, has a row in `entity` | Ask for the company |
| All seven questions are answered | Ask again |
| On every day, the rights of all owners add up to 1 | Ask for the missing owner |
| The owners agree with [Shareholdings](Shareholdings.md), where the holding is reported there | Ask both |
| A yes to question 1 has a permanent establishment with that `main_entity`, a yes to question 7 a row in `entity_change` | Ask for the facts |
| Every difference from last year has a row in `entity_change` | Ask what changed and when |
