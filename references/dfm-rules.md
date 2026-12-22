# Sinbo Precision — Surface Finishing DFM Rule Book

Rule IDs `SF-01` … `SF-16`. Shop defaults for common coatings and finishes on machined,
cast and sheet metal parts. Confirm critical cases with the finisher.

**Severity scale:** `BLOCKER` = incompatible or unprocessable ·
`WARNING` = fit / thread / sequence risk · `NOTE` = cost / appearance suggestion.

---

### SF-01 — Material compatibility

| Finish | Works on |
|---|---|
| Anodize (II / III) | aluminium alloys only |
| Passivation | stainless steel only |
| Zinc plating | steel (carbon / alloy) |
| Black oxide | steel / stainless (different chemistry) |
| Nickel / chrome | steel, copper alloys; aluminium needs zincate under-layer |
| PVD / DLC | steel, stainless, aluminium, titanium — not plastics |
| Powder coat / paint | most metals (conductivity gone → mask grounding points) |

- Don't call out anodize on steel or zinc plating on stainless.
- **Fix:** pick the finish that matches the base metal; or add an under-layer.

### SF-02 — Coating build vs fits and tolerances

- Coating grows **per surface**. For a cylinder:

| Fit feature | Dimension change after coating of build **t** |
|---|---|
| Bore / hole | **− 2 t** (diameter decreases) |
| Shaft | **+ 2 t** (diameter increases) |
| Flat face | ± t per face |

- Example: Ø10 H7 bore (10.000–10.015) + anodize 0.01 mm/surface → Ø9.980 — out of H7.
- **Fix:** mask precision bores; or allow oversize pre-grind; or use a thinner finish.
- Loose tolerances (ISO 2768-m) usually absorb a thin coating; H7/H6 fits cannot.

### SF-03 — Masking threads, bores and contacts

Mask (or re-cut) after coating:

- threaded holes — anodize/powder coat will bind the thread
- precision bores / bearing seats / dowel holes
- electrical contact / grounding points
- mating faces that must stay flat

If threads are not masked: **re-tap after coating**; if bores not masked: **re-bore**.
Each adds cost and lead time — state the masking plan on the drawing.

### SF-04 — Drainage and blind holes

- Coating baths trap liquid in blind holes → corrosion, spots, poor coverage.
- Add a drain hole or specify power-off / blow-out / spun.
- Deep slots and internal channels: confirm coverage.
- **Fix:** add a small drain at the bottom of pockets (if possible).

### SF-05 — Cosmetic vs functional faces

- State which faces are visible/cosmetic and what look is required (e.g. uniform matte).
- Anodize reveals alloy segregation, porosity and tool marks on cosmetic faces.
- Powder coat hides small defects (forgiving); glossy anodize / chrome shows everything.
- **Fix:** mark cosmetic faces on the drawing; quantify with a sample.

### SF-06 — Edge coverage and sharp edges

- Coating is **thinner on sharp edges** (powder/plating build pulls away from edges).
- Deburr / edge break 0.2–0.5 mm before coating; sharp edges also chip powder.
- **Fix:** break edges; spec edge radius for "soft" feel on coated parts.

### SF-07 — Roughness sequence

- Sandblast / bead blast **before** anodize or coating — the texture survives.
- Polish **before** chrome / glossy finish — the finish won't hide scratches.
- Anodize slightly increases rough feel; colour may look different on bead-blasted Al.
- **Fix:** state roughness before and after; sequence matters.

### SF-08 — Heat treatment and hydrogen embrittlement

- Electroplating (zinc, chrome) on high-strength steel (> ~1000 MPa / HRC 32+)
  can cause **hydrogen embrittlement** → bake per ASTM B850 / ISO 9587. 
- Hardened / carburized parts: confirm the finishing sequence and bake-out.
- Don't plate hardened thin features unless required.
- **Fix:** note the heat treatment and ask the finisher for a bake-out.

### SF-09 — Colour / appearance reference

- Give a standard: RAL / Pantone (paint, powder), anodize colour sample, or a part
  sample (first-article sample approval).
- Batch-to-batch variation is normal for anodize dyeing (dye lots), especially dark
  colours (black, blue, red).
- **Fix:** agree a physical approved sample and tolerances (gloss level, colour ΔE).

### SF-10 — Masking cost

- Each masked area = manual labour (tape plugs, lacquer, silicone masks).
- More masking = higher cost than the coating itself in some cases.
- **Fix:** minimise masked regions; use one finish per visible family.

### SF-11 — Regulatory and performance specs

- Salt-spray hours (e.g. ASTM B117 96 h / 500 h) — state the requirement if outdoor.
- RoHS / REACH / food contact (FDA / EU 10/2011) / medical biocompatibility.
- Electronics: must remain conductive at grounding points (mask or laser-mark after).
- **Fix:** state the required standard and test; don't assume it.

### SF-12 — Don't over-specify

- Type III hard anodize only where wear matters — Type II is cheaper.
- Mirror polish only on optical / cosmetic faces.
- PVD / DLC only where friction / wear pays for them.
- **Fix:** one finish per functional requirement; as-machined is free.

### SF-13 — Post-treatment sealing / oiling

- Anodize is usually sealed (hot water / nickel acetate) — state clear vs dyed.
- Black oxide needs oil / wax sealing for corrosion.
- Passivation needs clean rinsing; stains from dried acid.
- **Fix:** note any sealing / oil / bake steps.

### SF-14 — Rework and stripping

- Stripping anodize removes colour but needs re-machining for pitting; possible once.
- Stripping powder coat can damage surface; re-blast before recoat.
- **Fix:** specify acceptable rework, or plan for one-time.

### SF-15 — Finish and tolerance stack-up

- A coating on a mating feature changes the fit: include its build in tolerance
  stack-ups (worst case / RSS).
- If both sides coated, the gap changes by 2 × t per side.
- **Fix:** add coating thickness to the stack; or mask fits.

### SF-16 — Substrate condition

- Scratches, tool marks and porosity survive coating (and are amplified by gloss).
- Welded areas may show through anodize (different alloy fillers — use same alloy GMaw).
- **Fix:** use a paint/powder coat if defects are likely; or specify substrate prep.

---

## Quick finish picker

| Need | First choice | Also consider |
|---|---|---|
| Aluminium corrosion + colour | Anodize Type II | powder coat |
| Aluminium wear resistance | Anodize Type III | DLC / PTFE |
| Steel corrosion, cheap | Zinc plating | black oxide + oil |
| Steel wear + hardness | PVD / DLC | hard chrome |
| Stainless corrosion | Passivation | electropolish |
| Decorative glossy metal | Chrome / nickel | polish + clear |
| Low friction | DLC / PTFE | anodize no |
| Colour match | Powder coat (RAL) | paint |
| Electrical contact | no coating (or mask) | gold / nickel flash |

> AI生成
