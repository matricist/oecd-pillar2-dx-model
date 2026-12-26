"""The return of check.py in schema 2.0 (October 2026).

Usage: python v2.py     (run from GIR-Model/Link; needs numpy, xmlschema, lxml)

Version 2.0 reports the same results as 1.0 in another arrangement, so its Link
Model is a set of rules on the return of version 1.0 (Model-2.0.md). This script
  1. takes the 1.0 return of check.py and applies the rules,
  2. reads the result into the atoms of the 2.0 Output Model and writes it from them again,
  3. validates it with two independent XSD validators against the OECD's 2.0 schema,
  4. writes sample-2.0.xml and Map-2.0.md, which gives the source of every value vector of 2.0.
It does the same for the group under a Side-by-Side Safe Harbour (not written to a file).
"""
import contextlib
import copy
import importlib
import io
import os
import re
import sys
import xml.etree.ElementTree as ET

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "Output"))
sys.path.insert(0, HERE)
os.environ["GIR_SCHEMA"] = "1.0"
import validate as v1               # noqa: E402  the 1.0 atoms, and with them check.py
c, g1, serialize1 = v1.c, v1.g, v1.serialize

# The same generator and serialiser once more, for 2.0
for module in ("generate", "serialize"):
    del sys.modules[module]
os.environ["GIR_SCHEMA"] = "2.0"
serialize2 = importlib.import_module("serialize")
g2 = serialize2.g
assert (g1.VERSION, g2.VERSION) == ("1.0", "2.0")
XSD = os.path.join(g2.XSD_DIR, g2.FILES[0])
NS = "{urn:oecd:ties:globe:v2}"

# ================================================================ Input that only 2.0 asks for (example)
structure_unchanged = False                                             # NoPreviousRFYChanges
equity_gain_loss = {"A": 15}                                            # group: gains and losses under Article 3.2.1(c)
election_year_634 = {("P3", "2025-12-31"): "2025-12-31"}                # Entity and triggering year: Election Year
post2021_benefits = {("B", "2024-12-31"): 0}                            # group and Transition Year
neutralised = {"XQ": True, "XD": False}                                 # QDMTT jurisdictions that neutralise benefits in full
sbs_regime = {"US"}                                                     # Qualified Side-by-Side Regimes, from 2026

RENAMED = {"AggregrateCurrentTax": "AggregateCurrentTax", "PostFilingAdjust": "LossCarryBacks",
           "UtilizedInRFY": "UtilisedInRFY", "Art4.4.7": "Art4.4.7FiveYear", "Boolean": "Boolean1"}
ANNUAL_G = ["Art3.2.6", "Art4.1.5", "Art4.6.1", "Art5.3.1", "SimplifiedReporting"]
ANNUAL_E = ["SimplCalculations", "Art3.2.1"]


# ================================================================ tree helpers
def local(e):
    return e.tag.split("}")[1]


def find(e, path):
    return e.find("/".join(NS + p for p in path.split("/")))


def every(e, path):
    return e.findall("/".join(NS + p for p in path.split("/")))


def text(e, path):
    x = find(e, path)
    return None if x is None else x.text


def make(name, content=None):
    """An element with a text, or with the children given."""
    e = ET.Element(NS + name)
    if isinstance(content, (list, tuple)):
        e.extend(x for x in content if x is not None)
    elif content is not None:
        e.text = content if isinstance(content, str) else serialize2.lexical(content, "")
    return e


def renamed(e, name):
    e = copy.deepcopy(e)
    e.tag = NS + name
    return e


def drop(e, *names):
    for x in [x for x in e if local(x) in names]:
        e.remove(x)


SCHEMA = {}                                                             # path -> child elements in schema order
for _nd in g2.nodes:
    if _nd["kind"] == "element":
        _p = c.plain(_nd["path"])
        SCHEMA.setdefault(_p.rpartition("/")[0], [])
        if _nd["name"] not in SCHEMA[_p.rpartition("/")[0]]:
            SCHEMA[_p.rpartition("/")[0]].append(_nd["name"])


def ordered(e, path):
    """Put the children in the order of the schema; an element the schema does not know is an error."""
    order = SCHEMA.get(path, [])
    for x in e:
        assert local(x) in order, "%s has no %s in version 2.0" % (path, local(x))
        ordered(x, path + "/" + local(x))
    e[:] = sorted(e, key=lambda x: order.index(local(x)))


# ================================================================ values with the precision of 2.0
def ratio6(v):
    """globe:percentage of 2.0: eight digits, six of them decimals, with no limits at 0 and 1."""
    return serialize2.lexical(round(float(v), 6) + 0.0, "")


in_section = [[k for k, u in enumerate(c.units) if u["section"] == s] for s in range(c.nJ)]
unit_order = [k for ks in in_section for k in ks]                       # units in the order of the ETR elements


def top_entity(u):
    """The Entity that names a unit: its top Entity, or the first of its members that no other member controls."""
    members = [int(i) for i in np.flatnonzero(u["members"])]
    if u["top"] is not None:
        return u["top"]
    return next((i for i in members if not any(c.C[k, i] for k in members)), members[0])


def tin_of(e, name="TIN"):
    x = make(name, c.tin[e])
    if c.tin_issued[e]:
        x.set("issuedBy", c.tin_issued[e])
    x.set("TypeOfTIN", c.tin_type[e])
    return x


def kinds_of(u):
    return u["etr_kinds"] or ["01"]


def subgroup(u):
    return make("Subgroup", [tin_of(top_entity(u))] + [make("TypeofSubGroup", "GIR16" + k) for k in kinds_of(u)])


def year_end(e):
    """Every election, revocation, and other year is given by the last day of the Fiscal Year."""
    for x in e.iter():
        if local(x) in ("ElectionYear", "RevocationYear", "Year", "FYTriggerEvent"):
            x.text = x.text[:4] + "-12-31"


# ================================================================ the rules
def corporate_structure(cs, sbs):
    upe = cs.find(NS + "UPE")
    old = upe[0]                                                        # ExcludedUPE or OtherUPE
    new = copy.deepcopy(find(old, "ID"))
    if find(old, "ExcludedUPEStatus") is not None:
        new.append(renamed(find(old, "ExcludedUPEStatus"), "ExcludedUPE"))
        if not sbs:
            new.append(make("Rules", "GIR208"))
    if find(old, "Art10.3.5") is not None:
        new.append(copy.deepcopy(find(old, "Art10.3.5")))
    upe[:] = [new]
    if sbs:                                                             # the regime exists from 2026
        drop_none = [x for x in every(new, "Rules") if x.text == "GIR205"]
        for x in drop_none:
            new.remove(x)
        new.extend([make("Rules", "GIR206"), make("SbSElection", True)])
        qdmtt = (c.EJ @ c.jv("qdmtt")) > 0
        qdmtt |= (c.EJc @ c.jv("qdmtt")) > 0                            # a Stateless Entity: where it was created
        see_through = {"GIR302", "GIR303", "GIR304"}
        by_name = {nm: i for i, nm in enumerate(c.names)}
        for ce in every(cs, "CE"):
            drop(ce, "QIIR", "QUTPR", "OwnershipChange")                # the change of the example concerns no status
            ident, i = find(ce, "ID"), by_name[text(ce, "ID/Name")]
            if not qdmtt[i]:
                held = any(c.X0[k, i] > 0 and qdmtt[k] for k in range(c.N))
                keep = [x.text for x in every(ident, "GlobeStatus") if held and x.text in see_through] or ["GIR319"]
                drop(ident, "GlobeStatus")
                ident.extend(make("GlobeStatus", k) for k in keep)
    cs.append(make("NoPreviousRFYChanges", structure_unchanged))


def summary(rows):
    """One Summary: its SummaryInformation are the Summary elements of 1.0, one per unit."""
    out = make("Summary", [copy.deepcopy(x) for x in every(rows[0], "RecJurCode")])
    for u, old in zip(c.units, rows):
        info = make("SummaryInformation")
        place = make("Jurisdiction", [copy.deepcopy(find(old, "Jurisdiction/JurisdictionName"))])
        if find(old, "Jurisdiction/Subgroup") is not None:
            place.append(subgroup(u))
        info.append(place)
        for x in old:
            if local(x) == "JurWithTaxingRights":
                info.append(make("JurWithTaxingRights", text(x, "JurisdictionName")))
                if find(x, "DiffDomesticTut") is not None and find(info, "DiffDomesticTut") is None:
                    info.append(copy.deepcopy(find(x, "DiffDomesticTut")))
            elif local(x) == "ETRRange" and x.text == "GIR1314":
                pass                                                    # no code for a unit without a calculation
            elif local(x) not in ("Jurisdiction", "RecJurCode", "DocSpec"):
                info.append(copy.deepcopy(x))
        if u["has_rights"]:
            info.append(make("BenefitsAmount", c.band(benefits(u), "32")))
            j = unit_jurisdiction(u)
            if j in neutralised:
                info.append(make("QDMTTNeutralisation", neutralised[j]))
        out.append(info)
    out.append(copy.deepcopy(find(rows[0], "DocSpec")))
    doc_ref(out).text = "DOC-Summary"
    return out


def doc_ref(e):
    return next(x for x in e.iter() if local(x) == "DocRefId")


def unit_jurisdiction(u):
    return c.jur[top_entity(u)]


def benefits(u):
    """Benefits of a General Government that are reported for the unit."""
    return sum(a for (nm, _), a in post2021_benefits.items() if u["members"][c.ix[nm]])


def entity_part(ce, i):
    f = find(ce, "AdjustedFANIL")
    before = text(f, "FANIL")
    f.append(make("Post3.4and3.5FANIL", text(f, "Total")))
    drop(f, "Total", "FANIL")
    for x in every(f, "Adjustment/MainEntityPEandFTE"):
        x.append(make("FANIL", before))
        for side in ("Additions", "Reductions"):
            if find(x, side) is None:
                x.append(make(side, "0"))                               # both sides are required now
    for x in every(f, "Adjustment/CrossBorderAdjustments"):
        for side in ("Additions", "Reductions"):
            if find(x, side) is None:
                x.append(make(side, "0"))
    tax = find(ce, "AdjustedCoveredTax")
    tax.append(make("CurrentTaxExpense", text(ce, "AdjustedIncomeTax/Total")))
    deferred = find(tax, "DeferTaxAdjustAmt")
    recast = {"Higher": 0, "Lower": 0}                                  # one Recast per Entity instead of one per item
    for x in every(deferred, "Adjustment"):
        r = find(x, "Recast")
        if r is not None:
            for k in recast:
                recast[k] += int(text(r, k) or 0)
            x.remove(r)
        if find(x, "Amount") is None:
            deferred.remove(x)
    if any(recast.values()):
        deferred.append(make("Recast", [make(k, str(a)) for k, a in recast.items() if a]))
    e = find(ce, "Elections")
    if e is None:
        e = make("Elections")
        ce.append(e)
    for k in ANNUAL_E:
        if find(e, k) is None:
            e.append(make(k, False))
    e.append(make("Art4.4.7OneYear", False))
    for x in every(e, "Art6.3.4"):
        x.append(make("ElectionYear", election_year_634[(c.names[i], text(x, "FYTriggerEvent"))]))
    for x in every(e, "Art7.6"):
        x.append(tin_of(i, "CEOwnerTIN"))


def group_part(oc, u, sbs):
    k = u["g"]
    find(oc, "ETRRate").text = ratio6(c.etr[k])
    find(oc, "TopUpTaxPercentage").text = ratio6(c.tt_percent[k])
    ship = find(oc, "NetGlobeIncome/IntShippingIncome")
    if ship is not None:
        drop(ship, "Total")
    d = find(oc, "AdjustedCoveredTax/DeferTaxAdjustAmt")
    if d is not None:
        for x in every(d, "Adjustments"):
            r = find(x, "RecaptureDeferred")
            if r is not None:
                x.remove(r)
                once = find(d, "RecaptureDeferred")                     # the unit's figures, repeated per adjustment in 1.0
                assert once is None or ET.tostring(once).split() == ET.tostring(r).split()
                if once is None and any(int(y.text) for y in r.iter() if not len(y)):
                    d.append(r)
        years = every(d, "Transition")
        assert len(years) <= 1, "2.0 has one Transition Year per unit"
        for t in years:
            assets = find(t, "DeferredTaxAssets")
            if assets is not None:
                nm = next(n for n, y in post2021_benefits if u["members"][c.ix[n]])
                assets.append(make("Post2021BenefitsDTA", str(post2021_benefits[(nm, text(t, "Year"))])))
    for x in every(oc, "SubstanceExclusion/PEAllocation"):              # its jurisdiction is named directly
        owner = find(x, "JurOfOwners")
        x.extend(list(owner))
        x.remove(owner)
    q = find(oc, "QDMTT")
    if q is not None:
        q.append(make("QDMTTNeutralisation", neutralised[unit_jurisdiction(u)]))
    if sbs:
        find(oc, "TopUpTax").text = "0"


def group_elections(etr, u):
    e = find(etr, "Election")
    if "g" in u:
        if e is None:
            e = make("Election")
            etr.append(e)
        for k in ANNUAL_G:
            if find(e, k) is None:
                e.append(make(k, False))
        x = find(e, "Art3.2.1.c")
        if x is not None:
            nm = next(n for n in equity_gain_loss if u["members"][c.ix[n]])
            x.append(make("InclusionEquityGainLoss", str(equity_gain_loss[nm])))


def section_of_unit(old, etr, u, summary_row, sbs):
    """One JurisdictionSection per unit instead of one per jurisdiction."""
    name = text(old, "Jurisdiction")
    out = make("JurisdictionSection", [copy.deepcopy(x) for x in every(old, "RecJurCode")])
    out.append(make("Jurisdiction", [make("JurisdictionName", name), subgroup(u)]))
    for x in every(old, "JurWithTaxingRights"):
        if sbs and text(x, "JurisdictionName") != name:
            continue                                                    # only the QDMTT of the jurisdiction is left
        x = copy.deepcopy(x)
        drop(x, "Subgroup")
        out.append(x)
    out.extend(copy.deepcopy(x) for x in every(summary_row, "SafeHarbour"))
    out.extend(copy.deepcopy(x) for x in every(old, "AdditionalDataPoint"))
    etr = copy.deepcopy(etr)
    drop(etr, "SubGroup")
    for x in every(etr, "ETRStatus/ETRComputation/CEComputation"):
        entity_part(x, c.tin.index(text(x, "TIN")))
    for x in every(etr, "ETRStatus/ETRComputation/Non-MaterialCE"):
        drop(x, "ID")
    oc = find(etr, "ETRStatus/ETRComputation/OverallComputation")
    if oc is not None:
        group_part(oc, u, sbs)
    group_elections(etr, u)
    tax = make("GLoBETax", [etr])
    tax.extend(copy.deepcopy(x) for x in every(old, "GLoBETax/InitialIntActivity"))
    out.append(tax)
    low = low_tax(old, u)
    if low is not None and not sbs:
        out.append(low)
    spec = copy.deepcopy(find(old, "DocSpec"))
    out.append(spec)
    doc_ref(out).text += "-" + c.names[top_entity(u)]
    return out


def low_tax(old, u):
    """The Low-Taxed Constituent Entities of the unit, each with its Top-up Tax for the UTPR."""
    if "g" not in u or c.whole(c.tt_group[u["g"]]) <= 0:
        return None
    out = make("LowTaxJurisdiction", [make("TopUpTaxAmount", str(c.whole(c.tt_group[u["g"]])))])
    for x in every(old, "LowTaxJurisdiction/LTCE"):
        e = c.tin.index(text(x, "TIN"))
        if not u["members"][e]:
            continue
        x = copy.deepcopy(x)
        for p in every(x, "IIR/ParentEntity"):
            find(p, "InclusionRatio").text = ratio6(c.gross_iir[c.tin.index(text(p, "TIN")), e])
        if c.whole(c.utpr_tt[e]):
            x.append(make("Article2.5.1TopUpTax", str(c.whole(c.utpr_tt[e]))))
        out.append(x)
    left = c.utpr_tt @ u["members"]
    if c.whole(left):
        out.append(make("UTPR", str(c.whole(left))))
    return out


def attribution(ua):
    for k, x in zip(c.uj, every(ua, "Attribution")):
        find(x, "UTPRPercentage").text = ratio6(c.utpr_percentage[k])
    return ua


def second(first, sbs=False):
    """The return in version 2.0 from the return in version 1.0."""
    root = copy.deepcopy(first)
    root.set("version", "2.0")
    body = root.find(NS + "GLOBEBody")
    corporate_structure(find(body, "GeneralSection/CorporateStructure"), sbs)
    rows, sections = every(body, "Summary"), every(body, "JurisdictionSection")
    for x in rows + sections:
        body.remove(x)
    if not sbs:
        body.append(summary(rows))
    for s, old in enumerate(sections):
        for k, etr in zip(in_section[s], every(old, "GLoBETax/ETR")):
            u = c.units[k]
            if sbs and not (unit_jurisdiction(u) and "qdmtt" in c.impl.get(unit_jurisdiction(u), "").split()):
                continue
            body.append(section_of_unit(old, etr, u, rows[k], sbs))
    for ua in every(body, "UTPRAttribution"):
        body.remove(ua) if sbs else attribution(ua)
    if sbs:
        assert c.jur[int(np.flatnonzero(c.group_upe)[0])] in sbs_regime
    for x in root.iter():
        if local(x) in RENAMED and x.tag.startswith(NS):
            x.tag = NS + RENAMED[local(x)]
    year_end(body)
    ordered(root, "GLOBE_OECD")
    return root


# ================================================================ atoms of the 2.0 Output Model
def atoms(root):
    """Read a document into the atoms (n, P, x, pi) of the 2.0 Output Model."""
    n, x, pi, pairs = {r["relation_id"]: 0 for r in g2.relations}, {}, {}, {r["relation_id"]: [] for r in g2.relations}
    for v in g2.vectors:
        (pi if v["kind"] == "presence" else x)[v["vector_id"]] = []
    presence_of = {(v["path"], v["relation_id"]): v["vector_id"] for v in g2.vectors if v["kind"] == "presence"}
    of_relation = {}
    for v in g2.vectors:
        of_relation.setdefault(v["relation_id"], []).append(v)

    def row(rel, node, e, parent_row):
        j = n[rel]
        n[rel] += 1
        pairs[rel].append((parent_row, j))
        for v in of_relation.get(rel, []):
            (pi if v["kind"] == "presence" else x)[v["vector_id"]].append(0 if v["kind"] == "presence" else None)
        fill(node, e, j)

    def fill(node, e, j):
        if node["vector_id"]:
            x[node["vector_id"]][j] = e.text or ""
        for child in serialize2.CHILDREN.get(node["node_id"], []):
            walk(child, e, j)

    def walk(node, e, j):
        """Read `node` from the element e; returns whether anything of it is there."""
        kind, mark = node["kind"], presence_of.get((node["path"], node["relation_id"]))
        if kind == "element":
            found = [y for y in e if y.tag == "{%s}%s" % (node["namespace"], node["name"])]
            if node["child_relation_id"]:
                for y in found:
                    row(node["child_relation_id"], node, y, j)
                return bool(found)
            assert len(found) <= 1, "%s more than once" % node["path"]
            if found:
                fill(node, found[0], j)
            there = bool(found)
        elif kind == "attribute":
            there = node["name"] in e.attrib
            if there:
                x[node["vector_id"]][j] = e.attrib[node["name"]]
        elif kind == "text":
            x[node["vector_id"]][j], there = e.text or "", True
        else:
            there = any([walk(child, e, j) for child in serialize2.CHILDREN.get(node["node_id"], [])])
        if mark:
            pi[mark][j] = int(there)
        return there

    row(g2.nodes[0]["relation_id"], g2.nodes[0], root, None)
    P = {}
    for r in g2.relations:
        rid, q = r["relation_id"], r["parent_relation_id"]
        if q:
            P[rid] = np.zeros((n[q], n[rid]), int)
            for i, j in pairs[rid]:
                P[rid][i, j] = 1
    return n, P, x, {k: np.array(v, int) for k, v in pi.items()}


def flat(e):
    return [e.tag, (e.text or "").strip(), sorted(e.attrib.items()), [flat(x) for x in e]]


# ================================================================ Map-2.0.md
FIRST = {c.plain(v["path"]): v for v in g1.vectors if v["kind"] == "value"}
BACK = {b: a for a, b in RENAMED.items()}
E1, EC1 = "GLoBETax/ETR/", "GLoBETax/ETR/ETRStatus/ETRComputation/"
# Where a node of 2.0 stood in 1.0. The first rule whose result exists in 1.0 is taken.
MOVED = [
    (r"/UPE/ID/ExcludedUPE$", "/UPE/ExcludedUPE/ExcludedUPEStatus"), (r"/UPE/ID/Art10\.3\.5$", "/UPE/OtherUPE/Art10.3.5"), (r"/UPE/ID/", "/UPE/OtherUPE/ID/"),
    (r"/Summary/SummaryInformation/DiffDomesticTut$", "/Summary/JurWithTaxingRights/DiffDomesticTut"),
    (r"/Summary/SummaryInformation/JurWithTaxingRights$", "/Summary/JurWithTaxingRights/JurisdictionName"),
    (r"/Summary/SummaryInformation/", "/Summary/"),
    (r"/JurisdictionSection/Jurisdiction/JurisdictionName$", "/JurisdictionSection/Jurisdiction"),
    (r"/JurisdictionSection/Jurisdiction/Subgroup/", "/JurisdictionSection/GLoBETax/ETR/SubGroup/"),
    (r"/JurisdictionSection/SafeHarbour$", "/Summary/SafeHarbour"),
    (r"/Post3\.4and3\.5FANIL$", "/Total"), (r"/Adjustment/MainEntityPEandFTE/FANIL$", "/FANIL"),
    (r"/CEComputation/AdjustedCoveredTax/CurrentTaxExpense$", "/CEComputation/AdjustedIncomeTax/Total"),
    (r"/DeferTaxAdjustAmt/Recast/", "/DeferTaxAdjustAmt/Adjustment/Recast/"),
    (r"/DeferTaxAdjustAmt/RecaptureDeferred/", "/DeferTaxAdjustAmt/Adjustments/RecaptureDeferred/"),
    (r"/LowTaxJurisdiction/LTCE/Article2\.5\.1TopUpTax$", "/LowTaxJurisdiction/UTPR/UTPRCalculation/Article2.5.1TopUpTax"),
    (r"/LowTaxJurisdiction/UTPR$", "/LowTaxJurisdiction/UTPR/UTPRCalculation/TotalUTPRTopUpTax"),
    (r"/Elections/Art7\.6/CEOwnerTIN/", "/TIN/"),
    (r"/PEAllocation/ResCountryCode$", "/PEAllocation/JurOfOwners/ResCountryCode"),
]
# What 1.0 does not hold: an input of the rules above, a constant, or nothing yet.
NEW = [
    (r"/SbSElection$", "Input", "`sbs_regime` and the election"), (r"/NoPreviousRFYChanges$", "Input", "`structure_unchanged`"),
    (r"/InclusionEquityGainLoss$", "Input", "`equity_gain_loss`"), (r"/Art6\.3\.4/ElectionYear$", "Input", "`election_year_634`"),
    (r"/Post2021BenefitsDTA$", "Input", "`post2021_benefits`"), (r"/QDMTTNeutralisation$", "Input", "`neutralised`"),
    (r"/BenefitsAmount$", "Input", "`post2021_benefits`, as a range"), (r"/Art4\.4\.7OneYear$", "Input", "annual form of the election, not made"),
    (r"/SimplifiedETRSafeHarbour/|/SimplETRSHElections/|/SBTI/|/QTIs$", "Open", "safe harbour not calculated"),
    (r"/QDMTT/Benefits$|/AdditionalTopUpTax/Benefits$|/QDMTTChallenged$", "Open", "effect on the Top-up Tax not calculated"),
    (r"/AdjCoveredTaxDifference/Total$", "Open", "no example"),
    (r"/AdditionalDataPoint/(Boolean2|ResCountryCode|Number)$", "Open", "no example"),
]


def earlier(path):
    """The vector of 1.0 that a value of 2.0 comes from, or None."""
    tries = [path] + [re.sub(p, lambda _: to, path, count=1) for p, to in MOVED if re.search(p, path)]
    for t in tries:
        for old in (t, "/".join(BACK.get(s, s) for s in t.split("/"))):
            if old in FIRST:
                return FIRST[old]
    return None


SECTIONS = ["MessageSpec", "FilingInfo", "GeneralSection", "Summary", "JurisdictionSection", "UTPRAttribution"]


def write_map(x):
    rows, count = {s: [] for s in SECTIONS}, {}
    for v in g2.vectors:
        if v["kind"] != "value":
            continue
        path = c.plain(v["path"])
        section = next(s for s in SECTIONS if "/" + s in path or path.endswith("@version") and s == "MessageSpec")
        old, new = earlier(path), next(((k, w) for p, k, w in NEW if re.search(p, path)), None)
        assert old or new, "no source for " + path
        if new:
            kind, what = new
        else:
            same = c.plain(old["path"]) == path
            kind, what = ("Same" if same else "Moved"), "vector %d" % int(old["vector_id"][1:]) + ("" if same else ", " + c.plain(old["path"]).split("GLOBEBody/")[-1].replace("_", "\\_"))
        used = any(a is not None for a in x[v["vector_id"]])
        count[(section, kind)] = count.get((section, kind), 0) + 1
        rows[section].append("| %d | %s | %s | %s | %s |" % (int(v["vector_id"][1:]), path.split("GLOBEBody/")[-1].replace("GLOBE_OECD/", "").replace("_", "\\_"), kind, what, "yes" if used else ""))
    kinds = ["Same", "Moved", "Input", "Open"]
    L = ["# Link Map of schema 2.0", "",
         "Every value vector of the [2.0 Output Model](../Output/Atoms-2.0.md) and where the rules of [Model-2.0](Model-2.0.md) take it from. Generated by `v2.py`; do not edit.", "",
         "- **Same:** the vector of the same path in version 1.0, whose source is in [Map](Map.md).",
         "- **Moved:** a vector of version 1.0 with another name or in another place.",
         "- **Input:** only version 2.0 asks for it.",
         "- **Open:** version 2.0 has a place for it that this model does not fill.", "",
         "The last column marks the vectors that have a value in `sample-2.0.xml`.", "",
         "| Section | " + " | ".join(kinds) + " | Total |", "| --- |" + " --- |" * (len(kinds) + 1)]
    for s in SECTIONS:
        L.append("| %s | %s | %d |" % (s, " | ".join(str(count.get((s, k), 0)) for k in kinds), len(rows[s])))
    L.append("| **Total** | %s | %d |" % (" | ".join(str(sum(count.get((s, k), 0) for s in SECTIONS)) for k in kinds), sum(map(len, rows.values()))))
    L.append("")
    for s in SECTIONS:
        L += ["# " + s, "", "| Vector | Path | Source | From | In example |", "| --- | --- | --- | --- | --- |"] + rows[s] + [""]
    with open(os.path.join(HERE, "Map-2.0.md"), "w", newline="\n", encoding="utf-8") as fh:
        fh.write("\n".join(L))


# ================================================================ validation
def errors(xml_text):
    import xmlschema
    from lxml import etree
    if not errors.schemas:
        errors.schemas = [xmlschema.XMLSchema(XSD), etree.XMLSchema(etree.parse(XSD))]
    e1 = ["%s: %s" % (v1.strip_ns(e.path or ""), v1.strip_ns(e.reason or "")) for e in errors.schemas[0].iter_errors(xml_text)]
    errors.schemas[1].validate(etree.fromstring(xml_text.encode("utf-8")))
    return e1, ["line %d: %s" % (e.line, v1.strip_ns(e.message)) for e in errors.schemas[1].error_log]


errors.schemas = []

if __name__ == "__main__":
    a = v1.base_atoms()
    first = serialize1.serialize(a["n"], a["P"], a["x"], a["pi"])
    ok = True
    for title, sbs in (("the example group", False), ("the same group under a Side-by-Side Safe Harbour", True)):
        root = second(first, sbs)
        n, P, x, pi = atoms(root)
        again = serialize2.serialize(n, P, x, pi)
        same = flat(root) == flat(again)
        out = serialize2.to_string(again)
        e1, e2 = errors(out)
        print("%s: atoms %s, xmlschema %d error(s), lxml %d error(s)" % (title, "give the same document" if same else "DIFFER", len(e1), len(e2)))
        for e in e1[:10] + e2[:10]:
            print("    " + e)
        ok &= same and not e1 and not e2
        bad = out.replace('<globe:Rules>GIR204<', '<globe:Rules>GIR299<', 1)
        ok &= bad != out and all(errors(bad))                           # and an invalid code is found by both
        if not sbs and not e1 and not e2:
            with open(os.path.join(HERE, "sample-2.0.xml"), "w", encoding="utf-8", newline="\n") as fh:
                fh.write(out)
            write_map(x)
    print("every case as expected:", ok)
    sys.exit(not ok)
