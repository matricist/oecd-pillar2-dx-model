# OECD Pillar Two DX Model

A formal model of how the OECD Pillar Two (GloBE) rules allocate taxing rights: who is charged how much Top-up Tax, under which rule, in which jurisdiction. It is written as vectors, matrices, and the equations they satisfy, so every result can be traced to its rule and checked.

## Contents

| | |
| --- | --- |
| [Taxing Rights Model](Taxing-Rights-Model/Workflow.md) | Ownership, JV Groups and Minority-Owned Subgroups, calculation groups, Top-up Tax, Parent Entities, and the allocation of Top-up Tax under the IIR and the UTPR. One document per step. |
| [Example](Taxing-Rights-Model/Example.md) | One group of 25 Entities followed through every step. |
| [GIR Model](GIR-Model/Link/Model.md) | The GloBE Information Return: the [schema as atoms](GIR-Model/Output/Model.md), the [input](GIR-Model/Input/Model.md), and the link that carries the results into the return, in schema [1.0](GIR-Model/Link/sample.xml) and [2.0](GIR-Model/Link/Model-2.0.md). |
| [Subsidiary Data Collection Model](Data-Collection-Model/Model.md) | How the data that each subsidiary reports becomes the input of the two models: totals and substance for an estimate, then trial balances and schedules for the full calculation. |

## Related

[Pillar Two Portal](https://www.pillartwoportal.com): a wiki of the GloBE rules in the order they apply, with sources, jurisdiction facts, the GIR as a form, and calculators that follow this model.

## License

[CC BY-NC 4.0](LICENSE), unless otherwise noted. Attribution is required, and commercial use requires separate permission from the copyright holder.
