# N066 结果：`bots/` 角色卡与项目规范分离（角色定义不承载项目特有规范）

> **对象契约**：类型=结构/角色卡修订节点结果；初衷=回应委方 2026-12-26 消息：角色定义不应包含项目特有规范/术语/裁定原则（这些属于权威规范文档）；职责=记录修订、证据、立场与裁定；边界=不改 CHARTER/DEFINITION/GOVERNANCE/AGENTS/HANDOFF/BASELINE/历史/网络/裁定；不建平台/自动派发；不删除旧记录（旧版保留 git 历史）。

## 1. 预注册与固定版本

- 预注册提交：`2d8651102c7792c645b521933d6f8126cbb73dc5`；预注册：`2d8651102c7792c645b521933d6f8126cbb73dc5:nodes/N066-bot-role-card-separation/PREREGISTRATION.md#sha256:c746465dda5ce47d35fc2e7d02caa5c8b7bd621d6b7887baa5c216cce09607f2`。
- 固定源提交：`a92ecce34298e3945b7969b16019fb5208e58216`。
- 产品/工程提交：`3309e200827ed7f11b2f61e2d4547e4318bb0ce5`。
- 阶段状态：`PENDING`（待 1 轮独立复核）。

## 2. 实施摘要与固定引用（产品提交待固定）

- `bots/README.md`：`3309e200827ed7f11b2f61e2d4547e4318bb0ce5:bots/README.md#sha256:32bcedcf6637ada41f5d21edd94efd8c65a3dfe6de3c967797c00bb58bac4620`
- `bots/research-manager.md`：`3309e200827ed7f11b2f61e2d4547e4318bb0ce5:bots/research-manager.md#sha256:ed75192adbe75dd4b6dc92ce99293c5f4bc779b94f6f80498f5fc69e58f18b8d`
- `bots/reviewer.md`：`3309e200827ed7f11b2f61e2d4547e4318bb0ce5:bots/reviewer.md#sha256:ea1c29d07a10fe72ea8cfc5a677dda575c2764bf269c919a6a9191512cd469d1`
- `bots/constructor.md`：`3309e200827ed7f11b2f61e2d4547e4318bb0ce5:bots/constructor.md#sha256:e8bdc6ee7e6f30bbb02016b8a8bc04474e75b2186119a1a85364bef65a390638`
- `STRUCTURE.md`：`3309e200827ed7f11b2f61e2d4547e4318bb0ce5:STRUCTURE.md#sha256:60b2d82066477c3f5107a2f68dd9dfc41367f87f6976093a947bd2f5f30d0ffb`

修订要点：
- 删除角色卡中复制的项目特有规范/术语/阈值（E6b、I2/I1 分级、A/B/C 三线、E1–E6、GAP-0x、MW-001、阴性/拒绝性具体规则、文档 MINOR 不阻断等）；改为“项目目标/定义/术语/判据/预算/裁定规则一律从 `CHARTER/DEFINITION/GOVERNANCE/AGENTS/HANDOFF`、模板与固定节点记录读取；角色卡不定义/不复制/不替代规范；冲突以规范为准”。
- 保留通用角色职责：科研经理（状态理解、成果评审、问题/风险识别、候选比较与选择/理由、协调核验、如实报告、证据规范、一般禁止）；复核者（只读固定对象、声明独立性、按给定判据独立核验/复现、报告发现、不改写证据、按项目预算/程序）；构造窗口（按治理预注册→实施→固定证据→决策留痕→自检→消费复核→交接、不自我复核、保留旧记录、不静默改历史）。
- `STRUCTURE.md` §2.5 增补“角色卡只定义角色职责，不承载/不复制项目规范”。

## 3. 验证

- `python3 -B tools/check_docs.py` → OK。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- `python3 -B science/network/query.py validate` → `OK: network valid (85 nodes, 115 edges, 8 branches)`。
- `python3 -B -m unittest science.network.test_network -q` → 20 tests OK。
- 未改 CHARTER/DEFINITION/GOVERNANCE/STRUCTURE §2.1–2.4/AGENTS/HANDOFF/BASELINE/历史/网络/handoffs/子项目；旧版角色卡保留于 git 历史。

## 4. 边界与未证明事项

- 本节点只改角色卡与 STRUCTURE §2.5 措辞；不改变项目规范、目标、裁定、预算、权限或既有节点状态；不证明科学能力/E6b/I2/自主闭环。
- 角色卡实际效果仍待后续窗口使用与审计检验；本次为结构/文档修订，科学/经验 `N/A`。
- 独立复核尚未进行。

## 5. 结果裁定（待独立复核）

- 工程/治理验收：`PENDING`（待 1 轮独立上下文 AI 复核）。
- 科学/经验裁定：`N/A`（结构/角色定义节点）。
- 复核轮次与预算核对：0 / 1（待复核）。
- 内部一致与外部/经验有效性分开：文档/结构/检查一致为工程证据。

## 6. 认识变化与对现行规则影响

- 认识变化：角色定义与项目规范分离——角色卡只定义“做什么”，项目特有的目标/定义/判据/规则由权威文档承载；避免角色卡复制规范造成僵化、滞后或把项目规则误当通用角色。
- 对现行规则影响：`维持暂定`；不修改正式规范；角色卡本身可修订。
- 修订记录：无（预注册/旧记录未改；旧卡保留于 git 历史）。

## 7. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费委方 2026-12-26 消息、N065 角色卡、项目规范文档。
- 改变的决定：把项目规范从角色卡剥离，角色卡只保留角色职责与权威文档回链；不改变项目规范本身。
- 失败拒绝条件：若角色卡仍复制/覆盖项目规范或删空职责，则拒绝并保留记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N065；来源：委方 2026-12-26 消息；`line_transition`：`none`。

## 8. 能力增量、目标距离与下一步

- 能力增量：角色卡去规范重复 + STRUCTURE 措辞；未新增科学能力/网络/平台。
- 目标距离：E6b `partial`；I2 未执行；GAP-01 未开始；MW-001 `RECORDED`；未证明自主持续闭环。
- 下一步出处：若复核 PASS，后继按角色卡+权威文档执行；随后优先按 N064 结果执行 `query.py validate` 9 类漏检修复/限定（另立预注册）。不自动执行。
