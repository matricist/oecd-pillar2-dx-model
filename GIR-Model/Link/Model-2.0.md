# Link Model for schema 2.0

Schema 2.0 (October 2026) reports the results of the same calculation as schema 1.0 in another arrangement. The return in 2.0 is therefore defined as the return of the [Link Model](Model.md) with the rules below. Version 1.0 is for exchanges until 15 June 2028 and version 2.0 for exchanges from 25 June 2028, also of corrections to earlier returns.

The atoms of 2.0 are in [Atoms-2.0](../Output/Atoms-2.0.md). [Map-2.0](Map-2.0.md) gives the source of each value vector.

# Additional Input

| Name | Per | Content |
| --- | --- | --- |
| `NoPreviousRFYChanges` | Return | The corporate structure is unchanged since the last return |
| `InclusionEquityGainLoss` | Group with the Article 3.2.1(c) election | Equity gains and losses included under it |
| `ElectionYear` of Article 6.3.4 | Entity and triggering year | Year of the election |
| `Post2021BenefitsDTA` | Group and Transition Year | Deferred tax assets from benefits of a General Government granted after 30 November 2021 |
| `QDMTTNeutralisation` | QDMTT jurisdiction | The QDMTT neutralises such benefits in full |
| `SbSElection` | MNE Group | Side-by-Side Safe Harbour, for a UPE in a Qualified Side-by-Side Regime |

# Rules

| Part of the return | Rule |
| --- | --- |
| `UPE` | One `ID`, which holds the Excluded UPE status, Article 10.3.5, and the Side-by-Side election. |
| `Summary` | One `Summary`. Each `Summary` of 1.0 becomes one `SummaryInformation`. |
| `JurWithTaxingRights` in the Summary | A country code. `DiffDomesticTut` moves to `SummaryInformation`. |
| `JurisdictionSection` | One per unit instead of one per jurisdiction. The unit is named by `Subgroup`: the TIN of its top Entity and its types. A unit without a top Entity takes the TIN of its first Entity that no other member controls. |
| `SafeHarbour` | Repeated in the section of the unit. |
| `LowTaxJurisdiction` | In the section of the unit. `Article2.5.1TopUpTax` is reported per Low-Taxed Constituent Entity and their sum as `UTPR`. |
| `ETRRate`, `TopUpTaxPercentage`, `InclusionRatio`, `UTPRPercentage` | Rounded to six decimals instead of four. |
| `AdjustedFANIL` of an Entity | `Total` becomes `Post3.4and3.5FANIL`. `FANIL` moves into the adjustment between a Main Entity and its PE or a Flow-through Entity. |
| `Recast` of an Entity | One per Entity, the sum over its adjustments. |
| `CurrentTaxExpense` of an Entity | `Total` of its adjusted income tax. |
| `RecaptureDeferred` of a group | Once, instead of in every adjustment. |
| `Non-MaterialCE` | Without the `ID` of the Entities. |
| `PEAllocation` | The jurisdiction is given directly, without `JurOfOwners`. |
| `CEOwnerTIN` of Article 7.6 | TIN of the Entity that makes the election. |
| Annual elections | Always reported, as `true` or `false`. |
| Election and other years | The last day of the Fiscal Year. |
| Renamed | `AggregrateCurrentTax` to `AggregateCurrentTax`, `PostFilingAdjust` to `LossCarryBacks`, `UtilizedInRFY` to `UtilisedInRFY`, `Art4.4.7` to `Art4.4.7FiveYear`, `Boolean` to `Boolean1` |
| Left out | `LocalCurrency` of a section, `Total` of the shipping income of a group |

**Side-by-Side Safe Harbour.** The return has no `Summary`, `LowTaxJurisdiction`, or `UTPRAttribution`. Only the sections of jurisdictions with a QDMTT are left, with that jurisdiction alone as `JurWithTaxingRights` and Top-up Tax of zero after the safe harbour. An Entity outside those jurisdictions has the status GIR319.

# Verification

`v2.py` applies the rules to the return of `check.py`, reads the result into the atoms of 2.0, and writes it from them again with `../Output/serialize.py`. An element that 2.0 does not have stops the script. Two validators accept [sample-2.0.xml](sample-2.0.xml) and the same group under a Side-by-Side Safe Harbour against the OECD's schema (`../globe-xsd-2.0`), and both reject each of them with an invalid code.

# Open

- **Simplified ETR, Substance-based Tax Incentive, and UPE Safe Harbours.** Not calculated; their elements are marked Open in the Map.
- **Benefits of a General Government.** Reported, but their effect on Covered Taxes and on the QDMTT is not calculated.
- **`QDMTTChallenged`.** No input.
- **More than one Transition Year in a unit.** Version 2.0 has one `Transition` per unit; the script stops if there are more.
