# N069 结果：修复 `query.py validate` 已实证的 9 类漏检（九问节点）

> **对象契约**：类型=工程/验证节点；初衷=执行 N064 实证结果/N064 审计 §7.3 的下一步——修复 `query.py validate` 漏检的 9 类损坏，并以正反例与历史快照回归验证；职责=按九问预注册记录实施、结果、裁定与边界；边界=不改网络数据/CHARTER/DEFINITION/GOVERNANCE/HANDOFF/BASELINE/历史节点/子项目；不把修复/测试通过当科学能力/E6b/自主证明。

## 1. 起因（为什么上一步会产生这一步）

- 出处：N064（AI 位置自选受控研究，工程 `PARTIAL`、科学 `SUPPORTED_LIMITED`）实测 `query.py validate` 检出 V1–V12 但漏检 9 类（V13–V21）：`current_position` 的 `open_questions`/`refuted_paths` 悬空引用、非法 edge type、缺 edge reason、非法 branch status、非法 node kind、缺 node title、重复边、`meta.version` 类型错误；N064 审计 §7.3 要求优先修复/限定这 9 类，加正反例/组合损坏/误报测试，且不得在 N064 内改校验器。委方 2026-12-26 指令“执行下一步裁决”，并要求从上一轮起按九问思考。
- 固定源提交：`2f193fe6c8e5d47482bfec77dbe4e3a68bd3f3e0`；预注册：`1e24591132a4e0b6212c5663c167db57d2aefcb7:nodes/N069-validator-miss-fix/PREREGISTRATION.md#sha256:b0acae41950b14da21d856ff5a548c0b58deb8a2f9ac835a299cc50675f6ff6f`；待复核结果提交：`f232758cb223957ec0b8354371977256fac75300`；复核后修订提交：`526cc489ce98f94d5272e418a60221204eabf2cf`。
- 独立复核（1/1 轮，I1）：`526cc489ce98f94d5272e418a60221204eabf2cf:nodes/N069-validator-miss-fix/REVIEW.md#sha256:b0b3b7ecf0583abead805d8284f0f8b8d70122dc893dd78d0a38ab4ac6851131`（对象提交 `f232758...`）→ **`PARTIAL`**（5 MINOR、4 NOTE；核心 21/21 检出/历史回归/独立复现通过）。
- 修订记录：`526cc489ce98f94d5272e418a60221204eabf2cf:nodes/N069-validator-miss-fix/REVISION.md#sha256:e2e6b64114c0d4bc85164d89aa3e89e46f5e9c6b2f087ce2a1a05399da176ace`。
- 承继：N064 工程 `PARTIAL`/科学 `SUPPORTED_LIMITED`（固定网络/21 例/当前 validate）；N064 复核 `PARTIAL`（4 MINOR/3 NOTE 修订）；旧裁定/阴性保留；`MW-001 RECORDED`。

## 2. 目标

- 在 `science/network/query.py validate` 增加 N064 漏检的 9 类校验：节点 `kind` 枚举/必填非空 `title`；边 `type` 枚举/非空 `reason`/重复 `(from,to,type)`；分支 `status` 枚举；`current_position` 五个引用列表节点存在性；`meta.version` 为匹配 `^\d+\.\d+$` 的字符串。
- 明确不解决：不改变网络数据/拓扑/节点/能力；不新增科学/因果/语义正确性判断；不自动修复；不改其他工具/基线/规范/子项目；不证明 E6b/I2/自主闭环。

## 3. 核心判断

- 判断：V13–V21 属于已声明的网络结构/引用完整性问题，校验器应收紧而不改变合法网络；补校验可消除“损坏网络仍返回 valid”。
- 可证伪条件：若任一 V13–V21 仍漏检、干净当前网络或合法固定历史快照/既有测试/反事实消融出现误报、或修复破坏既有校验语义，则该判断被否证/需回退或收窄。

## 4. 预注册与验收标准（实际执行）

- 固定规则：`NODE_KINDS={intent,question,experiment,result,conclusion,branch,capability}`；`EDGE_TYPES={expands,derives,supports,corrects,leads_to,returns_to,informs}`；`BRANCH_STATUSES={active,returned,returned_limited,open_partial,not_started,stopped,stopped_partial,completed}`；`current_position` 5 个列表元素须为存在节点 id；`meta.version` 须为 `^\d+\.\d+$` 字符串；保留既有全部校验。
- 实施：`science/network/query.py` 增常量与 `validate` 校验；`science/network/test_network.py` 增 `test_validator_strict_checks`（8 类新增断言）；新增 `run_fix_verification.py` 重放 N064 21 例并跑 4 个历史固定网络快照；`science/network/README.md` validate 说明更新。
- 成功/失败标准与预算：21 例全检出、干净/历史快照无误报、既有测试/探针/文档检查通过、1 轮独立复核 PASS；否则 PARTIAL/FAIL 保留记录。复核预算 1 轮（I1）。禁止事项按预注册。

## 5. 实施（实际修改）

- `science/network/query.py`：`526cc489ce98f94d5272e418a60221204eabf2cf:science/network/query.py#sha256:2ffd5080d6699a5f4bdd017f80509106d4400b09b4af9472becacb71dcd148d9`
- `science/network/test_network.py`：`526cc489ce98f94d5272e418a60221204eabf2cf:science/network/test_network.py#sha256:365e072e6e1c1d45f120d61910d9fef0469085db4ae59978153072876a5b53cf`
- `science/network/README.md`：`363f5f1cb3c4c789d8ccdd6c57f7c61236ec6b43:science/network/README.md#sha256:b09f5be016538aa42722229148e3348d5def4830e389c952cf04f8150ce2a467`
- 验证脚本：`526cc489ce98f94d5272e418a60221204eabf2cf:nodes/N069-validator-miss-fix/run_fix_verification.py#sha256:df6284ac627a9f04c1efa73107093b7c8b3cdee4b2c8330e47cc975cdab66681`
- 验证结果：`526cc489ce98f94d5272e418a60221204eabf2cf:nodes/N069-validator-miss-fix/results.json#sha256:e0f8d44fda863ed36db395517375e3d446f1f757fa62771ca03fe3443710fc10`

## 6. 实际结果与直接证据（证据状态：脚本/结果/测试 `REPRODUCED`；固定记录 `DOCUMENTED`）

- `run_fix_verification.py`（固定源 `2f193fe6c8e5d47482bfec77dbe4e3a68bd3f3e0`，对 N064 21 类变异 + 4 个历史固定网络快照 + 干净当前网络运行修复后 `query.py --network ... validate`）：
  - 干净当前网络：rc=0，`OK: network valid (85 nodes, 115 edges, 8 branches)`；
  - N064 V1–V21：**21/21 全部检出**（`n064_cases_not_detected=[]`）；原漏检 V13–V21 均 rc≠0；
  - 历史固定快照 `N051_src 7197361`、`N052_src 6a6f78b`、`N056_src 76096c1`、`N062_src edc7f5a`：**4/4 rc=0**（`historical_not_ok=[]`），无历史兼容误报；复核后修正历史版本标签 `N056_src_0.8` 并加源网络/query.py fail-closed 断言后重跑，结果 `e0f8d44f...`；
- `python3 -B science/network/query.py validate` → `OK: network valid (85 nodes, 115 edges, 8 branches)`。
- `python3 -B science/network/query.py verify-capabilities` → 7 能力/8 探针全 PASS（复核与修订版已实际复跑通过；证据状态：`REPRODUCED`/`DOCUMENTED`）。
- `python3 -B -m unittest science.network.test_network -q` → 21 tests OK（含新增 `test_validator_strict_checks`）。
- `python3 -B tools/check_docs.py` → OK；`tools.test_check_docs` 5 tests OK（复核与修订版已实际复跑通过；证据状态：`REPRODUCED`/`DOCUMENTED`）。
- 证据状态：以上为本节点实际运行/固定产物；历史固定引用完整 hash；阴性/失败无删除（本次全部符合预注册预期）。

## 7. 结果裁定

- 工程/治理验收：`PARTIAL`（1/1 轮独立复核 `PARTIAL`：核心修复/复现/历史回归通过；5 MINOR 已修订、4 NOTE 记录，按预算未再复核，不签发 PASS；后继新工作包须新预注册+新复核预算）。
- 科学/经验裁定：`N/A`（工程/验证节点，不产生新经验主张；不改变 E6b/I2/MW-001 等）。
- 复核轮次与预算核对：1 / 1（已用尽）。
- 复核是否覆盖前提、继承假设与出处链：待复核。
- 内部一致与外部/经验有效性分开：代码/测试/验证结果一致为工程证据；不证明科学能力/自主。

## 8. 认识变化

- 从 N064 实证“validate 漏检 9 类”到修复后“干净当前网络 + 4 历史快照零误报、21/21 单变量损坏全检出”；原本未校验的 schema/引用完整性已补上。仍未知/未测：组合损坏、更大历史快照集、其他仓库、其他损坏类型；不影响科学裁定。

## 9. 能力增量、目标距离与下一步

- 能力增量：`query.py validate` 新增 9 类结构/引用一致性校验；测试新增严格校验覆盖；网络校验器拒绝 N064 全部 21 类单一损坏。
- 目标距离：E6b 仍 `partial`；I2 未执行；GAP-01 未开始；MW-001 `RECORDED`；不证明自主持续闭环；GAP-07 其他缺口仍在（N057 未入网、工具清单/lifecycle/分支归属/跨问题能力复用）。
- 下一步出处：若复核 PASS，按预注册结果可继续评估 N064/N069 方法/校验修复入能力/缺口更新（另立预注册）；未解决项：组合损坏/误报测试、N057 入网、B 线 N056 复核、A 线缺口。不自动执行。

## 10. 修订记录

- 无（预注册/旧记录未改）；复核后如有修订按 `REVISION.md` 保留旧版。

## 11. 对现行规则的影响

- `维持暂定`：修改的是 `query.py` 实现校验，不改 `CHARTER/DEFINITION/GOVERNANCE/BASELINE` 或其他规范；校验器通过不构成科学结论；若后续发现历史/合法输入误报或规则冲突，按预注册失败标准回退/修订并保留记录。

## 12. 线与关系

- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N064；来源：N064 实证结果 + N064 审计 §7.3 + 委方 2026-12-26 指令；`line_transition`：`none`。

## 13. 科研方法与继承

- 继承方法资产：`MW-001`（`RECORDED`，不宣称 `REUSED`）；消费 N064 故障注入方法/结果、N064 REVIEW/审计；改变的决定：把 N064 漏检转为 `query.py` 实际校验与回归测试；失败/反例将转为拒绝条件并保留记录。
