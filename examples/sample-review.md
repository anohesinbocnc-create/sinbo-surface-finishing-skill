# Example — Sinbo surface finish review

**Input prompt:** "Review the finish on this 6061-T6 housing: anodize Type II clear,
10 µm per surface. It has a Ø10 H7 bore, M4 tapped holes and one cosmetic front face.
The general tolerance is ISO 2768-m. Nobody said whether threads need masking."

**Calculator runs**

```text
$ python3 scripts/sinbo_surface_finishing.py suggest --material al6061 --needs corrosion,aesthetic
anodize2 / bead-blast / polish / powder-coat / e-coat / ...

$ python3 scripts/sinbo_surface_finishing.py build --finish anodize2 --dim 10 --fit hole --thick 0.01
Anodize Type II (sulfuric) · build 10 µm · hole (bore) 10 → 9.98 mm (Δ -0.02)
WARNING: coating build changes the fit — mask or compensate

$ python3 scripts/sinbo_surface_finishing.py mask --finish anodize2
Anodize Type II (sulfuric) — mask: threads, bores, fits, electrical contacts
```

**Output**

## Sinbo surface finish review — housing

Material: 6061-T6 | Finish: Anodize Type II, clear | Build: 0.010 mm/surface
Verdict: **FIX BEFORE RELEASE**

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | WARNING | SF-02 | Ø10 H7 bore becomes Ø9.98 after 10 µm anodize — out of H7 (10.000–10.015) | Mask the bore, or allow 0.025 mm oversize before anodize |
| 2 | WARNING | SF-03 | M4 threads not masked → anodize binds and rounds the thread | Mask threads or specify re-tap after anodize |
| 3 | NOTE | SF-05 | "Cosmetic front face" not marked on the drawing | Mark the face; confirm look on a sample (dye batch varies) |
| 4 | NOTE | SF-09 | "Clear anodize" on 6061 is a natural grey; a sample is needed for colour approval | Provide an approved sample |
| 5 | NOTE | SF-07 | Surface finish before anodize not stated | Bead-blast or as-machined; say which |
| 6 | NOTE | SF-10 | Each masked area adds cost | Minimise masked regions; re-tap instead of tape |

**Cost hint:** masking the bore + threads is the main labour. If the bore can be reamed
after anodize, it may be cheaper to leave it unmasked and re-cut.

> Thickness/colour depend on the anodiser's process — confirm with the finisher.

> AI生成
