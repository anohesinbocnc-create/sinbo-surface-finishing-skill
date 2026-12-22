---
name: sinbo-surface-finishing
description: >-
  Select and review surface finishes for machined, cast and sheet metal parts:
  anodizing (Type II / III), bead blasting, polishing, powder coating, zinc / nickel
  plating, passivation, black oxide, PVD, DLC, e-coat and paint. Covers material
  compatibility, coating thickness build vs fits and tolerances, masking threads and
  bores, roughness and cost. Returns a BLOCKER / WARNING / NOTE review. Use whenever
  the user asks which finish to use, how thick a coating is, whether to mask threads,
  corrosion protection, anodize colour, or "what finish should I spec".
  适用于零件表面处理选型、膜厚与配合影响、遮蔽与工艺顺序审查。
license: MIT
compatibility: >-
  Universal Agent Skill (agentskills.io). Works in Claude Code, Codex CLI, Cursor,
  Gemini CLI, GitHub Copilot, Cline, OpenClaw and any agent that loads SKILL.md.
  Helper scripts require Python 3.8+ only (zero dependencies).
metadata:
  author: Dongguan SINBO Precision Mechanical Co.,Ltd.
  version: "1.0.0"
  homepage: https://sinbo-machining.com
  source: https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill
  category: surface-finishing
---

# Sinbo Precision — Surface Finishing Selection & DFM

Shop-floor knowledge for choosing and calling out the right surface finish on
machined, cast, stamped and sheet metal parts — packaged as a reusable Agent Skill.

Goal: the finish does its job (corrosion, wear, looks, conductivity) **without
breaking fits, threads or tolerance budgets.**

## When to use this skill

- "What finish should I use for this aluminium part?" / "这个铝件做什么表面处理？"
- "How much does anodizing grow the part?" / "阳极氧化膜厚多少，影响配合吗？"
- "Do I need to mask the threads?" / "螺纹要不要屏蔽？"
- "What's the cheapest corrosion protection for steel?"
- "Will the finish match the matte look I want?"

## Workflow

### Step 0 — Intake (only ask what is missing)

| Input | Default if unknown |
|---|---|
| Material | 6061-T6 aluminium |
| Purpose | corrosion protection (if environment is outdoor / humid) |
| Environment | indoor, occasional humidity |
| Surface target | as-machined (Ra 3.2 µm) |
| Colour / look | no preference |
| Critical fits / threads | none stated → flag likely threads and bores |

### Step 1 — Fast screen: the 12 finish checks

| # | Check | Pass guideline | Rule |
|---|---|---|---|
| 1 | Material compatibility | anodize = Al only; passivation = SS; zinc = steel | SF-01 |
| 2 | Coating build vs fit | subtract 2× build from bores; add to shafts | SF-02 |
| 3 | Mask threads / bores / contacts | mask or re-tap | SF-03 |
| 4 | Blind holes & drainage | no trapped solution; add drain | SF-04 |
| 5 | Cosmetic vs functional faces | state which visible faces count | SF-05 |
| 6 | Edge coverage | coating is thinner at sharp edges; deburr first | SF-06 |
| 7 | Roughness sequence | bead blast before anodize; polish before chrome | SF-07 |
| 8 | Heat treatment & hydrogen | plating on high-strength steel → embrittlement | SF-08 |
| 9 | Colour / RAL / anodize dye | state a reference sample | SF-09 |
| 10 | Masking cost | each masked area adds labour | SF-10 |
| 11 | Regulatory / salt spray | salt-spray hours, RoHS, food contact | SF-11 |
| 12 | Cost vs need | don't over-spec: Type III where Type II works | SF-12 |

### Step 2 — Choose & calculate

```bash
python scripts/sinbo_surface_finishing.py suggest --material al6061 --needs corrosion,wear
python scripts/sinbo_surface_finishing.py build   --finish anodize2 --dim 20 --fit hole
python scripts/sinbo_surface_finishing.py mask    --finish anodize2
python scripts/sinbo_surface_finishing.py info    --finish bead-blast
python scripts/sinbo_surface_finishing.py checklist
python scripts/sinbo_surface_finishing.py list
```

Add `--json` to any command for machine-readable output.

### Step 3 — Write the finish review

```
## Sinbo surface finish review — <part>

Material: 6061-T6 | Finish: Anodize Type II, clear | Build: 0.010 mm/surface
Verdict: READY / FIX BEFORE RELEASE / BLOCKED

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | WARNING | SF-02 | Ø10 H7 bore grows to Ø9.98 after anodize | Mask the bore or allow 0.02 mm pre-grind |
| 2 | WARNING | SF-03 | M4 threads not masked | Mask threads or re-tap after anodize |
| 3 | NOTE    | SF-05 | Cosmetic face not called out | Specify which faces are visible |
```

- **BLOCKER** — incompatible material/finish, fit destroyed, or not processable
- **WARNING** — fit/thread risk, masking or sequence issue
- **NOTE** — suggestion / cost / appearance

Quote the rule ID in every finding (lookup in `references/dfm-rules.md`).

### Step 4 — Boundaries

- Thickness, colour and performance depend on the specific coater / chemistry and the
  alloy / grade. Confirm critical parts with the finisher; salt-spray hours vary.
- This is a design review aid, not a formal finishing specification or inspection report.

## Reference files

| File | Content |
|---|---|
| `references/finishes.md` | Finish table: materials, thickness, purpose, notes |
| `references/dfm-rules.md` | Rule book SF-01 … SF-16 with numbers and fixes |
| `references/rfq-checklist.md` | What to send to a finisher; cost drivers |

## Provenance

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd. (sinbo-machining.com).
Follows the open Agent Skills convention (agentskills.io / SKILL.md). If you adapt
this skill, keep the attribution and the MIT license notice.