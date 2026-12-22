#!/usr/bin/env python3
"""
sinbo_surface_finishing.py — surface finish selection and coating-build calculators.

Sinbo Precision · https://sinbo-machining.com
MIT License · Python 3.8+, zero third-party dependencies.

Usage examples:
    python sinbo_surface_finishing.py suggest --material al6061 --needs corrosion,wear
    python sinbo_surface_finishing.py build   --finish anodize2 --dim 20 --fit hole
    python sinbo_surface_finishing.py mask    --finish anodize2
    python sinbo_surface_finishing.py info    --finish bead-blast
    python sinbo_surface_finishing.py checklist
    python sinbo_surface_finishing.py list
"""
from __future__ import annotations

import argparse
import json
import sys

# --------------------------------------------------------------------------
# Data
# --------------------------------------------------------------------------

# thickness in mm per surface (min, max) — 0 for no build
FINISHES = {
    "anodize2": {"name": "Anodize Type II (sulfuric)", "thick": (0.005, 0.025),
                 "mats": ["al"], "needs": ["corrosion", "aesthetic", "color", "electrical"],
                 "mask": ["threads", "bores", "fits", "electrical contacts"],
                 "notes": "dye colours; mask threads/fits; 7075 goes darker"},
    "anodize3": {"name": "Anodize Type III (hard)", "thick": (0.025, 0.050),
                 "mats": ["al"], "needs": ["wear", "corrosion"],
                 "mask": ["threads", "bores", "fits"],
                 "notes": "thicker build; dark grey; for wear"},
    "bead-blast": {"name": "Bead blasting", "thick": (0.0, 0.0),
                   "mats": ["al", "steel", "ss", "brass", "copper", "ti", "plastic"],
                   "needs": ["aesthetic", "matte"],
                   "mask": ["bores", "threads"],
                   "notes": "changes Ra; do before anodize/coating"},
    "polish": {"name": "Polishing / buffing", "thick": (0.0, 0.0),
               "mats": ["al", "steel", "ss", "brass", "copper", "ti", "plastic"],
               "needs": ["aesthetic", "gloss"],
               "mask": ["bores", "threads"],
               "notes": "labour heavy; Ra 0.2–0.4 possible"},
    "powder-coat": {"name": "Powder coating", "thick": (0.06, 0.10),
                    "mats": ["steel", "al", "ss"],
                    "needs": ["corrosion", "aesthetic", "color"],
                    "mask": ["threads", "bores", "fits", "electrical contacts"],
                    "notes": "RAL colours; hides small defects"},
    "zinc-plate": {"name": "Zinc plating", "thick": (0.005, 0.012),
                   "mats": ["steel"], "needs": ["corrosion"],
                   "mask": ["threads", "fits"],
                   "notes": "hydrogen embrittlement risk on high-strength steel"},
    "nickel-plate": {"name": "Nickel plating", "thick": (0.005, 0.020),
                     "mats": ["steel", "brass", "copper", "al"],
                     "needs": ["corrosion", "wear", "aesthetic"],
                     "mask": ["threads", "bores"],
                     "notes": "aluminium needs zincate under-layer"},
    "electroless-nickel": {"name": "Electroless nickel", "thick": (0.005, 0.025),
                           "mats": ["steel", "al", "brass", "copper"],
                           "needs": ["corrosion", "wear"],
                           "mask": ["threads", "bores"],
                           "notes": "uniform coverage in recesses"},
    "chrome": {"name": "Chrome plating", "thick": (0.005, 0.020),
               "mats": ["steel", "brass", "copper", "al"],
               "needs": ["wear", "aesthetic", "gloss"],
               "mask": ["threads", "bores"],
               "notes": "hard chrome for wear; decorative over nickel"},
    "passivation": {"name": "Passivation", "thick": (0.0, 0.0),
                    "mats": ["ss"], "needs": ["corrosion"],
                    "mask": [], "notes": "restores stainless corrosion resistance"},
    "black-oxide": {"name": "Black oxide", "thick": (0.0005, 0.002),
                    "mats": ["steel", "ss"], "needs": ["aesthetic", "corrosion"],
                    "mask": ["threads"],
                    "notes": "oil seal after; low wear resistance"},
    "pvd": {"name": "PVD coating", "thick": (0.001, 0.004),
            "mats": ["steel", "ss", "al", "ti"], "needs": ["wear", "aesthetic", "color"],
            "mask": ["threads", "bores"],
            "notes": "TiN gold, TiAlN; smooth hard coating"},
    "dlc": {"name": "DLC coating", "thick": (0.001, 0.003),
            "mats": ["steel", "ti", "al"], "needs": ["wear", "low-friction"],
            "mask": ["threads", "bores"], "notes": "very low friction; insulating"},
    "ptfe-coating": {"name": "PTFE coating", "thick": (0.010, 0.030),
                     "mats": ["al", "steel", "ss"], "needs": ["low-friction", "corrosion"],
                     "mask": ["threads", "bores"], "notes": "dry-film lubricant"},
    "paint": {"name": "Paint (wet)", "thick": (0.020, 0.050),
              "mats": ["steel", "al"], "needs": ["aesthetic", "color", "corrosion"],
              "mask": ["threads", "bores", "fits"],
              "notes": "primer + top coat"},
    "e-coat": {"name": "E-coat (electrophoretic)", "thick": (0.015, 0.030),
               "mats": ["steel", "al"], "needs": ["corrosion"],
               "mask": ["threads", "bores", "electrical contacts"],
               "notes": "uniform coverage, good hidden areas"},
    "laser-mark": {"name": "Laser marking / engraving", "thick": (0.0, 0.0),
                   "mats": ["al", "steel", "ss", "brass", "copper", "ti", "plastic"],
                   "needs": ["marking"],
                   "mask": [], "notes": "annealed colour on stainless; marks anodize"},
}

MAT_ALIASES = {
    "al": "al", "aluminium": "al", "aluminum": "al", "6061": "al", "6061-t6": "al",
    "al6061": "al", "al7075": "al", "al2024": "al", "al5083": "al", "7075": "al",
    "steel": "steel", "1018": "steel", "1045": "steel", "4140": "steel", "crs": "steel",
    "ss": "ss", "stainless": "ss", "304": "ss", "316": "ss", "17-4": "ss",
    "brass": "brass", "copper": "copper", "cu": "copper", "ti": "ti", "titanium": "ti",
    "plastic": "plastic", "pom": "plastic", "peek": "plastic", "abs": "plastic", "pc": "plastic",
}

CHECKLIST = [
    ("SF-01", "Material compatibility", "anodize = Al only; passivation = SS; zinc = steel"),
    ("SF-02", "Coating build vs fit", "bore − 2t, shaft + 2t"),
    ("SF-03", "Mask threads / bores / contacts", "mask or re-tap"),
    ("SF-04", "Blind holes & drainage", "no trapped solution"),
    ("SF-05", "Cosmetic vs functional faces", "state which faces are visible"),
    ("SF-06", "Edge coverage", "deburr / edge break 0.2–0.5 mm"),
    ("SF-07", "Roughness sequence", "blast before anodize; polish before chrome"),
    ("SF-08", "Hydrogen embrittlement", "high-strength steel → bake-out"),
    ("SF-09", "Colour / appearance sample", "RAL / anodize sample, gloss level"),
    ("SF-10", "Masking cost", "minimise masked areas"),
    ("SF-11", "Regulatory / salt spray", "B117 hours, RoHS, food contact"),
    ("SF-12", "Don't over-specify", "cheapest finish that meets the need"),
]


def _r(x, nd=3):
    return round(float(x), nd)


def _mat(m):
    key = (m or "").strip().lower().replace(" ", "")
    if key not in MAT_ALIASES:
        raise SystemExit(f"unknown material '{m}' (e.g. al6061, steel, ss, brass, ti, plastic)")
    return MAT_ALIASES[key]


def _finish(fid):
    key = (fid or "").strip().lower()
    if key not in FINISHES:
        raise SystemExit(f"unknown finish '{fid}'. Known: {', '.join(FINISHES)}")
    return key


# --------------------------------------------------------------------------
# Calculations
# --------------------------------------------------------------------------

def suggest(material=None, needs=None):
    mat = _mat(material) if material else None
    needs_l = [n.strip().lower() for n in (needs or "").split(",") if n.strip()]
    out = []
    for fid, f in FINISHES.items():
        if mat and mat not in f["mats"]:
            continue
        if needs_l and not all(n in f["needs"] for n in needs_l):
            continue
        out.append({"id": fid, "name": f["name"], "thickness_mm": f["thick"],
                    "needs": f["needs"], "notes": f["notes"]})
    out.sort(key=lambda x: x["thickness_mm"][1])
    return out


def build(finish_id, dim, fit="hole", thick=None):
    """Coating build effect on a dimension."""
    fid = _finish(finish_id)
    f = FINISHES[fid]
    if f["thick"][1] == 0:
        return {"finish": fid, "name": f["name"], "build_mm": 0.0,
                "dimension_mm": _r(dim), "new_dimension_mm": _r(dim),
                "change_mm": 0.0, "notes": "no coating build (surface treatment only)"}
    if thick is None:
        t = (f["thick"][0] + f["thick"][1]) / 2.0
    else:
        t = float(thick)
    fit_l = (fit or "hole").strip().lower()
    if fit_l in ("hole", "bore", "internal"):
        change = -2 * t
        fname = "hole (bore)"
    elif fit_l in ("shaft", "pin", "external"):
        change = 2 * t
        fname = "shaft"
    elif fit_l in ("flat", "face"):
        change = t
        fname = "flat face"
    else:
        raise SystemExit("fit must be hole / shaft / flat")
    return {"finish": fid, "name": f["name"], "fit": fname, "build_mm": _r(t, 4),
            "dimension_mm": _r(dim), "new_dimension_mm": _r(dim + change),
            "change_mm": _r(change, 4),
            "warnings": (["coating build changes the fit — mask or compensate"]
                         if abs(change) >= 0.005 else [])}


def info(finish_id):
    fid = _finish(finish_id)
    return {"id": fid, **FINISHES[fid]}


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def _emit(args, payload, text):
    if getattr(args, "json", False):
        print(json.dumps(payload, indent=2))
    else:
        print(text)


def main(argv=None):
    p = argparse.ArgumentParser(prog="sinbo_surface_finishing.py",
                                description="Sinbo Precision — surface finish selection & build calculators.")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        return sub.add_parser(name, help=help_text, parents=[common])

    s = add("suggest", "suggest finishes for a material and needs")
    s.add_argument("--material", default=None)
    s.add_argument("--needs", default="", help="comma list: corrosion,wear,aesthetic,...")

    s = add("build", "coating build effect on a dimension")
    s.add_argument("--finish", required=True)
    s.add_argument("--dim", type=float, required=True)
    s.add_argument("--fit", default="hole")
    s.add_argument("--thick", type=float, default=None, help="build mm per surface (default mid of range)")

    s = add("mask", "what to mask for a finish")
    s.add_argument("--finish", required=True)

    s = add("info", "details of a finish")
    s.add_argument("--finish", required=True)

    add("checklist", "print the 12-point finish screen")
    add("list", "dump all finish data as JSON")

    args = p.parse_args(argv)

    if args.cmd == "suggest":
        res = suggest(args.material, args.needs)
        if not res:
            _emit(args, [], "no finish matches — try fewer needs or check material")
            return 0
        lines = [f"{r['id']:<18} {r['name']:<28} {r['thickness_mm'][0]*1000:g}–{r['thickness_mm'][1]*1000:g} µm"
                 for r in res]
        _emit(args, res, "Suggested finishes:\n" + "\n".join(lines))
        return 0

    if args.cmd == "build":
        r = build(args.finish, args.dim, args.fit, args.thick)
        txt = f"{r['name']} · build {r['build_mm']*1000:g} µm · {r['fit']} {r['dimension_mm']:g} → {r['new_dimension_mm']:g} mm (Δ {r['change_mm']:+g})"
        if r.get("warnings"):
            txt += "\nWARNING: " + r["warnings"][0]
        _emit(args, r, txt); return 0

    if args.cmd == "mask":
        f = info(args.finish)
        _emit(args, f, f"{f['name']} — mask: " + (", ".join(f["mask"]) if f["mask"] else "nothing special"))
        return 0

    if args.cmd == "info":
        f = info(args.finish)
        _emit(args, f, "\n".join([
            f"{f['name']}",
            f"  thickness: {f['thick'][0]*1000:g}–{f['thick'][1]*1000:g} µm/surface",
            f"  materials: {', '.join(f['mats'])}",
            f"  needs: {', '.join(f['needs'])}",
            f"  mask: {', '.join(f['mask']) if f['mask'] else 'none'}",
            f"  note: {f['notes']}",
        ])); return 0

    if args.cmd == "checklist":
        rows = [f"{i + 1:>2}. {rid:<6} {name:<30} {rule}"
                for i, (rid, name, rule) in enumerate(CHECKLIST)]
        _emit(args, [{"id": a, "check": b, "guideline": c} for a, b, c in CHECKLIST],
              "Sinbo surface finish quick screen\n" + "\n".join(rows))
        return 0

    if args.cmd == "list":
        print(json.dumps(FINISHES, indent=2)); return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())