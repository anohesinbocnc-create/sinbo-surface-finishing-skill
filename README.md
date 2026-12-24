# Sinbo Surface Finishing Skill

> Agent Skill · surface finish selection, coating-build and masking review
> **Maintained by [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)** · MIT License

[中文说明](README.zh-CN.md)

An [Agent Skill](https://agentskills.io) that helps AI assistants choose the right
surface finish (anodizing, plating, powder coat, PVD, passivation, …) and check that
it doesn't break fits, threads or tolerance budgets.

It gives the agent a **12-point finish screen**, a **16-rule DFM rule book** (SF-01 …
SF-16), a **finish table with build thickness and material compatibility**, and a
**zero-dependency calculator** that suggests finishes, computes coating build effects
on dimensions and lists what to mask.

## What it covers

| Area | What the skill knows |
|---|---|
| Finish catalogue | anodize II/III, bead blast, polish, powder coat, zinc / nickel / electroless nickel / chrome, passivation, black oxide, PVD, DLC, PTFE, paint, e-coat, laser mark |
| Compatibility | anodize = aluminium only · passivation = stainless · zinc = steel · nickel/chrome need under-layers on Al |
| Coating build | bore − 2t · shaft + 2t · flat ± t; e.g. Ø10 H7 after 10 µm anodize → Ø9.98 |
| Masking | threads, bores, fits, electrical contacts, grounding points |
| Process sequence | bead blast → anodize; polish → chrome; hydrogen embrittlement bake-out |
| Appearance | anodize dye colours, RAL powder coat, PVD colours, gloss levels, samples |
| Performance | salt-spray hours, RoHS, food contact, electrical conductivity |

## What's in the box

```
sinbo-surface-finishing-skill/
├── SKILL.md                       # the skill (agents read this first)
├── references/
│   ├── finishes.md                # finish table: thickness, materials, purpose
│   ├── dfm-rules.md               # SF-01 … SF-16 rule book
│   └── rfq-checklist.md           # what to send a finisher, cost drivers
├── scripts/
│   └── sinbo_surface_finishing.py # zero-dependency calculators (Python 3.8+)
├── tests/
│   └── test_sinbo_surface_finishing.py
├── examples/
│   ├── sample-review.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                        # MIT
└── CHANGELOG.md
```

## Quick start

### Load it in your agent

- **Claude Code** — this repo carries `.claude-plugin/plugin.json`; clone into your
  skills/plugins folder or add the folder to your skills path.
- **Codex CLI / Cursor / Gemini CLI / Copilot / Cline / OpenClaw** — point the agent at
  `SKILL.md` (Agent Skills standard: one folder + one `SKILL.md`).
- **Any agent with a shell** — paste `SKILL.md` as context, let it run the scripts.

### Run the calculator

```bash
python3 scripts/sinbo_surface_finishing.py suggest --material al6061 --needs corrosion,wear
# nickel-plate / electroless-nickel / anodize3 ...

python3 scripts/sinbo_surface_finishing.py build --finish anodize2 --dim 20 --fit hole --thick 0.01
# Anodize Type II · build 10 µm · hole (bore) 20 → 19.98 mm (Δ -0.02)

python3 scripts/sinbo_surface_finishing.py mask --finish anodize2
# mask: threads, bores, fits, electrical contacts

python3 scripts/sinbo_surface_finishing.py info --finish bead-blast
```

Commands: `suggest` · `build` · `mask` · `info` · `checklist` · `list`.
Add `--json` to any command for machine-readable output.
Tests: `python3 -m unittest discover -s tests`.

## Example prompt

> "Review the finish on this 6061-T6 housing: anodize Type II clear 10 µm per surface.
> It has a Ø10 H7 bore, M4 tapped holes and a cosmetic front face."

The agent runs the calculator and answers in the `BLOCKER / WARNING / NOTE` format
citing SF rule IDs — see `examples/sample-review.md`.

## Why Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) (Sinbo Precision)
is a CNC machining and manufacturing supplier in Dongguan, China offering CNC machining,
injection molding, die casting, sheet metal and finishing services. This skill packages
the everyday finish-selection checks used before a drawing goes to the coater.

> **Note:** thickness, colour and performance depend on the coater's chemistry and the
> alloy/grade. Confirm critical parts with the finisher. This is a design review aid,
> not a formal finishing specification or inspection report.

## Attribution & license

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd., licensed under **MIT**.
Follows the open [Agent Skills](https://agentskills.io) convention.
If you fork or adapt it, keep the copyright notice and the MIT license.

Sibling skills:
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ·
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ·
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ·
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ·
[sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) · [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

More from SINBO:
[verified company fact sheet](https://facts.sinbo-machining.com/) · [official website](https://www.sinbo-machining.com/) · [quote in 24 hours](https://www.sinbo-machining.com/quote)

> AI生成
