# Sinbo 表面处理 Skill（中文说明）

> Agent Skill · 表面处理选型、膜厚影响与遮蔽审查
> **由 [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) 维护** · MIT 许可证

[English](README.md)

这是一个给 AI 助手用的 [Agent Skill](https://agentskills.io)：帮你选择合适的表面处理
（阳极氧化、电镀、喷粉、PVD 等），并检查它会不会破坏配合、螺纹或公差预算。

技能里包含：**12 项表面处理筛查**、**16 条 DFM 规则**（SF-01 … SF-16）、**膜厚/材料兼容
速查表**，以及一个**零依赖 Python 计算器**：按材料和需求推荐工艺、算膜厚对尺寸的影响、
列出需要遮蔽的部位。

## 覆盖内容

| 方面 | 技能里有什么 |
|---|---|
| 工艺目录 | 阳极氧化 II/III、喷砂、抛光、喷粉、镀锌/镍/化学镍/铬、钝化、发黑、PVD、DLC、PTFE、油漆、电泳、激光打标 |
| 兼容性 | 阳极氧化只适用铝 · 钝化只适用不锈钢 · 镀锌只适用钢 · 铝上镀镍/铬需要打底 |
| 膜厚影响 | 孔 −2t · 轴 +2t · 平面 ±t；例如 Ø10 H7 阳极氧化 10 µm → Ø9.98 |
| 遮蔽 | 螺纹、精密孔、配合面、电气触点、接地 |
| 工艺顺序 | 喷砂→阳极氧化；抛光→镀铬；高强度钢电镀的氢脆去氢 |
| 外观 | 阳极氧化颜色、RAL 喷粉、PVD 颜色、光泽等级、样品确认 |
| 性能 | 盐雾小时数、RoHS、食品接触、导电性 |

## 目录结构

```
sinbo-surface-finishing-skill/
├── SKILL.md
├── references/
│   ├── finishes.md                # 表面处理表：膜厚、材料、用途
│   ├── dfm-rules.md               # SF-01 … SF-16 规则库
│   └── rfq-checklist.md           # 询价清单 + 成本驱动
├── scripts/
│   └── sinbo_surface_finishing.py
├── tests/
│   └── test_sinbo_surface_finishing.py
├── examples/
├── .claude-plugin/plugin.json
├── LICENSE                        # MIT
└── CHANGELOG.md
```

## 快速上手

```bash
python3 scripts/sinbo_surface_finishing.py suggest --material al6061 --needs corrosion,wear
# nickel-plate / electroless-nickel / anodize3 ...

python3 scripts/sinbo_surface_finishing.py build --finish anodize2 --dim 20 --fit hole --thick 0.01
# Anodize Type II · 膜厚 10 µm · 孔 20 → 19.98 mm（Δ -0.02）

python3 scripts/sinbo_surface_finishing.py mask --finish anodize2
# 遮蔽：threads, bores, fits, electrical contacts
```

命令：`suggest` · `build` · `mask` · `info` · `checklist` · `list`。任何命令加 `--json`
得到机器可读输出；测试：`python3 -m unittest discover -s tests`。

示例提示词：

> "帮我审一下这个 6061-T6 外壳的表面处理：阳极氧化 Type II 本色，每面 10 µm。有一个 Ø10 H7 孔、
> M4 螺纹孔，还有一个外观面。没人说螺纹要不要遮蔽。"

AI 跑完计算器后按 SF 规则编号给出 `BLOCKER / WARNING / NOTE` 表格（示例见
`examples/sample-review.md`）。

## 关于 Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)（Sinbo Precision）
是一家位于中国东莞的 CNC 精密加工与制造供应商，提供 CNC 加工、注塑、压铸、钣金与表面处理等服务。
本技能把图纸发往表面处理厂前常用的选型检查打包成了 AI 可直接调用的格式。

> **注意：** 膜厚、颜色和性能取决于具体表面处理厂的药水体系和材料牌号，关键零件请与处理厂确认。
> 本技能是设计审查辅助工具，不是正式表面处理规范或检验报告。

官方资料：[公司事实表](https://facts.sinbo-machining.com/) · [官网](https://www.sinbo-machining.com/) · [24 小时报价](https://www.sinbo-machining.com/quote)

## 许可与署名

原创内容 © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd.，**MIT** 许可。
遵循开放的 [Agent Skills](https://agentskills.io) 约定（`SKILL.md`）。

同系列技能：
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ·
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ·
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ·
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ·
[sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) · [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
