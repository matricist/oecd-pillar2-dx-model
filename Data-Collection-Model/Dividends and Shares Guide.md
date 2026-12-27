# Dividends and Shares: Guide

How to fill in [Dividend Income](<Financial Statements/Dividend Income.md>), [Gains and Losses on Shares](<Financial Statements/Gains and Losses on Shares.md>), [Shareholdings](<Outside Financial Statements/Shareholdings.md>) and the dividends in [Tax Returns](<Outside Financial Statements/Tax Returns.md>), and what the group decides from them.

# For Subsidiaries

**From which companies do I report dividends?** From all of them: group Entities, joint ventures, associates and any other company. The rules treat them differently, and the group sorts them. Reporting only group dividends would lose the others.

**Which dividends that I distribute do I report?** Those to group Entities. Dividends to outside owners are not needed here.

**Which holdings do I report?** Those in companies that paid you a dividend or on which you recorded a gain or loss, and those in other companies that the group asks about. An instrument that the accounts treat as debt is not reported, and what it pays is interest. If an instrument has an equity and a debt part, report the equity part only.

**Which purchases and sales do I report?** Every change of your share is a new row in `share_rights`. Single purchases and sales, also of earlier years, are needed in `share_movement` only for companies on the list that the group sends: those in which the whole group holds less than 10%.

**No tax was withheld. What do I enter?** 0. If you do not know, leave the row open and say so; do not enter 0.

**My country does not tax the dividend. Do I fill in `dividend_taxation`?** Yes, with `taxable` 0. A dividend that is 95% exempt has 5% of the amount in `taxable`.

**How much income tax falls on the dividend?** You do not work this out. Report how the tax return treats the dividend. If your law lets credits of one income be used against the tax on another, also send the corporate income tax return with its foreign tax credit schedule.

**A dividend was declared this year and paid next year. Which year?** The year in which your accounts record it. The other side may use a different year.

**A company bought back its own shares from me.** Report the shares as a sale in `share_rights` and the gain or loss in `share_result`. If your accounts record a dividend for part of the price, report that part as a dividend.

**I sold shares to another group Entity.** Report it like any sale. The buyer reports the purchase.

# For the Group

## Which payer matters for which rule

| Use | Dividends from |
| --- | --- |
| Left out of revenue and profit in the Country-by-Country Report (OECD, Guidance on the Implementation of Country-by-Country Reporting, question 7.1) | Other Constituent Entities only |
| Excluded Dividend (Article 3.2.1(b)) | Every company, except on a Portfolio Shareholding held for less than a year, and on an Investment Entity under an Article 7.6 election |
| Tax allocated to the distributing Entity (Article 4.3.2(e)) | Constituent Entities, Joint Ventures and JV Subsidiaries held directly |

## Classifying a holding

1. **Add up** the rights of all group Entities in the issuer. The holding is a Portfolio Shareholding if the group's share of profits, capital, reserves or voting rights is below 10% (Commentary on Article 3.2.1(b), paras. 39 and 40). The test is made on the date of the dividend or sale.
2. For a **dividend** on a Portfolio Shareholding, test the year of holding for each receiver and share class. The shares bought last count as sold first, and a transfer within the group starts a new period (paras. 43 and 44).
3. For a **sale**, or a change in **fair value**, only the 10% test counts, not the period (Commentary on Article 3.2.1(c), paras. 48 and 56). A profit or loss under the **equity method** is always excluded.
4. A fair value change is adjusted for dividends that were excluded, so that the same amount is not removed twice (para. 49).
5. Apply the elections, which are the group's own decisions.

## Allocating the tax on a dividend

Both withholding tax and income tax on a net basis are allocated (Commentary on Article 4.3.2(e), para. 60), so a dividend may need both rows of work below.

| Tax | Amount |
| --- | --- |
| Withholding tax | `withheld`, as far as it is a tax expense in the receiver's accounts |
| Income tax, where credits cannot be used for other income | `taxable` × tax rate − `creditable`, and not below zero |
| Income tax, where they can | The four steps of the cross-crediting mechanism (Commentary on Article 4.3.2(a), paras. 52 to 52.33), for each `basket`. The allocation key of a payer is `taxable` × tax rate − `creditable`, and not below zero. |

The tax rate is that of the [tax return](<Outside Financial Statements/Tax Returns.md>). The mechanism needs the keys of all payers in the basket, also those outside the group (para. 52.32). This is a second reason to collect every dividend.

Where the tax then goes:

| Dividend | Tax |
| --- | --- |
| From a Constituent Entity, a Joint Venture or a JV Subsidiary | To the distributing Entity (Article 4.3.2(e)) |
| From another company, excluded from GloBE Income | Out of the receiver's Adjusted Covered Taxes (Article 4.1.3(a); Commentary, para. 52.28) |
| From another company, included in GloBE Income | Stays with the receiver (para. 52.28) |

The tax goes to the company that paid the dividend, not to the one that first earned the profit (Commentary on Article 4.3.2(e), para. 61).

**Joint Ventures.** Article 4.3.2(e) speaks only of Constituent Entities. This model also allocates the tax to a Joint Venture or a JV Subsidiary, since Chapters 3 to 7 apply to them as if they were Constituent Entities (Article 6.4.1(a)) and the Commentary counts them among the Entities that tax may be allocated to (para. 52.28). An associate that is not a Joint Venture under Article 10.1 is another company.

**Deemed distributions.** Collection starts from dividends recorded as income, so a deemed distribution has no row here. Tax on it is allocated too (Commentary on Article 4.3.2(e), para. 60.1); where there is any, it shows in the [Current Tax](<Financial Statements/Current Tax.md>), where `charged_on` is `deemed distribution`.
