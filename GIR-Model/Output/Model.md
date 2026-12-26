# Output Model

The GloBE Information Return schema (`../globe-xsd`) expressed as atomic vectors and matrices. The [Link Model](../Link/Model.md) defines each atom from the [Input Model](../Input/Model.md) and the results of the Taxing Rights Model. Whether a set of atoms is a valid return is decided by the XSD itself: [validate.py](../Link/validate.py) serializes the atoms and checks them with two XSD validators. `generate.py` derives the atoms below from the XSD.

# Atoms

| Atom | Type | One per | Count |
| --- | --- | --- | --- |
| $n_r$ | $\mathbb{N}$ | Relation $r$ | 84 |
| $\mathbf{P}_r$ | $\{0,1\}^{n_q\times n_r}$ | Relation $r$ other than the root, with parent relation $q$ | 83 |
| $\mathbf{x}_v$ | $D_t^{\,n_r}$ | Simple-typed element, attribute, or text value | 493 |
| $\boldsymbol{\pi}_v$ | $\{0,1\}^{n_r}$ | Optional node | 255 |

- **Relation.** The root element and every element that may occur more than once is a relation with $n_r$ rows. Every other node is inlined into the nearest enclosing relation.
- **Parent matrix.** $(\mathbf{P}_r)_{ij}=1$ iff row $j$ of $r$ is a child of row $i$ of its parent relation.
- **Value vector.** Entry $i$ is the value of the node in row $i$; $D_t$ is the value space of its type $t$, listed in [Types.md](Types.md).
- **Presence vector.** Entry $i$ is 1 iff the node is present in row $i$. Optional nodes are optional elements, optional attributes, optional sequences, and the alternatives of a choice.

A required node has no presence vector. Its presence is the presence vector of the nearest enclosing optional node in the same relation, or $\mathbf{1}$ if there is none.

# Serialization

- **Order.** Elements are serialized in schema order, which is the order of the vectors in [Atoms.md](Atoms.md); rows are serialized in index order.
- **Namespaces.** An element takes the target namespace of the schema that declares it, so the children of `DocSpec` are in the `stf` namespace and every other element in `globe`. `serialize.py` applies this.

# Files

| File | Content |
| --- | --- |
| [Atoms.md](Atoms.md) | The 84 relations and the vectors of each |
| [Types.md](Types.md) | The 44 types, their value spaces, and the enumeration values |
| [Atoms-2.0.md](Atoms-2.0.md), [Types-2.0.md](Types-2.0.md) | The same for schema 2.0 (`../globe-xsd-2.0`): 77 relations, 555 value and 311 presence vectors, 46 types |
| `generate.py` | Derives the files from the XSD: `python generate.py`, or `python generate.py 2.0` |
| `serialize.py` | Writes a set of atoms as GIR XML, in version 2.0 with `GIR_SCHEMA=2.0` |
