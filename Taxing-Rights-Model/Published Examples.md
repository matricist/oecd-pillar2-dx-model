The examples the OECD has published for the rules of this model, each evaluated with the formulas of the documents and compared with the result the source states. They are the only results here that do not come from the model itself.

[verify.py](verify.py) holds every example as a fixed case and repeats the comparison on each run.

# Sources

- **Examples**: OECD (2022), *Tax Challenges Arising from the Digitalisation of the Economy – Global Anti-Base Erosion Model Rules (Pillar Two) Examples*. The examples of Chapter 2, numbered by Article.
- **Commentary**: OECD (2026), *Consolidated Commentary to the Global Anti-Base Erosion Model Rules*. The examples worked in the text, cited by paragraph.

"Implemented" in an example is read as a Qualified IIR in force. Where an example gives no controlling Entity, the Entity with the larger interest controls, and otherwise the UPE.

# Result

| | Examples | Agree | Differ |
| --- | --- | --- | --- |
| Illustrative examples, Articles 2.1 to 2.6 | 10 | 10 | 0 |
| Commentary | 9 | 8 | 1 |
| **Total** | **19** | **18** | **1** |

The one difference is a reading of Article 2.1.3(a) for a Multi-Parented MNE Group, see [below](#the-difference).

# Illustrative Examples

| Example | Structure | Stated result | Model |
| --- | --- | --- | --- |
| 2.1.3-1 | A UPE without an IIR holds two IPEs under a Qualified IIR, each with 50% of the low-taxed Entity | Each IPE pays 50% | $\mathbf{Net\text{-}iir}$ 0.5 and 0.5 |
| 2.1.3-2 | The UPE holds B Co 1 (100%) and B Co 2 (80%); B Co 1 holds 20% of B Co 2 and 10% of C Co; B Co 2 holds 90% of C Co | B Co 2 pays 90%. B Co 1 has 28% and is reduced by the 18% it holds through B Co 2 | 0.9; $\mathbf{Gross\text{-}iir}$ 0.28, $\mathbf{Net\text{-}iir}$ 0.1 |
| 2.1.5-1 | UPE 60% → B Co 100% → C Co 100% → D Co, all Parent Entities under a Qualified IIR | B Co and C Co are POPEs. B Co pays 100%, C Co is excluded by Article 2.1.5, the UPE is reduced to zero | $\mathbf{pope}$ for both; B Co 1, C Co not payable, UPE 0 |
| 2.1.5-2 | As before, but B Co holds only 90% of C Co | 46% of C Co is held outside the group. C Co pays 100%. B Co still applies the IIR and is offset | 0.46; C Co 1; B Co payable with 0 after the offset; UPE 0 |
| 2.2.3-1 | The UPE holds 70% of B Co, 70% of C Co and all of D Co; B Co, a POPE, holds 20% of C Co. Top-up Tax of 1,000 (C Co) and 500 (D Co) | B Co 200. UPE 840 for C Co, less an offset of 140: 700. UPE 500 for D Co | 200; 840, 140, 700; 500 |
| 2.3.2-1 | UPE 60% → B Co (POPE) 100% → C Co. Top-up Tax of 10 | B Co 10. UPE 6, offset 6, pays 0 | 10; 6, 0 |
| 2.3.2-2 | UPE holds 60% of B Co and 50% of C Co; B Co holds 50% of C Co. Top-up Tax of 10 | B Co 5. UPE 8, offset 3, pays 5 | 5; 8, 5 |
| 2.3.2-3 | A UPE without an IIR holds B Co (100%) and 60% of C Co; B Co holds 40% of C Co; C Co holds D Co. Top-up Tax of 10 | B Co 4, offset 4, pays 0. C Co pays 10 | 4, 0; 10 |
| 2.5.3-1 | A UPE without an IIR holds 55% of C Co directly and 40% through B Co, which is under a Qualified IIR. Top-up Tax of 100 | B Co pays 40. UTPR Top-up Tax Amount 60 | 40; $\mathbf{utpr\text{-}ratio}$ 0.6 |
| 2.6.4-1 | Two UTPR jurisdictions with equal UTPR Percentages over several Fiscal Years | Year 1: 50% each. Year 2, B has not collected: 0% and 100%. Year 3, neither has collected: 50% each (Article 2.6.4) | 0.5; 0 and 1; 0.5 |

Examples 2.2.4-1 (income of a Reverse Hybrid Entity allocated to an owner outside the group) and 2.4.1-1 and 2.4.2-1 (how a UTPR jurisdiction collects its amount) concern rules this model takes as given or leaves to the jurisdiction, and are not compared. The examples of the other Chapters are not compared.

# Commentary

| Paragraph | Structure | Stated result | Model |
| --- | --- | --- | --- |
| Article 2.1 ¶8–9 | UPE 60% → Parent Entity 100% → low-taxed Entity | The UPE alone would pay 60%. The POPE pays the Top-up Tax and the UPE is reduced | UPE 0.6 before the offset and 0 after; POPE 1 |
| Article 2.1.6 ¶26, first case | Hold Co → B Co 1 → B Sub 1, both in a jurisdiction with a domestic IIR that also applies to the Parent Entity itself; Hold Co under a Qualified IIR | Only Hold Co applies the IIR, to both | Hold Co 1 and 1; B Co 1 payable for neither |
| Article 2.1.6 ¶26, second case | As before, Hold Co without an IIR | B Co 1 applies the IIR to B Sub 1 and to itself | B Co 1 pays 1 for B Sub 1 and 1 for itself |
| Article 5.6 ¶102 | The UPE holds 60% of B Co, whose Controlling Interests are held through a MOPE | B Co is not a MOCE and not a member of the subgroup | $\mathbf{mope}$ for A Co; B Co neither $\mathbf{mocec}$ nor in $\mathbf{Mosg}$ |
| Article 6.4.1 ¶91 | Hold Co 50% → JV Co 80% → Sub Co, each with a Top-up Tax of 100 | Allocable Share 50 and 40 | 50 and 40 |
| Article 6.4.1 ¶93 | The same JV Group, with no Qualified IIR | JV Group Top-up Tax of 90 for the UTPR | 90 |
| Article 6.5 ¶106 | Two UPEs hold 60% and 40% of Sub Co, which holds the low-taxed Entity | Sub Co is not a POPE. The UPEs pay 60% and 40% | not $\mathbf{pope}$; 0.6 and 0.4 |
| Article 6.5 ¶107 | As before, but only the UPE with 60% is under a Qualified IIR | Sub Co applies the IIR, and that UPE is reduced under Article 2.3 | **Sub Co is displaced; that UPE pays 0.6** |
| Article 7.4.5 ¶86 | An Investment Entity held 90% | The Inclusion Ratio is adjusted to 90% / 90% = 1 | $\alpha=0.9$; $\mathbf{Charged}$ 1 |

The example of the Commentary on Article 5.4.3 ¶70, on Top-up Tax without Net GloBE Income, is worked in [Example](<Example.md#top-up-tax-without-net-globe-income>) with the amounts of the Commentary, and agrees.

# The Difference

In a Multi-Parented MNE Group, the Commentary on Article 6.5 ¶107 applies Article 2.1.3(a) only where every UPE that holds an interest in the Intermediate Parent Entity is required to apply a Qualified IIR. Where one of them is not, the Intermediate Parent Entity applies the IIR itself, and the UPE under a Qualified IIR is reduced by the offset.

[Taxing Rights](<Taxing Rights.md#iir-payability>) lets a UPE that controls an Intermediate Parent Entity and is charged for the same Entity under a Qualified IIR displace it, whatever another UPE applies. In the example the UPE with 60% then pays 60%, and the 40% of the other UPE is left to the UTPR. The Commentary's reading collects the whole Top-up Tax under the IIR. A group with one UPE is not affected.

# Limits

- The comparison shows that the model reproduces the results of these examples. It does not show that the model is right where no example exists.
- The structures of the examples are small. The larger structure of [Example](Example.md) and the random groups of [verify.py](verify.py) test what the examples do not reach, but against the model's own identities, not against a published answer.
- The facts of the illustrative examples were transcribed from the published text, and the ownership arithmetic of each was checked against its stated result.
