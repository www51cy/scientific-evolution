# N067 复核后修订记录

> **对象契约**：类型=复核后修订记录；初衷=记录 N067 独立复核（1/1 轮 I1，`PARTIAL`）发现的修正与委方关于模板九问的反馈整合；职责=保留旧/新状态、依据与可比状态；边界=不改 CHARTER/DEFINITION/GOVERNANCE/HANDOFF/BASELINE/网络/历史/旧复核对象；复核预算 1/1 已用尽，修订后未追加第二轮独立复核，N067 工程/治理维持 `PARTIAL`，科学/经验 `N/A`。

## 1. 复核对象与依据

- 复核记录：`nodes/N067-research-manager-inheritance-criteria/REVIEW.md#sha256:56f89c1654eb55f0b261f15cbf0852b79bb900d6989190467c4cb4b6da274506`（对象提交 `4604eacae3011347cc837f0f022b0ec9340717cc`）。
- 复核裁定：`PARTIAL`（4 MINOR、2 NOTE；实质内容/角色卡回链/保护文件/四项检查通过）。
- 复核预算：1/1 已用尽；本修订后未再复核。

## 2. 逐项修订（旧 `4604eac...` → 本修订）

1. **MINOR-1 关系类型出处误引** → `AGENTS.md` 新节改为“按 `PROJECT_MAP.md` §3 的 E/D/I/N 关系类型与 `GOVERNANCE.md` §6.3 关系证据规则”；`PREREGISTRATION.md` 同步更正（原 PREREG 旧 sha `cc2d1bff34e7aee0d2bdb53270e4f984521aa05463703cb6b3d9c59d08de30a5` → 新 sha `48d19a5a3b6d78fa7171dd49b9faae3add83a5f2e472c6352cdbfcc4915223e5`）。
2. **MINOR-2 RESULT §2 陈旧标题** → 更新后的 `RESULT.md` §2 标题删除“（产品提交待固定）”。
3. **MINOR-3 PREREG 叙述短哈希** → `PREREGISTRATION.md` “固定引用（均在 `30594f...`）”改为完整 `30594f7371e80eaa3e0fdf15c27410ee776f83b8`；并补外部参考 `chatgpt_asm/AGENTS.md` SHA-256 `6c0ea4e2fd66cf4fb9e22b74c7e586cb5b68340c3069bd60129277259c93f46b`（NOTE-5）。
4. **MINOR-4 CURRENT 状态不一致** → 更新后的 `CURRENT.md` 第62行与状态表/README N067 统一为最终 `PARTIAL`（1/1 复核 PARTIAL，4 MINOR 修订未再复核，不签发 PASS；科学/经验 `N/A`）。
5. **NOTE-6 方法资产条文重复 + 委方模板九问反馈** → `AGENTS.md` 新节将重复的方法资产条文改为“按本文件后方「科研方法继承」执行，不在本节重复条文”；五问段新增“与模板的关系”：五问是方向裁决前实质思考判据，不新增表格/字段/管理流程；实质回答落在 `templates/NODE.md` 九问骨架对应字段（§1 起因/出处与承继、§2 目标、§4 预注册/对问题本身的反证、§8 认识变化、§9 能力增量/下一步），不得以填满模板、流程闭合或文档增量代替五问实质回答。
6. **旧/新 AGENTS 哈希**：旧 `4604eac...:AGENTS.md#sha256:8c964bf6c0f53d0f557818413a005cc640a3aee0af659aa0a7426aa774d5e07f` → 新 `852c07c2804c0b997306c373d1f8c04b1528f9e8ae6deb93732dcb29cd79f4f1`；`bots/research-manager.md` 未改（`1ebaa318...`）。

## 3. 保留与复评

- 旧提交 `4604eac...`、旧 AGENTS/PREREG/RESULT/CURRENT/README 保留于 git 历史；bots/角色卡/其他保护文件（CHARTER/DEFINITION/GOVERNANCE/HANDOFF/BASELINE/STRUCTURE/网络/历史/子项目）未改。
- 按 1/1 复核预算未追加第二轮独立复核；N067 工程/治理 `PARTIAL`，科学/经验 `N/A`；五问/线判据实际执行效果待后续节点与审计检验。
- 复评触发：后继新工作包（新预注册+新复核预算）可复核修订后 AGENTS/角色卡或检验五问/线继承在后续方向裁决中的实际使用；发现新错误按 `GOVERNANCE.md` §6.2 再修订保留旧版。
