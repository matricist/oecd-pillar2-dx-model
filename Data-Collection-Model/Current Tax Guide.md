# Current Tax: Guide

How to report the income of others on which an owner is taxed, in [Current Tax](<Current Tax.md>), and what the group decides from it.

# For Subsidiaries

**Which regimes do I report?** Every regime that taxes you on the income of another company or of a branch, whether or not that income is distributed to you: rules on controlled foreign companies, on foreign permanent establishments, and on entities that your law looks through. A regime has one row in `inclusion_regime`, whatever it is called.

**Is my regime blended?** Yes, if it adds up the income, losses and creditable taxes of all your foreign companies and taxes the total. No, if the income of each company is determined and taxed apart. That credits may be used across companies does not make a regime blended; report that in `basket`.

**A blended regime gives me one amount of tax. Which company do I enter?** `several` in `tax_charge`. In `attributed_income`, list every company with its own income, also companies outside the group and companies with a loss. Do not divide the tax.

**My tax on this income is part of my normal income tax.** Leave the charge as `own income` and fill in `attributed_income`.

**Credits leave no tax to pay.** Report the rows anyway.

## Examples

| Regime | `blended` | Why |
| --- | --- | --- |
| United States, GILTI (tax years that began before 2026) | Yes | Income, losses and creditable taxes of all CFCs are added up. `tax_rate` is 10.5%: 21% on half of the income. |
| United States, NCTI (tax years that began after 31 December 2025) | Yes | GILTI under a new name, with the same addition. `tax_rate` is 12.6%: 21% on 60% of the income. |
| United States, Subpart F | No | The income of each CFC is determined apart and taxed at 21%. Credits may be used across CFCs within a `basket`. |
| A regime that adds the income of each low-taxed CFC to the owner's taxable income | No | Each CFC is tested and taxed apart |

# For the Group

## What `blended` decides

| | Not blended | Blended |
| --- | --- | --- |
| Current tax | On each company's income; where credits are used across companies, the cross-crediting mechanism (Commentary on Article 4.3.2, paras. 52 to 53) | For Fiscal Years that begin on or before 31 December 2025 and end on or before 30 June 2027, by a formula of its own (Commentary on Article 4.3.2(c), paras. 58.1 to 58.7) |
| Companies outside the group | Take their part, so that it is removed (para. 52.28) | Take their part (para. 58.7) |
| Deferred tax | Allocated in five steps, unless the group elects to leave it out (Commentary on Article 4.4.1, paras. 71.4 to 71.17) | Left out in all jurisdictions (para. 71.4) |

Tax on Passive Income is allocated only up to the limit of Article 4.3.3. This does not apply to permanent establishments (para. 52.35).

## Is it a Blended CFC Tax Regime?

A yes from the subsidiary is not enough. The Commentary also requires that tax arises only below a threshold of less than 15%, and that the group's domestic income is not taken into account, except for losses (Commentary on Article 4.3.2(c), paras. 58.2 and 58.5). The group takes the threshold from the law.

| Regime | Threshold | Result |
| --- | --- | --- |
| GILTI | 13.125% | A Blended CFC Tax Regime. It is the example of the Commentary (paras. 58.3 to 58.5). |
| NCTI | 14%: 12.6%, with 90% of foreign taxes creditable | Meets the definition as this model reads it. The Commentary of 2026 does not name it. |
| Subpart F | None below 15% | Not one, as this model reads the definition |

**Open point.** The formula has ended for years that begin after 31 December 2025, and the Commentary does not say how the tax of a blended regime such as NCTI is allocated from then on. The data to collect are the same under either method.
