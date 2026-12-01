"""Random test of the Taxing Rights Model.

Usage: python verify.py [groups] [seed]     (needs numpy)

Builds random groups (a UPE, CEs, Excluded Entities, Investment Entities, equity-method Entities with the Entities
they control, circular holdings, and jurisdictions with random IIR legislation), evaluates the formulas of
Ownership Interest, Subgroups, Taxing Rights, IIR and UTPR as the documents state them, and checks identities that
must hold for every group. It prints how often each kind of structure occurred and every identity that failed.
"""
import sys

import numpy as np

GROUPS = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
EPS = 1e-9


def g(A):                                    # Ownership Interest: unit-diagonal function
    return A - np.diag(np.diag(A)) + np.eye(len(A))


def f(X):                                    # Ownership Interest: direct method
    L = np.linalg.inv(np.eye(len(X)) - X)
    return (L - np.eye(len(X))) / np.diag(L)[:, None]


def h(X, S):                                 # Ownership Interest: absorbing Parent Entities, column by column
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


done = 0
while done < GROUPS:
    n = int(rng.integers(4, 11))
    I, one = np.eye(n, dtype=bool), np.ones(n)
    # ---- structure: Entity 0 is the UPE; an equity-method Entity has no controller
    eqt, ee, ie = np.zeros(n, bool), np.zeros(n, bool), np.zeros(n, bool)
    below_eqt = np.zeros(n, bool)
    C0, X0 = np.zeros((n, n)), np.zeros((n, n))
    for k in range(1, n):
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
        a, b = rng.integers(0, n, 2)
        if b != 0:
            X0[a, b] += rng.choice([.05, .1, .2])
    X0 = X0 / np.maximum(1, X0.sum(0) / .999)[None, :]
    if abs(np.linalg.det(np.eye(n) - X0)) < 1e-9:
        continue
    upe = np.arange(n) == 0
    ce = ~eqt & ~below_eqt & ~ee
    M = 4
    jur = rng.integers(0, M, n)
    iirJ = rng.random(M) < .7
    qJ, domJ = iirJ & (rng.random(M) < .7), iirJ & (rng.random(M) < .5)
    selfJ = domJ & (rng.random(M) < .5)
    iir, qiir, dom, slf = iirJ[jur], qJ[jur], domJ[jur], selfJ[jur]
    Diff = jur[:, None] != jur[None, :]

    # ---- Ownership Interest
    Y, C = f(X0), f(C0) > .5
    Z = limit(lambda s: (g(s[0]) @ X0,), (X0,))[0]
    check("direct method = iterative method", np.allclose(Z, Y, atol=1e-7))
    check("0 <= Y <= 1", (Y > -EPS).all() and (Y < 1 + EPS).all())

    # ---- Subgroups
    top = lambda c, S: c & ~bp((C & S).T, c[:, None])[:, 0]
    sub = lambda c, u, S: (np.diag(top(c, S)) @ (I | C) @ np.diag(u)).astype(bool) & S
    ALL = np.ones((n, n), bool)
    jvc = eqt & (Y.T @ upe >= .5 - EPS)
    J, jv = sub(jvc, one.astype(bool), ALL), top(jvc, ALL)
    jvsub = (J.sum(0) > 0) & ~jv
    jvmember = jv | jvsub
    check("an Entity is in at most one JV Group", (J.sum(0) <= 1).all())
    check("JV Group members are not CEs", not (jvmember & ce).any())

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
    Ref = np.outer(upe, ce & ~upe) + J @ np.diag(jvsub)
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
    Payable = Cand & ~bp(Cover.T, qiir[:, None] & Cand)
    P = Cand
    for _ in range(100):                                         # displacement by the Parent Entities that remain payable
        P, old = Cand & ~bp(Cover.T, qiir[:, None] & P), P
        if (P == old).all():
            break
    check("one pass of displacement is its fixed point", (P == Payable).all())
    check("only Parent Entities are payable", not Payable[~payer].any())
    check("nobody is payable for an Excluded Entity", not Payable[:, ee].any())

    # ---- IIR
    Q = qiir[:, None] & Payable
    H = h(X, Q.astype(float))
    NetQ, Net, Gross = g(H) * Q, g(H) * Payable, g(Yg) * Payable
    check("0 <= Net <= Gross", (NetQ > -EPS).all() and (Net <= Gross + EPS).all())
    col = NetQ.sum(0)
    check("Qualified IIRs charge at most 100% of an Entity", (col <= 1 + EPS).all())
    paid = limit(lambda s: (s[0] + (X @ s[1]) * Q, (X @ s[1]) * (1 - Q)), (I * Q, I * (1 - Q)))[0]
    check("h = the iterative reading", np.allclose(paid, NetQ, atol=1e-7))
    check("no Qualified IIR: H is the group graph", all(np.allclose(H[:, j], Yg[:, j], atol=1e-9) for j in range(n) if not Q[:, j].any()))
    Charged = NetQ * dag(alpha)[None, :]

    # ---- UTPR
    r = (upe[:, None] * (g(H) * (1 - Q))).sum(0)
    base = (~jvmember) + jvmember * (dag(alpha) * (Yg.T @ upe))
    ratio = (r > EPS) * np.maximum(base - Charged.sum(0), 0)
    plain = (alpha > 1 - EPS) & ~jvmember
    check("0 <= utpr-ratio <= 1 for a CE", (ratio[plain] > -EPS).all() and (ratio[plain] < 1 + EPS).all())
    check("Qualified IIRs and the UTPR take at most 100% of a CE", (Charged.sum(0) + ratio <= 1 + EPS)[plain].all())
    check("a UPE interest left uncharged switches the UTPR on", ((r > EPS) <= ((ratio > EPS) | (Charged.sum(0) >= base - EPS))).all())

    done += 1
    for key, hit in (("circular holding or treasury shares", (np.diag(Y) > EPS).any()), ("JV Group", jv.any()),
                     ("JV Subsidiary", jvsub.any()), ("Excluded Entity", ee.any()), ("adjustable Investment Entity", ie_adj.any()),
                     ("POPE", pope.any()), ("displaced Parent Entity", (Cand & ~Payable).any()),
                     ("Parent Entity paying its own Top-up Tax", np.diag(Payable).any()),
                     ("payment under a non-qualified IIR", (Payable & ~Q).any()), ("UTPR switched on", (ratio > EPS).any())):
        count(key, hit)

print("groups:", done)
for key, v in seen.items():
    print("  with %-42s %d" % (key + ":", v))
print("identities failed:", failed or "none")
sys.exit(1 if failed else 0)
