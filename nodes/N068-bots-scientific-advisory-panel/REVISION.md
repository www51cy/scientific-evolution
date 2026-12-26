# N068 复核后修订记录

> **对象契约**：类型=复核后修订记录；初衷=记录 N068 独立复核（1/1 轮 I1，`PARTIAL`）发现的 6 MINOR/3 NOTE 修订；职责=保留旧/新状态、依据与可比状态；边界=不改项目规范/历史/旧复核对象；复核预算 1/1 已用尽，修订后未追加第二轮独立复核，N068 工程/治理维持 `PARTIAL`，科学/经验 `N/A`。

## 1. 复核对象与依据

- 复核记录：`nodes/N068-bots-scientific-advisory-panel/REVIEW.md#sha256:b609671bf64c2bd21ca45277171f7bfcc591b7adb0a8512bb06de0f959f2adaf`（对象提交 `4def297d2167f2609d90ff00bdc1c5de2967617e`）。
- 复核裁定：`PARTIAL`（6 MINOR、3 NOTE；核心目标/证据/保护文件/四项检查通过）。
- 复核预算：1/1 已用尽；本修订后未再复核。

## 2. 逐项修订（旧 `4def297...` → 本修订）

1. **MINOR-1 角色卡字面 E6b/I2** → `bots/scientific-advisory-panel.md`（旧 `e7608222...` → 新 `e3d299679d43447224c30478cd3d1756111bad3132112b44a4a6257babd38372`）改“不证明本项目权威文档所定义的科学能力、自主性或验证等级”。
2. **MINOR-2 STRUCTURE/bots README 未同步复合卡** → `STRUCTURE.md`（旧 `3e21b3d9...` → 新 `e16c0526e2a0ecd13d070867c69daeae3f2bd6f4f7e47749bfa08549303ec85c`）§2.5 列入复合组合角色卡；`bots/README.md`（旧 `f0792a7c...` → 新 `2f8c586bbdbc12fa88f16663c4b3e1cc5c4f195dec9f1f77b0b42320c978198d`）改“提供单角色职责卡与复合组合角色卡”。（预注册原说不改 STRUCTURE，属复核后修订并记录，未改 §2.1–2.4。）
3. **MINOR-3 默认模式与指派规则张力** → 面板卡改为“获指派/选用后的默认…角色组合”“本卡不构成角色指派或写入授权”；使用说明明确未获指派按 AGENTS/HANDOFF 只读。
4. **MINOR-4 机制适配/冲突清单** → 第5步补本仓库适配（脚本/网络/检查器/状态/提交证据链）；冲突清单加 `STRUCTURE.md`；权限边界补“不替代独立复核，科学/经验裁定仍按治理独立复核程序”。
5. **MINOR-5 RESULT §2 标题** → 更新后的 `RESULT.md` 删“（产品提交待固定）”。
6. **MINOR-6 CURRENT 第62行状态** → 更新后的 `CURRENT.md` 与状态表/README 统一为 N068 最终 `PARTIAL`（1/1 复核 PARTIAL，6 MINOR 修订、3 NOTE 记录未再复核，不签发 PASS；科学/经验 `N/A`）。
7. **NOTE-7/8/9**：预注册描述差异记录为事实/边界无缺口；第6步已补不替代独立复核；用户 G 外部原文未入库哈希，保留为待补证（不把转述当原文固定证据）。

## 3. 保留与复评

- 旧提交 `4def297...`、旧面板卡/README/STRUCTURE/RESULT/CURRENT 保留于 git 历史；bots README/角色组合卡/STRUCTURE 修订记录如上；CHARTER/DEFINITION/GOVERNANCE/AGENTS/HANDOFF/BASELINE/网络/历史/子项目未改。
- 按 1/1 复核预算未追加第二轮独立复核；N068 工程/治理 `PARTIAL`，科学/经验 `N/A`；组合角色实际效果待后续窗口/审计检验；G 组合未证明 E6b/I2/自主闭环。
- 复评触发：后继新工作包（新预注册+新复核预算）可复核修订后角色卡/STRUCTURE 或评估组合角色实际使用效果；发现新错误按 `GOVERNANCE.md` §6.2 再修订保留旧版。
