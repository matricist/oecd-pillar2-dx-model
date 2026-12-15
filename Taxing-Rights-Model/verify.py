"""Random test of the Taxing Rights Model.

Usage: python verify.py [groups] [seed]     (needs numpy)

Builds random groups (a UPE, CEs, Excluded Entities, Investment Entities, equity-method Entities with the Entities
they control, circular holdings, and jurisdictions with random IIR legislation), evaluates the formulas of
Ownership Interest, Group Structure, Group, Taxing Rights, IIR and UTPR as the documents state them, and checks identities that
must hold for every group. It prints how often each kind of structure occurred and every identity that failed.

It then evaluates the same formulas on the examples the OECD has published for these rules (the illustrative
examples to the Model Rules and the examples in the Commentary) and compares each result the source states with
the result of the model. Published Examples.md lists them.
"""
import sys
from types import SimpleNamespace

import numpy as np

GROUPS = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
EPS = 1e-9


def u(A):                                    # Ownership Interest: unit-diagonal function
    return A - np.diag(np.diag(A)) + np.eye(len(A))


def f(X):                                    # Ownership Interest: direct method
    L = np.linalg.inv(np.eye(len(X)) - X)
    return (L - np.eye(len(X))) / np.diag(L)[:, None]


def a(X, S):                                 # Ownership Interest: absorbing Parent Entities, column by column
    return np.stack([f(X * (1 - S[:, j])[None, :])[:, j] for j in range(len(X))], axis=1)


def limit(step, state):                      # iterate to a fixed point
    for _ in range(20000):
        new = step(state)
        if max(np.abs(a - b).max() for a, b in zip(new, state)) < 1e-13:
            return new
        state = new
    return state


bp = lambda A, B: (A.astype(int) @ B.astype(int)) > 0          # Boolean matrix product
dag = lambda v: np.where(v > EPS, 1 / np.where(v > EPS, v, 1), 0.0)
seen, failed = {}, {}


def count(key, hit):
    seen[key] = seen.get(key, 0) + int(bool(hit))


def check(key, ok):
    if not ok:
        failed[key] = failed.get(key, 0) + 1


def model(X0, C0, upe, ce, ee, ie, eqt, jur, iirJ, qJ, domJ, selfJ, stateless=None):
    """The formulas of the documents for one group; checks the identities and returns every result.

    A Stateless Entity is located nowhere: its row of Entt-jur is all False, so it has no IIR status and
    Diff-jur is True between it and every Entity."""
    n = len(X0)
    I, one = np.eye(n, dtype=bool), np.ones(n)
    stateless = np.zeros(n, bool) if stateless is None else stateless
    located = ~stateless
    iir, qiir, dom, slf = iirJ[jur] & located, qJ[jur] & located, domJ[jur] & located, selfJ[jur] & located
    Diff = (jur[:, None] != jur[None, :]) | stateless[:, None] | stateless[None, :]

    # ---- Ownership Interest
    Y, C = f(X0), f(C0) > .5
    Z = limit(lambda s: (u(s[0]) @ X0,), (X0,))[0]
    check("direct method = iterative method", np.allclose(Z, Y, atol=1e-7))
    check("0 <= Y <= 1", (Y > -EPS).all() and (Y < 1 + EPS).all())

    # ---- Subgroups
    top = lambda c, S: c & ~bp((C & S).T, c[:, None])[:, 0]
    sub = lambda c, e, S: (np.diag(top(c, S)) @ (I | C) @ np.diag(e)).astype(bool) & S
    ALL = np.ones((n, n), bool)
    jvc = eqt & (Y.T @ upe >= .5 - EPS)
    J, jv = sub(jvc, one.astype(bool), ALL), top(jvc, ALL)
    jvsub = (J.sum(0) > 0) & ~jv
    jvmember = jv | jvsub
    check("an Entity is in at most one JV Group", (J.sum(0) <= 1).all())
    check("JV Group members are not CEs", not (jvmember & ce).any())
    jv_id = J.T.astype(int) @ np.arange(1, n + 1)
    in_scope = ce | jvmember
    S = (jv_id[:, None] == jv_id[None, :]) & in_scope[:, None] & in_scope[None, :]
    Ref = np.outer(upe, ce & ~upe) + J @ np.diag(jvsub)
    mocec = (Ref.sum(0) > 0) & ((Ref * Y).T @ one <= .3 + EPS)
    Sub = sub(mocec, mocec, S)
    size = Sub.sum(1)
    mope = size >= 2
    Mosg = Sub & mope[:, None]
    mos = (Mosg.sum(0) > 0) & ~mope
    check("an Entity is in at most one Minority-Owned Subgroup", (Sub.sum(0) <= 1).all())
    check("every MOCE is in exactly one row of Sub", (Sub.sum(0)[mocec] == 1).all() and not Sub[:, ~mocec].any())

    # ---- Group and Profit Ownership Graph, MNE Group's Allocable Share
    member = ce | ee | jv | jvsub
    Keep = (~jvmember)[:, None] | bp(J.T, J)
    m = lambda A: member[:, None] * (A * Keep) * member[None, :]
    X = m(X0)
    Yg = f(X)
    check("the group graph holds no more than the whole graph", (Yg <= Y + EPS).all())
    out = ~jvmember & member                                     # removing JV Group members leaves CE-to-CE interests unchanged
    Ycut = f(out[:, None] * X0 * out[None, :])
    check("no interest between CEs runs through a JV Group", np.allclose(Yg[np.ix_(ce, ce)], Ycut[np.ix_(ce, ce)], atol=1e-9))
    ie_adj = ie & ((ce & ~upe) | jvsub)
    alpha = 1 - ie_adj + ie_adj * ((Ref * Yg).T @ one)
    check("0 <= alpha <= 1", (alpha > -EPS).all() and (alpha < 1 + EPS).all())

    # ---- Taxing Rights
    Own = (Yg > EPS) & ~I
    parent = ce & bp(Own, ce[:, None])[:, 0] & ~(upe | ie | ee | jv | jvsub)
    external = 1 - f(ce[:, None] * X0 * ce[None, :]).T @ upe
    pope = parent & (external > .2 + EPS)
    ipe = parent & ~pope
    payer, target, ui = upe | ipe | pope, ce | jv | jvsub, upe | ipe
    Cand = ((payer & iir)[:, None] & (Diff | dom[:, None]) & target[None, :] & Own) | np.diag(payer & slf)
    Cover = (ui[:, None] & C & ui[None, :]) | (pope[:, None] & (np.abs(Yg - 1) < EPS) & ~I & pope[None, :])
    Charge = qiir[:, None] & Cand
    Gap = bp((upe[:, None] & Own).T, ~Charge)
    by_other, by_upe = (~upe)[:, None] & Cover, upe[:, None] & Cover
    Payable = Cand & ~bp(by_other.T, Charge) & ~(bp(by_upe.T, Charge) & ~Gap)
    if upe.sum() == 1:
        check("with one UPE, Payable is the plain formula", (Payable == (Cand & ~bp(Cover.T, Charge))).all())
    P = Cand
    for _ in range(100):                                         # displacement by the Parent Entities that remain payable
        P, old = Cand & ~bp(by_other.T, qiir[:, None] & P) & ~(bp(by_upe.T, qiir[:, None] & P) & ~Gap), P
        if (P == old).all():
            break
    check("one pass of displacement is its fixed point", (P == Payable).all())
    check("only Parent Entities are payable", not Payable[~payer].any())
    check("nobody is payable for an Excluded Entity", not Payable[:, ee].any())

    # ---- IIR
    Q = qiir[:, None] & Payable
    H = a(X, Q.astype(float))
    NetQ, Net, Gross = u(H) * Q, u(H) * Payable, u(Yg) * Payable
    check("0 <= Net <= Gross", (NetQ > -EPS).all() and (Net <= Gross + EPS).all())
    col = NetQ.sum(0)
    check("Qualified IIRs charge at most 100% of an Entity", (col <= 1 + EPS).all())
    paid = limit(lambda s: (s[0] + (X @ s[1]) * Q, (X @ s[1]) * (1 - Q)), (I * Q, I * (1 - Q)))[0]
    check("h = the iterative reading", np.allclose(paid, NetQ, atol=1e-7))
    check("no Qualified IIR: H is the group graph", all(np.allclose(H[:, j], Yg[:, j], atol=1e-9) for j in range(n) if not Q[:, j].any()))
    Charged = NetQ * dag(alpha)[None, :]

    # ---- UTPR
    r = (upe[:, None] * (u(H) * (1 - Q))).sum(0)
    base = (~jvmember) + jvmember * (dag(alpha) * (Yg.T @ upe))
    ratio = (r > EPS) * np.maximum(base - Charged.sum(0), 0)
    plain = (alpha > 1 - EPS) & ~jvmember
    check("0 <= utpr-ratio <= 1 for a CE", (ratio[plain] > -EPS).all() and (ratio[plain] < 1 + EPS).all())
    check("Qualified IIRs and the UTPR take at most 100% of a CE", (Charged.sum(0) + ratio <= 1 + EPS)[plain].all())
    check("a UPE interest left uncharged switches the UTPR on", ((r > EPS) <= ((ratio > EPS) | (Charged.sum(0) >= base - EPS))).all())

    return SimpleNamespace(**locals())


def utpr_percentage(qutpr, zero, data):
    """UTPR: allocation to jurisdictions (Article 2.6); data has one row per jurisdiction: Employees, Tangible Assets."""
    avail = qutpr & ~zero
    utpr_jur = avail | (qutpr & (avail.sum() == 0))
    d = utpr_jur[:, None] * data
    return d @ (dag(d.sum(0)) * .5)


def group(entities, own, ctl, impl):
    """A group from a description. entities: name -> (jurisdiction, flags); impl: jurisdiction -> 'iir q dom self'."""
    names = list(entities)
    ix = {nm: i for i, nm in enumerate(names)}
    n = len(names)
    X0, C0 = np.zeros((n, n)), np.zeros((n, n))
    for a_, b_, r_ in own:
        X0[ix[a_], ix[b_]] = r_
    for a_, b_ in ctl:
        C0[ix[a_], ix[b_]] = 1
    jurs = sorted({j for j, _ in entities.values()})
    flag = lambda key: np.array([key in entities[nm][1].split() for nm in names])
    law = lambda key: np.array([key in impl.get(j, "").split() for j in jurs])
    eqt, below = flag("eqt"), flag("jvsub")
    R = model(X0, C0, flag("upe"), ~eqt & ~below & ~flag("ee"), flag("ee"), flag("ie"), eqt,
              np.array([jurs.index(entities[nm][0]) for nm in names]), law("iir"), law("q"), law("dom"), law("self"))
    R.ix = ix
    return R


CASES = []


def case(source, shows, R, expect, known=None):
    """Compare model results with the results the source states. expect: (label, model value, stated value).
    known: the reason, where the model is known to read the rules differently from the source."""
    rows = [(label, float(got), float(want), abs(float(got) - float(want)) < 1e-9) for label, got, want in expect(R, R.ix)]
    CASES.append((source, shows, rows, known))


Q_ = "iir q"
# ---- OECD, GloBE Model Rules: Examples (illustrative examples)
R = group({"A": ("A", "upe"), "B1": ("B", ""), "B2": ("B", ""), "C": ("C", "")},
          [("A", "B1", 1), ("A", "B2", 1), ("B1", "C", .5), ("B2", "C", .5)], [("A", "B1"), ("A", "B2"), ("A", "C")], {"B": Q_})
case("Example 2.1.3-1", "Two IPEs side by side each pay their half", R, lambda R, i: [
    ("B Co 1 share of C Co", R.Net[i["B1"], i["C"]], .5), ("B Co 2 share of C Co", R.Net[i["B2"], i["C"]], .5)])

R = group({"A": ("A", "upe"), "B1": ("B", ""), "B2": ("B", ""), "C": ("C", "")},
          [("A", "B1", 1), ("A", "B2", .8), ("B1", "B2", .2), ("B1", "C", .1), ("B2", "C", .9)],
          [("A", "B1"), ("A", "B2"), ("B2", "C")], {"B": Q_})
case("Example 2.1.3-2", "An IPE that does not control the other is offset, not displaced", R, lambda R, i: [
    ("B Co 2 share of C Co", R.Net[i["B2"], i["C"]], .9), ("B Co 1 share before offset", R.Gross[i["B1"], i["C"]], .28),
    ("B Co 1 share after offset", R.Net[i["B1"], i["C"]], .1)])

R = group({"A": ("A", "upe"), "B": ("B", ""), "C": ("C", ""), "D": ("D", "")},
          [("A", "B", .6), ("B", "C", 1), ("C", "D", 1)], [("A", "B"), ("B", "C"), ("C", "D")], {"A": Q_, "B": Q_, "C": Q_})
case("Example 2.1.5-1", "A POPE wholly owned by a POPE is displaced; the UPE is offset to zero", R, lambda R, i: [
    ("B Co is a POPE", R.pope[i["B"]], 1), ("C Co is a POPE", R.pope[i["C"]], 1),
    ("B Co share of D Co", R.Net[i["B"], i["D"]], 1), ("C Co payable for D Co", R.Payable[i["C"], i["D"]], 0),
    ("A Co share of D Co after offset", R.Net[i["A"], i["D"]], 0)])

R = group({"A": ("A", "upe"), "B": ("B", ""), "C": ("C", ""), "D": ("D", "")},
          [("A", "B", .6), ("B", "C", .9), ("C", "D", 1)], [("A", "B"), ("B", "C"), ("C", "D")], {"A": Q_, "B": Q_, "C": Q_})
case("Example 2.1.5-2", "A POPE not wholly owned by the upper POPE pays; the upper POPE is offset", R, lambda R, i: [
    ("share of C Co held outside the group", 1 - R.Y[i["A"], i["C"]], .46),
    ("C Co share of D Co", R.Net[i["C"], i["D"]], 1), ("B Co payable for D Co", R.Payable[i["B"], i["D"]], 1),
    ("B Co share of D Co after offset", R.Net[i["B"], i["D"]], 0), ("A Co share of D Co after offset", R.Net[i["A"], i["D"]], 0)])

R = group({"A": ("A", "upe"), "B": ("B", ""), "C": ("C", ""), "D": ("D", "")},
          [("A", "B", .7), ("A", "C", .7), ("B", "C", .2), ("A", "D", 1)], [("A", "B"), ("A", "C"), ("A", "D")], {"A": Q_, "B": Q_, "C": Q_})
case("Example 2.2.3-1", "Inclusion Ratios with a POPE beside the UPE; Top-up Tax of 1,000 (C Co) and 500 (D Co)", R, lambda R, i: [
    ("B Co, C Co", 1000 * R.Net[i["B"], i["C"]], 200), ("A Co, C Co, before offset", 1000 * R.Gross[i["A"], i["C"]], 840),
    ("A Co, offset", 1000 * (R.Gross - R.Net)[i["A"], i["C"]], 140), ("A Co, C Co, after offset", 1000 * R.Net[i["A"], i["C"]], 700),
    ("A Co, D Co", 500 * R.Net[i["A"], i["D"]], 500)])

R = group({"A": ("A", "upe"), "B": ("B", ""), "C": ("C", "")}, [("A", "B", .6), ("B", "C", 1)], [("A", "B"), ("B", "C")], {"A": Q_, "B": Q_, "C": Q_})
case("Example 2.3.2-1", "Offset by a POPE; Top-up Tax of 10", R, lambda R, i: [
    ("B Co", 10 * R.Net[i["B"], i["C"]], 10), ("A Co before offset", 10 * R.Gross[i["A"], i["C"]], 6), ("A Co after offset", 10 * R.Net[i["A"], i["C"]], 0)])

R = group({"A": ("A", "upe"), "B": ("B", ""), "C": ("C", "")}, [("A", "B", .6), ("A", "C", .5), ("B", "C", .5)], [("A", "B"), ("A", "C")],
          {"A": Q_, "B": Q_, "C": Q_})
case("Example 2.3.2-2", "Offset of the indirect part only; Top-up Tax of 10", R, lambda R, i: [
    ("B Co", 10 * R.Net[i["B"], i["C"]], 5), ("A Co before offset", 10 * R.Gross[i["A"], i["C"]], 8), ("A Co after offset", 10 * R.Net[i["A"], i["C"]], 5)])

R = group({"A": ("A", "upe"), "B": ("B", ""), "C": ("C", ""), "D": ("D", "")},
          [("A", "B", 1), ("A", "C", .6), ("B", "C", .4), ("C", "D", 1)], [("A", "B"), ("A", "C"), ("C", "D")], {"B": Q_, "C": Q_})
case("Example 2.3.2-3", "Offset between IPEs; Top-up Tax of 10", R, lambda R, i: [
    ("B Co before offset", 10 * R.Gross[i["B"], i["D"]], 4), ("B Co after offset", 10 * R.Net[i["B"], i["D"]], 0), ("C Co", 10 * R.Net[i["C"], i["D"]], 10)])

R = group({"A": ("A", "upe"), "B": ("B", ""), "C": ("C", ""), "D": ("D", "")},
          [("A", "B", 1), ("A", "D", 1), ("A", "C", .55), ("B", "C", .4)], [("A", "B"), ("A", "D"), ("A", "C")], {"B": Q_, "D": Q_})
case("Example 2.5.3-1", "UTPR Top-up Tax Amount after a Qualified IIR; Top-up Tax of 100", R, lambda R, i: [
    ("B Co under the IIR", 100 * R.Net[i["B"], i["C"]], 40), ("UTPR Top-up Tax Amount", 100 * R.ratio[i["C"]], 60)])

eq_data = np.array([[10., 10.], [10., 10.]])                    # the example states equal UTPR Percentages for B and D
both = np.array([True, True])
case("Example 2.6.4-1", "UTPR Percentages with Articles 2.6.3 and 2.6.4; jurisdictions B and D", SimpleNamespace(ix={}), lambda R, i: [
    ("Year 1, B", utpr_percentage(both, np.array([False, False]), eq_data)[0], .5),
    ("Year 2, B (amount of Year 1 not collected)", utpr_percentage(both, np.array([True, False]), eq_data)[0], 0),
    ("Year 2, D", utpr_percentage(both, np.array([True, False]), eq_data)[1], 1),
    ("Year 3, B (neither has collected)", utpr_percentage(both, np.array([True, True]), eq_data)[0], .5)])

# ---- OECD, Consolidated Commentary (2026)
R = group({"UPE": ("A", "upe"), "P": ("B", ""), "L": ("C", "")}, [("UPE", "P", .6), ("P", "L", 1)], [("UPE", "P"), ("P", "L")], {"A": Q_, "B": Q_})
case("Commentary, Article 2.1 ¶8-9", "The POPE pays the whole Top-up Tax and the UPE is offset", R, lambda R, i: [
    ("UPE share before offset", R.Gross[i["UPE"], i["L"]], .6), ("POPE share", R.Net[i["P"], i["L"]], 1), ("UPE share after offset", R.Net[i["UPE"], i["L"]], 0)])

ents = {"Hold": ("A", "upe"), "B1": ("B", ""), "BSub": ("B", "")}
R = group(ents, [("Hold", "B1", 1), ("B1", "BSub", 1)], [("Hold", "B1"), ("B1", "BSub")], {"A": Q_, "B": "iir q dom self"})
case("Commentary, Article 2.1.6 ¶26, first case", "Under a domestic IIR the top-down rule still applies: only the UPE pays", R, lambda R, i: [
    ("Hold Co pays for B Co 1", R.Net[i["Hold"], i["B1"]], 1), ("Hold Co pays for B Sub 1", R.Net[i["Hold"], i["BSub"]], 1),
    ("B Co 1 payable for B Sub 1", R.Payable[i["B1"], i["BSub"]], 0), ("B Co 1 payable for itself", R.Payable[i["B1"], i["B1"]], 0)])
R = group(ents, [("Hold", "B1", 1), ("B1", "BSub", 1)], [("Hold", "B1"), ("B1", "BSub")], {"B": "iir q dom self"})
case("Commentary, Article 2.1.6 ¶26, second case", "Without an IIR above it, the Parent Entity pays for its subsidiary and for itself", R, lambda R, i: [
    ("B Co 1 pays for B Sub 1", R.Net[i["B1"], i["BSub"]], 1), ("B Co 1 pays for itself", R.Net[i["B1"], i["B1"]], 1)])

ents = {"Hold": ("A", "upe"), "JV": ("B", "eqt"), "Sub": ("C", "jvsub")}
R = group(ents, [("Hold", "JV", .5), ("JV", "Sub", .8)], [("JV", "Sub")], {"A": Q_})
case("Commentary, Article 6.4.1 ¶91", "Allocable Share of the Top-up Tax of a JV and a JV Subsidiary; 100 each", R, lambda R, i: [
    ("JV Co", 100 * R.Net[i["Hold"], i["JV"]], 50), ("Sub Co", 100 * R.Net[i["Hold"], i["Sub"]], 40)])
R = group(ents, [("Hold", "JV", .5), ("JV", "Sub", .8)], [("JV", "Sub")], {})
case("Commentary, Article 6.4.1 ¶93", "JV Group Top-up Tax under the UTPR; 100 each", R, lambda R, i: [
    ("JV Group Top-up Tax", 100 * (R.ratio[i["JV"]] + R.ratio[i["Sub"]]), 90)])

R = group({"UPE": ("A", "upe"), "IE": ("B", "ie")}, [("UPE", "IE", .9)], [("UPE", "IE")], {"A": Q_})
case("Commentary, Article 7.4.5 ¶86", "Inclusion Ratio of an Investment Entity held 90%", R, lambda R, i: [
    ("MNE Group's Allocable Share", R.alpha[i["IE"]], .9), ("adjusted Inclusion Ratio", R.Charged[i["UPE"], i["IE"]], 1)])

R = group({"UPE": ("A", "upe"), "A": ("B", ""), "A2": ("B", ""), "B": ("C", "")},
          [("UPE", "A", .3), ("A", "A2", 1), ("A", "B", .2), ("UPE", "B", .54)], [("UPE", "A"), ("A", "A2"), ("A", "B")], {})
case("Commentary, Article 5.6 ¶102", "An Entity controlled by a MOPE but held 60% by the UPE is not in the subgroup", R, lambda R, i: [
    ("UPE interest in B Co", R.Y[i["UPE"], i["B"]], .6), ("A Co is a MOPE", R.mope[i["A"]], 1),
    ("B Co is a MOCE", R.mocec[i["B"]], 0), ("B Co is in the subgroup", R.Mosg[:, i["B"]].any(), 0)])

ents = {"UPE1": ("A", "upe"), "UPE2": ("B", "upe"), "Sub": ("C", ""), "L": ("D", "")}
R = group(ents, [("UPE1", "Sub", .6), ("UPE2", "Sub", .4), ("Sub", "L", 1)], [("UPE1", "Sub"), ("Sub", "L")], {"A": Q_, "B": Q_, "C": Q_})
case("Commentary, Article 6.5 ¶106", "Multi-Parented MNE Group: Sub Co is not a POPE, and the two UPEs pay 60% and 40%", R, lambda R, i: [
    ("Sub Co is a POPE", R.pope[i["Sub"]], 0), ("UPE 1 share", R.Net[i["UPE1"], i["L"]], .6), ("UPE 2 share", R.Net[i["UPE2"], i["L"]], .4)])
R = group(ents, [("UPE1", "Sub", .6), ("UPE2", "Sub", .4), ("Sub", "L", 1)], [("UPE1", "Sub"), ("Sub", "L")], {"A": Q_, "C": Q_})
case("Commentary, Article 6.5 ¶107", "Multi-Parented MNE Group, one UPE without a Qualified IIR: the IPE below both pays", R, lambda R, i: [
    ("Sub Co share", R.Net[i["Sub"], i["L"]], 1), ("UPE 1 share after offset", R.Net[i["UPE1"], i["L"]], 0)])

done = 0
while done < GROUPS:
    n = int(rng.integers(4, 11))
    # ---- structure: Entity 0 is the UPE; an equity-method Entity has no controller
    eqt, ee, ie = np.zeros(n, bool), np.zeros(n, bool), np.zeros(n, bool)
    below_eqt = np.zeros(n, bool)
    C0, X0 = np.zeros((n, n)), np.zeros((n, n))
    second = rng.random() < .25                                  # a Multi-Parented MNE Group: Entity 1 is a second UPE
    for k in range(1 + second, n):
        if rng.random() < .15:
            eqt[k] = True
            owners = [i for i in range(k) if not eqt[i] and not below_eqt[i] and not ee[i]]
            X0[rng.choice(owners), k] = rng.choice([.5, .5, .6, .4])
            continue
        p = int(rng.integers(0, k))
        C0[p, k], X0[p, k] = 1, rng.choice([1, 1, .9, .8, .6, .51, .25])
        below_eqt[k] = eqt[p] or below_eqt[p]
        if not below_eqt[k] and not ee[p]:
            ee[k], ie[k] = rng.random() < .08, rng.random() < .12
        ie[k] = ie[k] and not ee[k]
        if below_eqt[k]:
            ie[k] = rng.random() < .1
    for _ in range(int(rng.integers(0, 4))):                     # extra holdings, cycles included
        i0, j0 = rng.integers(0, n, 2)
        if j0 != 0 and not (second and j0 == 1):
            X0[i0, j0] += rng.choice([.05, .1, .2])
    X0 = X0 / np.maximum(1, X0.sum(0) / .999)[None, :]
    if abs(np.linalg.det(np.eye(n) - X0)) < 1e-9:
        continue
    upe = (np.arange(n) == 0) | (second & (np.arange(n) == 1))
    ce = ~eqt & ~below_eqt & ~ee
    M = 4
    jur = rng.integers(0, M, n)
    iirJ = rng.random(M) < .7
    qJ, domJ = iirJ & (rng.random(M) < .7), iirJ & (rng.random(M) < .5)
    selfJ = domJ & (rng.random(M) < .5)
    # ---- Location (Group): Flow-through Entities and PEs of paragraph (d)
    fte = ce & (rng.random(n) < .2)
    leaf = ~(C0 > 0).any(1) & ~(X0 > 0).any(1)
    pe_d = ce & ~upe & ~fte & leaf & (rng.random(n) < .1)           # a PE owns nothing, so it is never a Parent Entity
    Rc = model(X0, C0, upe, ce, ee, ie, eqt, jur, iirJ, qJ, domJ, selfJ, stateless=pe_d)
    required = Rc.Payable.any(1)
    stateless = pe_d | (fte & ~upe & ~required)
    R = model(X0, C0, upe, ce, ee, ie, eqt, jur, iirJ, qJ, domJ, selfJ, stateless=stateless)
    check("a PE of paragraph (d) is stateless", stateless[pe_d].all())
    check("a Flow-through UPE is located where it was created", not stateless[fte & upe].any())
    check("only Flow-through Entities and PEs of paragraph (d) are stateless", not stateless[~(fte | pe_d)].any())
    check("a Stateless Entity is payable for no one", not R.Payable[stateless].any())
    moved = fte & ~upe & ~stateless
    if not fte.any():
        check("without Flow-through Entities the two evaluations of Payable coincide", (Rc.Payable == R.Payable).all())
    done += 1
    count("Flow-through Entity required to apply an IIR", moved.any())
    count("Stateless Flow-through Entity", (fte & stateless).any())
    count("located Flow-through Entity payable for no one at the final location", (moved & ~R.Payable.any(1)).any())
    for key, hit in (("circular holding or treasury shares", (np.diag(R.Y) > EPS).any()), ("JV Group", R.jv.any()),
                     ("JV Subsidiary", R.jvsub.any()), ("Excluded Entity", R.ee.any()), ("adjustable Investment Entity", R.ie_adj.any()),
                     ("POPE", R.pope.any()), ("two UPEs", R.upe.sum() > 1), ("displaced Parent Entity", (R.Cand & ~R.Payable).any()),
                     ("Parent Entity paying its own Top-up Tax", np.diag(R.Payable).any()),
                     ("payment under a non-qualified IIR", (R.Payable & ~R.Q).any()), ("UTPR switched on", (R.ratio > EPS).any())):
        count(key, hit)

print("groups:", done)
for key, v in seen.items():
    print("  with %-42s %d" % (key + ":", v))
print("identities failed:", failed or "none")
print()
agree, documented, unexpected = 0, 0, 0
for source, shows, rows, known in CASES:
    ok = all(r[3] for r in rows)
    agree, documented, unexpected = agree + ok, documented + (not ok and bool(known)), unexpected + (not ok and not known) + (ok and bool(known))
    print("%-44s %s" % (source, "agrees" if ok else "differs (documented)" if known else "DIFFERS"))
    for label, got, want, good in rows:
        if not good:
            print("    %s: model %g, stated %g" % (label, got, want))
    if known and not ok:
        print("    " + known)
print("published examples: %d, agreeing: %d, differing as documented: %d, unexpected: %d" % (len(CASES), agree, documented, unexpected))
sys.exit(1 if failed or unexpected else 0)
