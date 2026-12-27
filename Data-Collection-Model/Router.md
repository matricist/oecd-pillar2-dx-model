# Router

The general questions of every subject, and the document that each yes leads to, as part of the [Subsidiary Data Collection Model](Model.md). A document holds the tables, the more specific questions and the checks of its subject. After a no, nothing of it applies.

1.1 is a part of 1 and applies only where 1 exists. Every Entity answers the questions of the first level each year, whether or not anything is recorded; those on [Entities](#entities) are answered once, with the [Company File](<File Set.md#company-file>). The answers are in [`answer`](<File Set.md#meta-and-answers>), under the subject and the number, such as `Payroll 1.2`.

The trial balance asks nothing. It only tests the answers: dividend income after a no to dividends means that the answer is wrong.

# Entities

| | Question | If yes, go to |
| --- | --- | --- |
| 1 | Is any of your income **taxed elsewhere**, or in someone else's hands? | Its parts |
| 1.1 | Are you taxed on business carried on in **another country**, or do you have a branch there, with or without accounts of its own? | [Entities](Entities.md): a row in `entity` for each branch |
| 1.2 | Is any of your income taxed in the hands of your **owners** instead of yours? | [Entities](Entities.md): which owners, in a `note` |
| 2 | Is your activity one that has **rules of its own**? | Its parts |
| 2.1 | Do you operate ships in **international traffic**, or lease them out for it? | The shipping schedule in the [Model](Model.md#schedules) |
| 2.2 | Do you hold investments for **insurance policyholders**, or assets for **investors outside the group**? | [Entities](Entities.md): `activity`, and for whom in a `note` |

# Acquisitions

| | Question | If yes, go to |
| --- | --- | --- |
| 1 | Was your company, or a business that you now hold, **acquired** from outside the group at any time? | [Acquisitions](Acquisitions.md): `acquisition` |
| 1.1 | Do **your own accounts** contain fair values or goodwill from that acquisition? The price that you yourself paid for an asset does not count. | [Acquisitions](Acquisitions.md), question 1.1.1 |

**Accounts that test the answers:** goodwill, and every balance sheet account whose value comes from an acquisition, including deferred tax and equity.

# Dividends and Shares

| | Question | If yes, go to |
| --- | --- | --- |
| 1 | Did an **interest in a company**, in or outside the group, bring you income, a gain or a loss? | Its parts |
| 1.1 | Did a company **distribute a dividend to you**? | [Dividends and Shares](<Dividends and Shares.md>): `dividend`, `dividend_taxation` |
| 1.2 | Did you **sell** or otherwise give up an interest? | [Dividends and Shares](<Dividends and Shares.md>): `share_result` |
| 1.3 | Did its **value** change in your accounts: by fair value, under the equity method, or by impairment? | [Dividends and Shares](<Dividends and Shares.md>): `share_result` |
| 2 | Did you **distribute a dividend** to a group Entity? | [Dividends and Shares](<Dividends and Shares.md>): `dividend` |

**Accounts that test the answers:** dividend income; dividends declared in equity; changes in fair value, share of profit under the equity method, impairment, and gains and losses on sale, in profit or loss and in other comprehensive income.

# Tangible Assets

| | Question | If yes, go to |
| --- | --- | --- |
| 1 | Do you own or use any **tangible assets**, natural resources, or government licences to use land or resources? | [Tangible Assets](<Tangible Assets.md>): `asset_use` |
| 1.1 | Are they **recorded** in your balance sheet, owned or leased? Assets used free of charge or leased for a short time may not be. | [Tangible Assets](<Tangible Assets.md>): `tangible_asset` |
| 1.2 | Do you hold any of them for something **other than your own use**: leased out, as an investment, for sale, or in international shipping? | [Tangible Assets](<Tangible Assets.md>): an asset group of its own for each use |
| 1.3 | Are any of them in **another country**, all year or part of it? | [Tangible Assets](<Tangible Assets.md>): an asset group of its own for each country |
| 1.4 | Are any of them carried at a **revalued** amount? | [Tangible Assets](<Tangible Assets.md>): `revaluation` |

**Accounts that test the answers:** property, plant and equipment, right-of-use assets, natural resources, government licences to use land or resources, investment property, assets held for sale; the revaluation reserve; lease expense.

# Payroll

| | Question | If yes, go to |
| --- | --- | --- |
| 1 | Does **anyone work** for you? | [Payroll](Payroll.md): `staff_group` |
| 1.1 | Are they your **employees**, full-time or part-time? | [Payroll](Payroll.md): `payroll_cost` |
| 1.2 | Are they **independent contractors** in your ordinary operations, under the direction and control of the group? Only natural persons count, including those employed by a staffing company. Employees of a company that supplies you with goods or services do not. | [Payroll](Payroll.md): `payroll_cost` |
| 1.3 | Does **another company** bear their cost, or do your staff work for another group Entity? | [Intragroup Transactions](#intragroup-transactions) 1.1, for the charge, with kind `staff` |
| 1.4 | Do any of them work in **another country** for half of the time or more? | [Payroll](Payroll.md): a group of staff of their own |
| 1.5 | Do any of them **build or develop assets**, so that their cost is recorded in inventory, construction in progress or development costs? | [Payroll](Payroll.md): `payroll_cost`, also for those accounts |

**Accounts that test the answers:** every account that contains staff costs: wages, bonuses, benefits, pensions, stock-based compensation, employer social security contributions and payroll taxes, whether in cost of sales, administrative expenses or research; staff costs recorded in assets; fees of independent contractors.

# Intragroup Transactions

| | Question | If yes, go to |
| --- | --- | --- |
| 1 | Do you have any **dealings with a group Entity**, with or without a charge? | Its parts |
| 1.1 | Do you **supply** it, or does it supply you: goods, services, staff, licences, leases, guarantees or anything else? | [Intragroup Transactions](<Intragroup Transactions.md>): `trade_terms`, `intragroup_trade` |
| 1.2 | Did an **asset** other than inventory pass between you? | [Intragroup Transactions](<Intragroup Transactions.md>): `transfer_contract`, `asset_transfer`; for the buyer `asset_taxation` |
| 1.3 | Is there a **loan** between you, with or without interest? | [Intragroup Transactions](<Intragroup Transactions.md>): `loan_contract`, `intragroup_loan`, `loan_taxation` |
| 1.4 | Was a **price** between you changed afterwards? | [Intragroup Transactions](<Intragroup Transactions.md>), questions 1.4.1 and 1.4.2 |

**Accounts that test the answers:** income, expenses, receivables, payables and loans with group Entities; for price adjustments, every profit or loss account.

# Current Tax

| | Question | If yes, go to |
| --- | --- | --- |
| 1 | Are you subject to a **tax on income**, in your country or another? | [Current Tax](<Current Tax.md>): `tax_return`, `tax_charge`, `tax_payment` |
| 1.1 | Are you taxed on the **income of another company or of a branch** before it is distributed, such as under a controlled foreign company (CFC) regime, even if credits leave no tax to pay? | [Current Tax](<Current Tax.md>): `inclusion_regime`, `attributed_income`; question 1.1.1 |
| 1.2 | Are you entitled to a **tax credit**, or to a grant given through the tax system? | [Current Tax](<Current Tax.md>): `credit_terms`, `tax_credit` |
| 1.3 | Is any of your tax **not final**? | [Current Tax](<Current Tax.md>), questions 1.3.1 to 1.3.3 |

**Accounts that test the answers:** current tax expense, taxes on income recorded in operating expenses, equity or other comprehensive income, tax payable and receivable, income from grants.

# Deferred Tax

| | Question | If yes, go to |
| --- | --- | --- |
| 1 | Will your tax of **later years** be higher or lower because of what has happened up to now? | Its parts |
| 1.1 | Do you have **tax losses** or unused tax credits that you can still use? | [Deferred Tax](<Deferred Tax.md>): `tax_loss`, `deferred_tax` |
| 1.2 | Do you have assets or liabilities whose value for **tax differs** from your accounts? | [Deferred Tax](<Deferred Tax.md>): `deferred_tax`, `deferred_tax_movement` |
| 1.3 | Will you be taxed on **other income**: profits that a subsidiary has not yet distributed, or income of another company or of a branch? | [Deferred Tax](<Deferred Tax.md>): `deferred_tax` with that cause |
| 1.4 | Is any of this **uncertain or changed**? | [Deferred Tax](<Deferred Tax.md>), questions 1.4.1 to 1.4.3 |

**Accounts that test the answers:** deferred tax expense, deferred tax assets and liabilities.

# Checks on Receipt

| Check | If it fails |
| --- | --- |
| Every question of the first level is answered, and every part of what exists; what exists has its rows, and a `note` where nothing is recorded in the accounts | Ask again |
| What exists has at least one part, where the question itself has no document to go to | Ask what it refers to |
| Where the answer is no, the accounts named for the subject have no such balance | Ask what the balance is |
