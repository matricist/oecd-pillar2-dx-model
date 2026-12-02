# OECD Pillar Two DX Model

A formal model of how the OECD Pillar Two (GloBE) rules allocate taxing rights: who is charged how much Top-up Tax, under which rule, in which jurisdiction. It is written as vectors, matrices, and the equations they satisfy, so every result can be traced to its rule and checked.

$$
\mathbf{L}:=(\mathbf{I}-\mathbf{X}_0)^{-1},\qquad
\mathbf{Y}:=\operatorname{diag}(\mathbf{L})^{-1}(\mathbf{L}-\mathbf{I})
$$

Direct ownership $\mathbf{X}_0$ becomes direct and indirect ownership $\mathbf{Y}$, with circular holdings and treasury shares resolved. The rest of the model is built the same way.

## Contents

| | |
| --- | --- |
| [Taxing Rights Model](Taxing-Rights-Model/Workflow.md) | Ownership, JV Groups and Minority-Owned Subgroups, calculation groups, Top-up Tax, Parent Entities, and the allocation of Top-up Tax under the IIR and the UTPR. One document per step. |
| [Example](Taxing-Rights-Model/Example.md) | One group of 25 Entities followed through every step. |
| [GIR Model](GIR-Model/Link/Model.md) | The GloBE Information Return: the [schema as equations](GIR-Model/Output/Model.md), the [input](GIR-Model/Input/Model.md), and the link that carries the results into the return. |

## Related

[Pillar Two Portal](https://www.pillartwoportal.com): a wiki of the GloBE rules in the order they apply, with sources, jurisdiction facts, the GIR as a form, and calculators that follow this model.

## License

[CC BY-NC 4.0](LICENSE), unless otherwise noted. Attribution is required, and commercial use requires separate permission from the copyright holder.
