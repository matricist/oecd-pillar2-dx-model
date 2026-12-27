# Subsidiary Data Collection Model

How the data that each subsidiary reports is gathered into one input for the group.

**Status: outline.** The scope is not decided. The Output below is a starting assumption, and the sections marked "To be defined" are empty.

# Input

What each subsidiary reports. To be defined.

# Output

The part of the [Input Model](../GIR-Model/Input/Model.md) that is indexed by Entity, from which the [Taxing Rights Model](../Taxing-Rights-Model/Workflow.md) and the [Link Model](../GIR-Model/Link/Model.md) calculate:

| Part | Content |
| --- | --- |
| [Entities](../GIR-Model/Input/Model.md#entities), [TINs](../GIR-Model/Input/Model.md#tins) | Name, identifier, direct interests, jurisdiction, classifications, tax identification numbers |
| [Amounts](../GIR-Model/Input/Model.md#amounts) | The vectors and matrices with $N$ rows, such as $\mathbf{fanil}$, $\mathbf{income\text{-}tax}$, $\mathbf{payroll}$, $\mathbf{tangible}$ |
| [Items](../GIR-Model/Input/Model.md#items) | Adjustments to accounting income, current tax and deferred tax expense |
| [International Shipping](../GIR-Model/Input/Model.md#international-shipping) | Revenue, costs and activities |
| [Tables](../GIR-Model/Input/Model.md#tables) | The rows that belong to an Entity |
| [Elections](../GIR-Model/Input/Model.md#elections) | The elections indexed by $N$ |

# Link

How the Output is built from the Input. To be defined.

# Constraints

What the reported data must satisfy. To be defined.
