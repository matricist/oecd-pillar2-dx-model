# Example

This example follows one group of 25 Entities, headed by a US parent, through the Taxing Rights Model: from its ownership structure to the classification of each Entity, the groups in which amounts are aggregated, and the jurisdictions that may collect Top-up Tax. The group is built to contain the cases the documents distinguish; [Coverage](#coverage) lists them, and the few it leaves out.

Each section applies one document and links to it; the symbols are defined there. Jurisdiction codes other than US are placeholders, and what each jurisdiction has implemented is an assumption.

# Terms

| Term | Meaning | Defined in |
| --- | --- | --- |
| UPE | Ultimate Parent Entity: the Entity at the top of the group | Input |
| CE | Constituent Entity: an Entity of the group that is subject to the rules | Input |
| Excluded Entity | An Entity outside the rules, such as a pension fund | Input |
| PE | Permanent Establishment: a branch treated as a separate Entity | Input |
| Investment Entity | A fund or similar Entity, calculated separately | Input |
| Stateless Entity | A Flow-through Entity that is not the UPE and is not required to apply an IIR, or a PE described in paragraph (d) | [Location](Location.md) |
| JV, JV Subsidiary | An equity-method Entity held at least 50% by the UPE, and the Entities it controls | [Subgroups](<Subgroups.md#jv-groups>) |
| MOCE | Minority-Owned Constituent Entity: held 30% or less by the UPE | [Subgroups](<Subgroups.md#minority-owned-subgroups>) |
| MOPE, MOS | The top MOCE of a Minority-Owned Subgroup, and the MOCEs it controls | [Subgroups](<Subgroups.md#minority-owned-subgroups>) |
| Single MOCE | A MOCE outside every Minority-Owned Subgroup | [Subgroups](<Subgroups.md#minority-owned-subgroups>) |
| IPE | Intermediate Parent Entity: a CE that owns another CE | [Taxing Rights](<Taxing Rights.md#identification-of-parent-entities>) |
| POPE | Partially-Owned Parent Entity: a parent more than 20% owned outside the group | [Taxing Rights](<Taxing Rights.md#identification-of-parent-entities>) |
| IIR | Income Inclusion Rule: a Parent Entity pays the Top-up Tax of the Entities it owns | [Taxing Rights](<Taxing Rights.md#iir-payability>) |
| UTPR | Undertaxed Profits Rule: collects Top-up Tax that no IIR collects | [Taxing Rights](<Taxing Rights.md#utpr-taxing-rights>) |
| QDMTT | Qualified Domestic Minimum Top-up Tax: a jurisdiction collects the Top-up Tax of its own Entities | [Taxing Rights](<Taxing Rights.md#qdmtt-taxing-rights>) |
| TCSH | Transitional CbCR Safe Harbour: a simplified test that can set Top-up Tax to zero | [TCSH](<Transitional CbCR Safe Harbours Test.md>) |

# Jurisdictions

| Code | IIR | Qualified IIR | Domestic IIR | Self IIR | UTPR | QDMTT |
| --- | --- | --- | --- | --- | --- | --- |
| US | – | – | – | – | – | – |
| XN | ✓ | – | ✓ | ✓ | – | – |
| XQ | ✓ | ✓ | ✓ | – | ✓ | ✓ |
| XR | ✓ | ✓ | – | – | – | – |
| XD | – | – | – | – | – | ✓ |
| XL | – | – | – | – | – | – |
| XM | – | – | – | – | – | – |
| XK | ✓ | ✓ | – | – | – | – |

What a jurisdiction has implemented decides which Parent Entities can be charged. A Qualified IIR is one recognised as equivalent to the model rules, and a Domestic IIR also applies to low-taxed Entities in the Parent Entity's own jurisdiction. A Self IIR is a domestic IIR under which a Parent Entity can pay its own Top-up Tax.

# Ownership Structure

```mermaid
flowchart TD
    UPE["UPE · US"]
    EE["EE · US<br/>Excluded Entity"]
    A["A · XN<br/>IPE"]
    B["B · XQ<br/>IPE"]
    C["C · XR<br/>IPE"]
    PE["PE · XQ<br/>Permanent Establishment"]
    IE1["IE1 · XL<br/>Investment Entity"]
    ST["ST · stateless"]
    JV["JV · XL<br/>JV"]
    JS1["JS1 · XL<br/>JV Subsidiary"]
    JS2["JS2 · XL<br/>JV Subsidiary · Single MOCE"]
    P1["P1 · XN<br/>MOPE · POPE"]
    P2["P2 · XR<br/>MOS · POPE"]
    P3["P3 · XR<br/>MOS · POPE"]
    IE2["IE2 · XL<br/>MOS · Investment Entity"]
    S["S · XD<br/>Single MOCE"]
    IE3["IE3 · XL<br/>Single MOCE · Investment Entity"]
    L1["L1 · XM"]
    L2["L2 · XM"]
    D["D · XK<br/>IPE"]
    E["E · XQ<br/>IPE"]
    F["F · XK<br/>IPE"]
    V["V · XR<br/>POPE"]
    W1["W1 · XL"]
    W2["W2 · XL"]

    UPE -->|100%| EE
    UPE -->|100%| A
    UPE -->|30%| P1
    UPE -->|20%| IE3
    EE -->|25%| S
    A -->|100%| B
    A -->|100%| D
    D -->|90%| E
    F -.->|10%| E
    E -->|100%| F
    B -->|90%| C
    C -->|10%| C
    B -->|100%| ST
    B -.->|50%| JV
    C -->|100%| PE
    C -->|60%| IE1
    B -.->|40%| IE1
    B -->|100%| L1
    B -->|100%| L2
    JV -->|30%| JS2
    JV -->|100%| JS1
    JS1 -.->|6%| S
    P1 -->|80%| P2
    P2 -->|100%| P3
    P3 -->|100%| IE2
    UPE -->|79%| V
    V -->|60%| W1
    V -->|60%| W2
    UPE -.->|1%| W2
```

A solid arrow is a direct Ownership Interest held together with direct control; a dashed arrow is an Ownership Interest without control. The arrow from C to itself is treasury shares, and the arrow from F back to its parent E is a circular holding. Interests not shown are held outside the group. JV is reported under the equity method and has no controller.

# Matrices

The structure above as the two input matrices of the model, and the two matrices the model derives from them. Entry $(i,j)$ of an ownership matrix is the share of Entity $j$ held by Entity $i$; entry $(i,j)$ of a control matrix is 1 when Entity $i$ controls Entity $j$. Rows and columns follow the Entity index $i$ in [Entities](#entities), and a dot is 0.

**Direct Ownership Interest matrix** $\mathbf{X}_0$

The arrows of the diagram, with their percentages. Input; see [Ownership Interest](<Ownership Interest.md#direct-ownership-matrix>).

$$
\scriptsize
\begin{array}{r|ccccccccccccccccccccccccc}
 & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 & 13 & 14 & 15 & 16 & 17 & 18 & 19 & 20 & 21 & 22 & 23 & 24 & 25 \\ \hline
\text{1 UPE} & \cdot & 1 & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 0.3 & \cdot & \cdot & \cdot & \cdot & 0.2 & \cdot & \cdot & \cdot & \cdot & \cdot & 0.79 & \cdot & 0.01 \\
\text{2 EE} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 0.25 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{3 A} & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{4 B} & \cdot & \cdot & \cdot & \cdot & 0.9 & \cdot & 0.4 & 1 & 0.5 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{5 C} & \cdot & \cdot & \cdot & \cdot & 0.1 & 1 & 0.6 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{6 PE} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{7 IE1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{8 ST} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{9 JV} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 0.3 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{10 JS1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 0.06 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{11 JS2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{12 P1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 0.8 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{13 P2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{14 P3} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{15 IE2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{16 S} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{17 IE3} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{18 L1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{19 L2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{20 D} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 0.9 & \cdot & \cdot & \cdot & \cdot \\
\text{21 E} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot \\
\text{22 F} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 0.1 & \cdot & \cdot & \cdot & \cdot \\
\text{23 V} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 0.6 & 0.6 \\
\text{24 W1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{25 W2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\end{array}
$$

**Direct and indirect Ownership Interest matrix** $\mathbf{Y}=f(\mathbf{X}_0)$

$f$ is the [direct method of Ownership Interest](<Ownership Interest.md#direct-method>). It adds up every ownership path, so that $(\mathbf{Y})_{ij}$ is the total share of Entity $j$ that Entity $i$ holds, directly and through other Entities.

$$
\scriptsize
\begin{array}{r|ccccccccccccccccccccccccc}
 & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 & 13 & 14 & 15 & 16 & 17 & 18 & 19 & 20 & 21 & 22 & 23 & 24 & 25 \\ \hline
\text{1 UPE} & \cdot & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 0.5 & 0.5 & 0.15 & 0.3 & 0.24 & 0.24 & 0.24 & 0.28 & 0.2 & 1 & 1 & 1 & 1 & 1 & 0.79 & 0.474 & 0.484 \\
\text{2 EE} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 0.25 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{3 A} & \cdot & \cdot & \cdot & 1 & 1 & 1 & 1 & 1 & 0.5 & 0.5 & 0.15 & \cdot & \cdot & \cdot & \cdot & 0.03 & \cdot & 1 & 1 & 1 & 1 & 1 & \cdot & \cdot & \cdot \\
\text{4 B} & \cdot & \cdot & \cdot & \cdot & 1 & 1 & 1 & 1 & 0.5 & 0.5 & 0.15 & \cdot & \cdot & \cdot & \cdot & 0.03 & \cdot & 1 & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{5 C} & \cdot & \cdot & \cdot & \cdot & 0.1 & 1 & 0.6 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{6 PE} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{7 IE1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{8 ST} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{9 JV} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 0.3 & \cdot & \cdot & \cdot & \cdot & 0.06 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{10 JS1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 0.06 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{11 JS2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{12 P1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 0.8 & 0.8 & 0.8 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{13 P2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{14 P3} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{15 IE2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{16 S} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{17 IE3} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{18 L1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{19 L2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{20 D} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 1 & \cdot & \cdot & \cdot \\
\text{21 E} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 0.1 & 1 & \cdot & \cdot & \cdot \\
\text{22 F} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 0.1 & 0.1 & \cdot & \cdot & \cdot \\
\text{23 V} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 0.6 & 0.6 \\
\text{24 W1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{25 W2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\end{array}
$$

- C holds 10% of itself, so B's 90% is the whole of the outstanding interest: $(\mathbf{Y})_{4,5}=1$, and the treasury shares remain on the diagonal as $(\mathbf{Y})_{5,5}=0.1$.
- F holds 10% of its parent E, so D's 90% is the whole of the outstanding interest in E: $(\mathbf{Y})_{20,21}=1$, and the circular holding appears on the diagonal as $(\mathbf{Y})_{21,21}=(\mathbf{Y})_{22,22}=0.1$. No separate rule is needed: $f$ treats it like treasury shares.
- JS1 holds 6% of S, so the UPE holds $0.25+0.5\times0.06=0.28$ of S and B holds 0.03. $\mathbf{Y}$ follows every path. The [group ownership graph](<Ownership Interest.md#group-ownership-graph>) used for Parent Entities and the IIR leaves out what a JV Group member holds outside its JV Group, so there B holds nothing of S.
- IE1 has two shareholders: $(\mathbf{Y})_{4,7}=0.4+1\times0.6=1$ for B, and $(\mathbf{Y})_{5,7}=0.6$ for C.

**Direct Controlling Interest matrix** $\mathbf{C}_0$

The solid arrows of the diagram. Input; see [Controlling Interest](<Ownership Interest.md#direct-controlling-matrix>).

$$
\scriptsize
\begin{array}{r|ccccccccccccccccccccccccc}
 & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 & 13 & 14 & 15 & 16 & 17 & 18 & 19 & 20 & 21 & 22 & 23 & 24 & 25 \\ \hline
\text{1 UPE} & \cdot & 1 & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot \\
\text{2 EE} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{3 A} & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{4 B} & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{5 C} & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{6 PE} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{7 IE1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{8 ST} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{9 JV} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{10 JS1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{11 JS2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{12 P1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{13 P2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{14 P3} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{15 IE2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{16 S} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{17 IE3} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{18 L1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{19 L2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{20 D} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot \\
\text{21 E} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot \\
\text{22 F} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{23 V} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 1 \\
\text{24 W1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{25 W2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\end{array}
$$

**Direct and indirect Controlling Interest matrix** $\mathbf{C}=f(\mathbf{C}_0)$

This is the [closure of Controlling Interests](<Ownership Interest.md#closure>). $(\mathbf{C})_{ij}$ is 1 when Entity $i$ controls Entity $j$ directly or through a chain of controlled Entities.

$$
\scriptsize
\begin{array}{r|ccccccccccccccccccccccccc}
 & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 & 13 & 14 & 15 & 16 & 17 & 18 & 19 & 20 & 21 & 22 & 23 & 24 & 25 \\ \hline
\text{1 UPE} & \cdot & 1 & 1 & 1 & 1 & 1 & 1 & 1 & \cdot & \cdot & \cdot & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 \\
\text{2 EE} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{3 A} & \cdot & \cdot & \cdot & 1 & 1 & 1 & 1 & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 1 & 1 & 1 & 1 & \cdot & \cdot & \cdot \\
\text{4 B} & \cdot & \cdot & \cdot & \cdot & 1 & 1 & 1 & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{5 C} & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{6 PE} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{7 IE1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{8 ST} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{9 JV} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{10 JS1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{11 JS2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{12 P1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 1 & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{13 P2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{14 P3} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{15 IE2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{16 S} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{17 IE3} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{18 L1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{19 L2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{20 D} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 1 & \cdot & \cdot & \cdot \\
\text{21 E} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & \cdot & \cdot & \cdot \\
\text{22 F} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{23 V} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & 1 & 1 \\
\text{24 W1} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\text{25 W2} & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot \\
\end{array}
$$

# Entities

One row per Entity. *Given* is input; every other column is derived from the matrices above.

- **$\mathbf{upe\text{-}ownership}$** is the share held by the UPE, directly and indirectly: row 1 of $\mathbf{Y}$. See [Subgroups](<Subgroups.md#jv-groups>).
- **JV / MOCE** is the result of [Subgroups](<Subgroups.md>).
- **Parent** is the kind of Parent Entity, from [Taxing Rights](<Taxing Rights.md#identification-of-parent-entities>).
- **$\mathbf{group\text{-}id}$**, **TCSH Group**, and **ETR Calculation Group** come from [Group](Group.md). Entities with the same group number are aggregated together: once for the safe harbour test and once for the effective tax rate.

| $i$ | Entity | Jurisdiction | Given | $\mathbf{upe\text{-}ownership}$ | JV / MOCE | Parent | $\mathbf{group\text{-}id}$ | TCSH Group | ETR Calculation Group |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | UPE | US | CE, UPE | – | – | UPE | 0 | 1 | 1 |
| 2 | EE | US | Excluded Entity | 1 | – | – | 0 | – | – |
| 3 | A | XN | CE | 1 | – | IPE | 0 | 2 | 2 |
| 4 | B | XQ | CE | 1 | – | IPE | 0 | 3 | 3 |
| 5 | C | XR | CE | 1 | – | IPE | 0 | 4 | 4 |
| 6 | PE | XQ | CE, PE | 1 | – | – | 0 | 3 | 3 |
| 7 | IE1 | XL | CE, Investment Entity | 1 | – | – | 0 | – | 5 |
| 8 | ST | – | CE, Flow-through Entity, Stateless | 1 | – | – | 8 | – | 6 |
| 9 | JV | XL | Equity method | 0.5 | JV | – | 9 | 5 | 7 |
| 10 | JS1 | XL | – | 0.5 | JV Subsidiary | – | 9 | 5 | 7 |
| 11 | JS2 | XL | – | 0.15 | JV Subsidiary, Single MOCE | – | 11 | 5 | 8 |
| 12 | P1 | XN | CE | 0.3 | MOPE | POPE | 12 | 2 | 9 |
| 13 | P2 | XR | CE | 0.24 | MOS | POPE | 12 | 4 | 10 |
| 14 | P3 | XR | CE | 0.24 | MOS | POPE | 12 | 4 | 10 |
| 15 | IE2 | XL | CE, Investment Entity | 0.24 | MOS | – | 12 | – | 11 |
| 16 | S | XD | CE | 0.28 | Single MOCE | – | 16 | 6 | 12 |
| 17 | IE3 | XL | CE, Investment Entity | 0.2 | Single MOCE | – | 0 | – | 5 |
| 18 | L1 | XM | CE | 1 | – | – | 0 | 7 | 13 |
| 19 | L2 | XM | CE | 1 | – | – | 0 | 7 | 13 |
| 20 | D | XK | CE | 1 | – | IPE | 0 | 8 | 14 |
| 21 | E | XQ | CE | 1 | – | IPE | 0 | 3 | 3 |
| 22 | F | XK | CE | 1 | – | IPE | 0 | 8 | 14 |
| 23 | V | XR | CE | 0.79 | – | POPE | 0 | 4 | 4 |
| 24 | W1 | XL | CE | 0.474 | – | – | 0 | 9 | 15 |
| 25 | W2 | XL | CE | 0.484 | – | – | 0 | 9 | 15 |

- JS2 is a MOCE through $\mathbf{ref\text{-}ownership}=0.3$, the share held by its reference owner, the JV, not through $\mathbf{upe\text{-}ownership}$.
- $\mathbf{external}$, the share of a parent's profits held outside the group, is 0 for A, B, C, D, E, and F, 0.7 for P1, 0.76 for P2 and P3, and 0.21 for V. Above 0.2 a parent is a POPE.
- JV, JS1, and JS2 form one TCSH Group but two ETR Calculation Groups, because only the latter distinguishes MOCEs.
- P1 is tested with A, and P2 and P3 with C, for TCSH; for the ETR they are separated by $\mathbf{group\text{-}id}=12$.
- IE2 shares $\mathbf{group\text{-}id}=12$ with its Minority-Owned Subgroup but forms its own ETR Calculation Group through $\operatorname{eq}(\mathbf{ie})$.
- IE3 is a Single MOCE, yet joins IE1 in the Investment Entity group of XL.
- The [MNE Group's Allocable Share](<Ownership Interest.md#mne-groups-allocable-share>) $\boldsymbol{\alpha}$ is the UPE's interest for the Investment Entities, 1 for IE1, 0.24 for IE2 and 0.1 for IE3, and 1 for every other Entity. The UPE holds 20% of IE3, and half of that interest is under an Article 7.5 election ($(\mathbf{R}^{7.4})_{1,17}=0.5$): the UPE takes that half of its share into its own income, and only the other half stays with IE3.

# IIR Payability

Which Parent Entity may be charged the Top-up Tax of which Entity, from [Taxing Rights](<Taxing Rights.md#iir-payability>). A Parent Entity is payable for an Entity in which it holds an interest if its jurisdiction has an IIR and no Parent Entity above it takes priority.

| Parent | Type | Payable for | Not payable for |
| --- | --- | --- | --- |
| UPE | UPE | – | All: US has no IIR. |
| A | IPE | A itself, B, C, PE, IE1, ST, JV, JS1, JS2, L1, L2, D, E, F | – |
| B | IPE | C, PE, IE1, ST, JV, JS1, JS2, L1, L2 | – |
| C | IPE | – | PE, IE1: displaced by B, an upper IPE with a Qualified IIR. |
| D | IPE | E | F: same jurisdiction, and XK has no domestic IIR. |
| E | IPE | F | – |
| F | IPE | – | E: displaced by D, an upper IPE with a Qualified IIR. |
| P1 | POPE | P1 itself, P2, P3, IE2 | – |
| P2 | POPE | IE2 | P3: same jurisdiction, and XR has no domestic IIR. |
| P3 | POPE | – | IE2: displaced by P2, a wholly-owning upper POPE with a Qualified IIR. |
| V | POPE | W1, W2 | – |

- A does not displace B, because the IIR of XN is not qualified. Both are payable, and the overlap is resolved by the offset in [IIR](IIR.md).
- B is payable for PE in its own jurisdiction, because XQ applies its IIR domestically.
- P1 does not displace P2, because it holds only 80% of P2.
- B is payable for the JV Group and for the Stateless Entity ST.
- D does not displace E for F. D controls E and is under a Qualified IIR, but that IIR does not apply to F, which is in D's own jurisdiction. A Parent Entity is required to apply a Qualified IIR (Article 2.1.3) for an Entity only if it is charged for that Entity, so E pays for F. The same holds between a UPE and an Intermediate Parent Entity below it.
- F is a Parent Entity of E through its 10%. D controls F and is charged for E under a Qualified IIR, so F is displaced.
- A and B are not payable for S. They reach it only through JS1, and an interest held by a JV Group member counts only within its JV Group.
- A and P1 pay their own Top-up Tax (the diagonal of $\mathbf{Payable}$): XN allows it, and no Parent Entity that covers them is a candidate for them under a Qualified IIR. The UPE controls A but has no IIR.

Aggregated to jurisdictions, $\mathbf{Iir\text{-}taxing\text{-}rights}$ is:

| Collecting jurisdiction | Over Entities in |
| --- | --- |
| XN | XN, XQ, XR, XL, XM, XK |
| XQ | XQ, XR, XL, XM, XK |
| XR | XL |
| XK | XQ |

# Entities without an IIR-payable Parent

No IIR collects the Top-up Tax of these Entities. It falls to the QDMTT of the Entity's own jurisdiction where there is one, and otherwise to the UTPR.

| Entity | Jurisdiction | Taxing right |
| --- | --- | --- |
| S | XD | QDMTT of XD |
| UPE | US | UTPR, switched off by the Transitional UTPR Safe Harbour of the UPE jurisdiction |
| IE3 | XL | UTPR |

XQ is the only UTPR jurisdiction and has CEs other than Investment Entities (B, PE, and E). XQ also applies its QDMTT to B, PE, and E.

# Top-up Tax without Net GloBE Income

L1 and L2 form the group of XM. The amounts are those of [check.py](../GIR-Model/Link/check.py), after the Commentary on Article 5.4.3 ¶70.

| Entity | GloBE Income or Loss | Adjusted Covered Taxes | Expected, at 15% | $\mathbf{key\text{-}4.1.5}$ | $\mathbf{tt\text{-}entt}$ | $\mathbf{iir\text{-}income}$ |
| --- | --- | --- | --- | --- | --- | --- |
| L1 | −100 | −15 | −15 | 0 | 0 | 0 |
| L2 | −100 | −18 | −15 | 3 | 3 | 20 |
| XM | −200 | −33 | −30 | | 3 | |

- The group has no Net GloBE Income, and its Adjusted Covered Taxes are 3 below the expected amount: Additional Current Top-up Tax of 3 under Article 4.1.5, from [Top-up Tax Calculation](<Top-up Tax Calculation.md>).
- All of it is allocated to L2, the Entity whose own Adjusted Covered Taxes are below its expected amount.
- For the IIR, the GloBE Income of L2 is $3/0.15=20$ (Article 5.4.3). B is payable under a Qualified IIR, holds all of L2, and is allocated 3. A is payable too, but its interest runs through B and is offset.

# IIR and UTPR Allocation

The Top-up Tax of each Entity, what Parent Entities pay of it under the IIR, and what is left to the UTPR, from [IIR](IIR.md) and [UTPR](UTPR.md). The amounts are those of [check.py](../GIR-Model/Link/check.py). $\mathbf{Charged}$ is the share paid under a Qualified IIR, and $\mathbf{Residual}$ the UPE's interest that reaches the Entity without passing through a Parent Entity paying under one.

| Entity | $\mathbf{tt\text{-}entt}$ | Paid under the IIR | by | $\mathbf{Charged}$ | $\mathbf{Residual}$ | $\mathbf{utpr\text{-}ratio}$ | UTPR Top-up Tax |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 70 | 70 | A | 0 | 1 | 1 | 70 |
| C | 8 | 8 | B | 1 | 0 | 0 | 0 |
| IE1 | 45 | 45 | B | 1 | 0 | 0 | 0 |
| ST | 15 | 15 | B | 1 | 0 | 0 | 0 |
| JV | 40 | 20 | B | 0.5 | 0 | 0 | 0 |
| JS1 | 20 | 10 | B | 0.5 | 0 | 0 | 0 |
| P1 | 20 | 20 | P1 | 0 | 0.3 | 1 | 20 |
| P2 | 30 | 24 | P1 | 0 | 0.24 | 1 | 30 |
| P3 | 10 | 8 | P1 | 0 | 0.24 | 1 | 10 |
| IE2 | 3.6 | 15 | P2 | 1 / 0.24 | 0 | 0 | 0 |
| IE3 | 3 | 0 | – | 0 | 0.1 | 1 | 3 |
| L2 | 3 | 3 | B | 1 | 0 | 0 | 0 |
| F | 30 | 30 | E | 1 | 0 | 0 | 0 |
| W1 | 15 | 9 | V | 0.6 | 0 | 0 | 0 |
| W2 | 15 | 9 | V | 0.6 | 0.01 | 0.4 | 6 |

The UTPR Top-up Tax is 139 in total, all of it allocated to XQ, the only UTPR jurisdiction.

- **The UTPR is switched, then measured.** It applies to an Entity only where $\mathbf{Residual}>0$ (Article 2.5.2), and then to the whole Top-up Tax less the share charged under a Qualified IIR, $1-\mathbf{Charged}$ (Article 2.5.3). The switch looks at the UPE's interest, the measure at the whole Top-up Tax.
- **W1 and W2 show the cliff between the two.** V, a POPE under a Qualified IIR, holds 60% of each and pays 9 of 15. All of the UPE's 47.4% of W1 runs through V, so the UTPR Top-up Tax of W1 is zero and the 40% held by other owners is taxed by no one. The UPE also holds 1% of W2 directly. That 1% switches the UTPR on, and it then takes $1-0.6=40\%$ of the Top-up Tax of W2, 6, not 1%.
- **An IIR that is not qualified reduces nothing.** A and P1 pay under the IIR of XN: 70 and 20 for themselves, 24 for P2 and 8 for P3. None of it counts as $\mathbf{Charged}$, so the UTPR still takes the whole Top-up Tax of A, P1, P2 and P3.
- **A Parent Entity's share below 100% does not by itself leave anything to the UTPR.** B pays half of the Top-up Tax of JV and JS1. The other half belongs to the other owners of the JV, and all of the UPE's interest runs through B.
- **The Top-up Tax of an Investment Entity is calculated on the MNE Group's share, and the Inclusion Ratio is grossed up to match.** IE2 has 3.6 on $\boldsymbol{\alpha}=0.24$ of its income. P2 holds all of it, so its adjusted ratio is $1/0.24$ and it pays 15, the tax on the whole income. IE3 has 3 on $\boldsymbol{\alpha}=0.1$ of its income, has no payable Parent Entity, and the UTPR takes the 3.

# Coverage

Each case the documents distinguish, the Entity that shows it, and what it shows.

| Case | Where | What it shows |
| --- | --- | --- |
| UPE in a jurisdiction without an IIR | UPE | The UPE is payable for nothing. The IIR moves down to the Parent Entities below it, and what none of them charges under a Qualified IIR is left to the UTPR. |
| IPE with a non-qualified IIR, payable without displacing | A | An IIR that is not qualified neither displaces nor offsets. B stays payable below A, B's Qualified IIR offsets A to zero, and what A pays for itself does not reduce the UTPR. |
| IPE with a Qualified IIR, payable and displacing | B | The highest Parent Entity under a Qualified IIR collects for every Entity below it and displaces the IPEs it controls. |
| IPE displaced under the top-down rule | C | One IPE pays per chain of control (Article 2.1.3). C pays nothing for PE and IE1 and reports the exception. |
| IPE below an upper IPE whose Qualified IIR does not reach the Entity, payable | E for F, below D | The top-down rule is decided for each low-taxed Entity. D is not charged for F, so it does not displace E for F. |
| POPE, payable | P1, V | A POPE pays its own share whatever the Parent Entities above it do (Article 2.1.4). |
| POPE under a non-wholly-owning upper POPE, payable | P2 | Only whole ownership displaces a POPE (Article 2.1.5). P1 holds 80% of P2, so both are payable for IE2, and P2's Qualified IIR offsets P1 to zero. |
| POPE displaced by a wholly-owning upper POPE | P3 | P2 holds all of P3 and is charged for IE2 under a Qualified IIR, so P3 pays nothing and reports the exception. |
| Domestic IIR applied / not applied | B → PE / P2 → P3 | Whether a Parent Entity is payable for an Entity in its own jurisdiction is a choice of that jurisdiction. |
| Parent Entity paying its own Top-up Tax | A (IPE), P1 (POPE) | The diagonal of $\mathbf{Payable}$: a domestic IIR may reach the Parent Entity itself, with an Inclusion Ratio of 1. |
| Two shareholders within the group | IE1 (B 40%, C 60%) | Ownership paths add up: B holds 40% directly and 60% through C, 100% in all. |
| Circular ownership | F → E (10%) | A subsidiary holding its parent grosses up the parent's other holders, exactly as treasury shares do. D holds all of E, and F becomes a Parent Entity of E, displaced by D. |
| Treasury shares | C (10%) | Treasury shares gross up the other holders: B's 90% is the whole of the outstanding interest, and B pays all of C's Top-up Tax. |
| Excluded Entity on an ownership path | EE → S | An interest held through an Excluded Entity is still the UPE's: S is held 25% by the UPE and is a MOCE. |
| Permanent Establishment | PE | A PE is an Entity of its own, located apart from its Main Entity C and grouped with the Entities of XQ. |
| Investment Entity | IE1 | Investment Entities form an ETR Calculation Group of their own within a jurisdiction. |
| Stateless Entity | ST | A Stateless Entity is a group by itself and is still within the IIR of its Parent Entity. |
| JV, JV Subsidiary | JV, JS1 | A JV Group is calculated as a separate group, and a Parent Entity pays for its members according to its interest. |
| JV Group member holding an interest in a CE | JS1 → S (6%) | The interest counts for the 30% test of S, which follows every path, but not for the IIR: A and B are not Parent Entities of S through the JV Group. |
| MOCE below a JV | JS2 | Inside a JV Group the 30% test is measured from the JV, not from the UPE. |
| MOPE, MOS | P1; P2, P3 | A Minority-Owned Subgroup is separated from the other Entities of each jurisdiction for the ETR, but not for the TCSH. |
| Investment Entity inside a Minority-Owned Subgroup | IE2 | Both separations apply at once, and $\boldsymbol{\alpha}$ scales its income to the MNE Group's share. |
| Single MOCE | S | A MOCE outside every subgroup is calculated alone. The QDMTT of XD takes its Top-up Tax. |
| Single MOCE that is an Investment Entity | IE3 | Article 5.6.2 does not apply to an Investment Entity, so IE3 joins IE1 in the Investment Entity group of XL. |
| Article 7.5 election | UPE → IE3 (half of 20%) | $\mathbf{R}^{7.4}$ takes the elected part of an interest out of Article 7.4, and $\boldsymbol{\alpha}$ falls from 0.2 to 0.1. |
| UTPR safe harbour of the UPE jurisdiction | UPE, EE | The Top-up Tax of the Entities located in the US is left out of the UTPR, whatever its amount. |
| QDMTT, UTPR | S; UPE, IE3 | Where no Parent Entity is payable, the Top-up Tax falls to the QDMTT of the Entity's jurisdiction or to the UTPR. |
| UTPR switched on by a direct interest of the UPE | W1, W2, below V | Articles 2.5.2 and 2.5.3 test different things: 1% held outside a Qualified IIR exposes 40% of the Top-up Tax. See [IIR and UTPR Allocation](#iir-and-utpr-allocation). |
| Non-qualified IIR and the UTPR | A, P1, P2, P3 | Tax paid under an IIR that is not qualified does not reduce the UTPR Top-up Tax. |
| Top-up Tax without Net GloBE Income (Articles 4.1.5 and 5.4.3) | L1, L2 | The Additional Current Top-up Tax goes to the Entity that caused the shortfall, and its GloBE Income for the IIR is that tax divided by the Minimum Rate. |

Not covered: a [Multi-Parented MNE Group](<Multi-Parented MNE Groups.md>), a UPE paying its own Top-up Tax, an equity-method Entity below 50%, $\mathbf{jv\text{-}excluded}$, a Minority-Owned Subgroup below a JV, an election under Article 7.6, a JV Subsidiary that is an Investment Entity, the initial phase of international activity (Article 9.3), a Stateless Flow-through Entity with Employees or Tangible Assets, more than one UTPR jurisdiction, and changes within the Fiscal Year.
