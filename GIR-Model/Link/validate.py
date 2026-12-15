"""Serialise the atoms of check.py into a GIR document and validate it against the XSD.

Usage: python validate.py     (run from GIR-Model/Link; needs numpy, xmlschema, lxml)

check.py builds the whole return for the example group. This script
  1. takes those atoms unchanged,
  2. serialises them with Output/serialize.py,
  3. validates the XML with two independent XSD validators (xmlschema, lxml/libxml2).
The base case must be accepted by both, and each negative case rejected by both.
"""
import copy
import datetime
import os
import re
import sys
from decimal import Decimal

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "Output"))
sys.path.insert(0, HERE)

import check as c            # noqa: E402  builds the CorporateStructure atoms
import serialize             # noqa: E402
g = c.g

XSD = os.path.join(HERE, "..", "globe-xsd", "GLOBEXML_v1.0.xsd")
ROOT = "GLOBE_OECD"
BODY = ROOT + "/GLOBEBody"
REL = {r["relation_id"]: r for r in g.relations}
VEC = {v["vector_id"]: v for v in g.vectors}


def base_atoms():
    """A deep copy of the atoms of check.py."""
    a = {"n": dict(c.n), "P": copy.deepcopy(c.P), "x": copy.deepcopy(c.x), "pi": copy.deepcopy(c.pi)}
    return fill_absent(a)


def fill_absent(a):
    """Give every atom that is still unset its 'absent' value: no rows, pi = 0, x = None."""
    for r in g.relations:                       # parents come before children
        rid = r["relation_id"]
        if rid not in a["n"]:
            a["n"][rid] = 0
            a["P"][rid] = np.zeros((a["n"][r["parent_relation_id"]], 0), int)
    for v in g.vectors:
        k = a["n"][v["relation_id"]]
        if v["kind"] == "presence":
            a["pi"].setdefault(v["vector_id"], np.zeros(k, int))
        else:
            a["x"].setdefault(v["vector_id"], [None] * k)
    return a


# ================================================================ atom shapes
def shape_errors(a):
    """Atom shapes of the Output Model: matrix shapes, vector lengths and 0/1 entries."""
    out = []
    for r in g.relations:
        rid, q = r["relation_id"], r["parent_relation_id"]
        if q and np.shape(a["P"][rid]) != (a["n"][q], a["n"][rid]):
            out.append("P_%s has shape %s, expected %s" % (rid, np.shape(a["P"][rid]), (a["n"][q], a["n"][rid])))
        elif q and not np.isin(a["P"][rid], (0, 1)).all():
            out.append("P_%s is not 0/1" % rid)
    for v in g.vectors:
        vec = a["pi" if v["kind"] == "presence" else "x"][v["vector_id"]]
        if len(vec) != a["n"][v["relation_id"]]:
            out.append("%s has length %d, expected %d" % (v["vector_id"], len(vec), a["n"][v["relation_id"]]))
        elif v["kind"] == "presence" and not np.isin(vec, (0, 1)).all():
            out.append("pi_%s is not 0/1" % v["vector_id"])
    return out


# ================================================================ XSD validation
_schemas = {}


def xsd_errors(xml_text):
    """Validation errors from xmlschema and from lxml (libxml2), as two lists of strings."""
    import xmlschema
    from lxml import etree
    if not _schemas:
        _schemas["xmlschema"] = xmlschema.XMLSchema(XSD)
        _schemas["lxml"] = etree.XMLSchema(etree.parse(XSD))
    e1 = ["%s: %s" % (strip_ns(e.path or ""), " ".join(strip_ns(e.reason or "").split()))
          for e in _schemas["xmlschema"].iter_errors(xml_text)]
    doc = etree.fromstring(xml_text.encode("utf-8"))
    _schemas["lxml"].validate(doc)
    e2 = ["line %d: %s" % (e.line, strip_ns(e.message)) for e in _schemas["lxml"].error_log]
    return e1, e2


def strip_ns(s):
    for uri, prefix in g.PREFIX.items():
        s = s.replace("{%s}" % uri, prefix + ":")
    return s


# ================================================================ variants of the atoms
CS = c.CS


def columns_of(a, rid, parent_row):
    return np.flatnonzero(a["P"][rid][parent_row])


def add_row(a, path, parent_row, values):
    """Append one row to the relation at `path` under `parent_row`; values: {vector path suffix: (kind, value)}."""
    rid = c.rel_id[path]
    col = np.zeros((a["P"][rid].shape[0], 1), int)
    col[parent_row] = 1
    a["P"][rid] = np.hstack([a["P"][rid], col])
    a["n"][rid] += 1
    for v in g.vectors:
        if v["relation_id"] == rid:
            if v["kind"] == "presence":
                a["pi"][v["vector_id"]] = np.append(a["pi"][v["vector_id"]], values.get((v["path"], "presence"), 0))
            else:
                a["x"][v["vector_id"]] = list(a["x"][v["vector_id"]]) + [values.get((v["path"], "value"))]


def drop_rows(a, path, cols):
    """Remove rows `cols` from the relation at `path` (it must have no child relations)."""
    rid = c.rel_id[path]
    assert not any(r["parent_relation_id"] == rid for r in g.relations)
    keep = np.setdiff1d(np.arange(a["n"][rid]), cols)
    a["P"][rid] = a["P"][rid][:, keep]
    a["n"][rid] = len(keep)
    for v in g.vectors:
        if v["relation_id"] == rid:
            d = a["pi" if v["kind"] == "presence" else "x"]
            d[v["vector_id"]] = np.asarray(d[v["vector_id"]])[keep] if v["kind"] == "presence" else [d[v["vector_id"]][j] for j in keep]


def ce_row(name):
    """Row of Entity `name` in the CE relation."""
    return int(np.flatnonzero(c.S_C @ c.vec(name))[0])


def neg_both_upe():
    """The UPE row is both ExcludedUPE and OtherUPE; ExcludedUPE is filled completely."""
    a = base_atoms()
    ex, ot = CS + "UPE/(choice1)/ExcludedUPE", CS + "UPE/(choice1)/OtherUPE"
    a["pi"][c.vec_id[(ex, "presence")]] = np.array([1])
    a["x"][c.vec_id[(ex + "/ExcludedUPEStatus", "value")]] = ["GIR601"]
    a["x"][c.vec_id[(ex + "/ID/Name", "value")]] = list(a["x"][c.vec_id[(ot + "/ID/Name", "value")]])
    for child in ("ResCountryCode", "TIN", "Rules", "GlobeStatus"):        # copy the ID block of OtherUPE
        src, dst = c.rel_id[ot + "/ID/" + child], c.rel_id[ex + "/ID/" + child]
        a["n"][dst], a["P"][dst] = a["n"][src], a["P"][src].copy()
        for v in g.vectors:
            if v["relation_id"] == src:
                d = a["pi" if v["kind"] == "presence" else "x"]
                d[c.vec_id[(v["path"].replace(ot, ex), v["kind"])]] = copy.deepcopy(d[v["vector_id"]])
    return a


def neg_no_tin(name="A"):
    """All TINs of one CE dropped."""
    a = base_atoms()
    drop_rows(a, CS + "CE/ID/TIN", columns_of(a, c.rel_id[CS + "CE/ID/TIN"], ce_row(name)))
    return a


def neg_bad_enum():
    """An invalid enumeration value in the first CE/ID/GlobeStatus row."""
    a = base_atoms()
    a["x"][c.vec_id[(CS + "CE/ID/GlobeStatus", "value")]][0] = "GIR399"
    return a


def neg_bad_percentage():
    """An ownership percentage with five decimals."""
    a = base_atoms()
    a["x"][c.vec_id[(CS + "CE/Ownership/OwnershipPercentage", "value")]][0] = 0.12345
    return a


def neg_bad_date():
    """A string that is not a date."""
    a = base_atoms()
    a["x"][c.vec_id[(BODY + "/FilingInfo/Period/Start", "value")]] = ["2024-13-45"]
    return a


def neg_no_recjur():
    """No RecJurCode under GeneralSection (required, outside CorporateStructure)."""
    a = base_atoms()
    drop_rows(a, BODY + "/GeneralSection/RecJurCode", [0])
    return a


CASES = [("base: check.py atoms", base_atoms),
         ("negative: UPE is both ExcludedUPE and OtherUPE", neg_both_upe),
         ("negative: CE 'A' has no TIN", neg_no_tin),
         ("negative: invalid GlobeStatus code", neg_bad_enum),
         ("negative: OwnershipPercentage 0.12345", neg_bad_percentage),
         ("negative: Period/Start = '2024-13-45'", neg_bad_date),
         ("negative: no RecJurCode", neg_no_recjur)]


def run(title, a):
    """Print the verdict of both validators for one atom set."""
    text = serialize.to_string(serialize.serialize(a["n"], a["P"], a["x"], a["pi"]))
    shapes = shape_errors(a)
    e1, e2 = xsd_errors(text)
    print("=" * 100)
    print(title)
    for sh in shapes:
        print("    SHAPE", sh)
    print("  xmlschema: %d error(s)" % len(e1))
    for e in e1:
        print("    " + e)
    print("  lxml:      %d error(s)" % len(e2))
    for e in e2:
        print("    " + e)
    return text, not shapes, not e1, not e2


if __name__ == "__main__":
    ok = True
    for title, make in CASES:
        text, shapes_ok, ok1, ok2 = run(title, make())
        want = make is base_atoms
        verdict = shapes_ok and ok1 == want and ok2 == want
        print("  -> %s" % ("as expected" if verdict else "UNEXPECTED"))
        ok &= verdict
        if want and ok1 and ok2:
            with open(os.path.join(HERE, "sample.xml"), "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
    print("=" * 100)
    print("every case as expected:", ok)
