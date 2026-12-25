# Scientific Evolution

> **对象契约**：类型=项目入口说明；初衷=说明项目当前起点与阅读顺序；职责=指向当前活跃文档与目录；边界=不替代文书本身，不记录科学结论或运行状态。

## 元目标

见 [CHARTER.md](CHARTER.md)：

> 从空白开始，建设一个能够持续实现科学演化的系统。每一个新的开始都必须有可核验的出处。

## 当前阶段

旧阶段在“科学演化”尚未定义之前形成的治理、账本、状态、裁定与校验结构已从活跃目录删除，仅保留元目标、顶层目录与子项目结构。

以下节点已完成独立上下文 AI 复核并裁定为工程/治理 `PASS`（非外部人类审计）：

| 节点 | 产物 | 裁定 |
|---|---|---|
| N001 定义科学演化 | [DEFINITION.md](DEFINITION.md) | `PASS`（[RESULT](nodes/N001-define-scientific-evolution/RESULT.md)） |
| N002 从定义推出治理 | [GOVERNANCE.md](GOVERNANCE.md) | `PASS`（[RESULT](nodes/N002-governance/RESULT.md)） |
| N003 推出结构职责 | [STRUCTURE.md](STRUCTURE.md) | `PASS`（[RESULT](nodes/N003-structure/RESULT.md)） |

当前没有进行中的节点。项目尚未被证明具备科学演化能力；下一步应按 [GOVERNANCE.md](GOVERNANCE.md) §3 选择首个由真实问题或缺口驱动的节点，先预注册再实施。

## 目录与文档

```text
CHARTER.md         项目元目标与修订原则
README.md          本入口说明
DEFINITION.md      科学演化操作性定义（N001）
GOVERNANCE.md      从定义推出的治理规则（N002）
STRUCTURE.md       顶层目录与子项目职责（N003）
templates/NODE.md  九问节点骨架
nodes/N001-define-scientific-evolution/  定义节点：预注册、案例集、复核、结果
nodes/N002-governance/                  治理节点：预注册、复核、结果
nodes/N003-structure/                   结构节点：预注册、复核、结果
qlib/                        子项目（固定 commit；角色 UNKNOWN，见 STRUCTURE.md）
nautilus_trader/             子项目（固定 commit；角色 UNKNOWN，见 STRUCTURE.md）
scientific_evolution_pilot/  子项目（固定 commit；已发生 PR001 证据载体）
```

## 阅读顺序

`CHARTER.md` → `DEFINITION.md` → `GOVERNANCE.md` → `STRUCTURE.md` → 各节点 `PREREGISTRATION.md` / `RESULT.md` / `REVIEW.md`。
