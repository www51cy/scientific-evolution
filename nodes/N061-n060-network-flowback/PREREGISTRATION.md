# N061 预注册：N060 研究结果回流科研推演网络/地图（含 Q_GAP04 关系）

> **对象契约**：类型=建设/回流迁移节点；初衷=执行 2026-12-26 N060 远端审计 §7.2：把 N060 作为固定研究节点登记到 PROJECT_MAP 与 machine-readable network，建立有证据的来源/结果/Q_GAP04 关系并同步网络文档/测试；职责=迁移 N060 节点、2 条有据边、地图/测试/文档与独立复核；边界=不改 N060 固定产物/旧节点/规范/基线/历史/子项目；不增能力、不采纳规则、不关闭 GAP-04、不执行 C 线下一轮/B 线/I2；不把 N060 回流写成 E6b/自主连续闭环/真实领域。

## 1. 起因与固定出处

- 直接出处（远端审计归档）：`f66c71f0e7ed90ec5d818c681f0bf2232f327d98:handoffs/20261226-n060-audit-and-next-step.md#sha256:d972f4c1b4bddc07e8cbf97f6618f4b8f108b73b9e64e84a03f92f6d9e887baf` §5/§7.2：“另立独立网络迁移/结果回流节点：把 N060 作为固定研究节点登记到 PROJECT_MAP 和 machine-readable network，建立有证据支持的来源/结果/Q_GAP04 关系，并同步网络 README、CURRENT、入口。该工作不得把 N060 结果升级为 PASS 或把 GAP-04 关闭；不应在 N060 原预注册范围之外静默补写。”
- 固定源提交：`f66c71f0e7ed90ec5d818c681f0bf2232f327d98`（N061 预注册前 main HEAD；含 N060 复核/修订/补充与收尾）。
- 固定引用（均在 `f66c71f0e7ed90ec5d818c681f0bf2232f327d98`）：
  - N060 RESULT：`f66c71f0e7ed90ec5d818c681f0bf2232f327d98:nodes/N060-q-gap04-checker-rules-study/RESULT.md#sha256:adc2072353b17afb11183e3d7c0c35a013dd8f81324bf3056960910c116fefa5`；REVIEW：`f66c71f0e7ed90ec5d818c681f0bf2232f327d98:nodes/N060-q-gap04-checker-rules-study/REVIEW.md#sha256:ea731e60ec38bbaecda526ca69d723da37971d55e5c35ecb43f9c78b9564de97`；REVISION：`f66c71f0e7ed90ec5d818c681f0bf2232f327d98:nodes/N060-q-gap04-checker-rules-study/REVISION.md#sha256:1a8d115c40382fa95faf9df02f9be51fed4f4f7dd9a6991140692800a4862934`；EXPERIMENT：`f66c71f0e7ed90ec5d818c681f0bf2232f327d98:nodes/N060-q-gap04-checker-rules-study/EXPERIMENT.md#sha256:d02abc316bd00919b44e379467a277c68ca76914150575b4a1e13ed99441061e`；PREREG：`f66c71f0e7ed90ec5d818c681f0bf2232f327d98:nodes/N060-q-gap04-checker-rules-study/PREREGISTRATION.md#sha256:9241f7a15a65d110701445ab7b3acc2e9d0d8aa7d20a3e61ea1b2561900fcaf7`；`results.json`：`f66c71f0e7ed90ec5d818c681f0bf2232f327d98:nodes/N060-q-gap04-checker-rules-study/results.json#sha256:0dc6dd6cd6d4315041652e8d45a858aa25162d55cadc05e303a5e7adecacb366`；`baseline_supplement.json`：`f66c71f0e7ed90ec5d818c681f0bf2232f327d98:nodes/N060-q-gap04-checker-rules-study/baseline_supplement.json#sha256:dcfd406ef501b399d4e7d2ffa4ae4da69889b21fdf4a2c719d696235d8caea47`。
  - 当前网络：`f66c71f0e7ed90ec5d818c681f0bf2232f327d98:science/network/network.json#sha256:d745687bed3c295e9a3557e8a9a5cdfebb36b1a3f4ca1653b0a9da0c1bcd50a6`（83 节点/111 边/8 分支/7 能力/8 探针，meta.version 1.0；含 Q_GAP04 及 N058→Q_GAP04）；当前地图：`f66c71f0e7ed90ec5d818c681f0bf2232f327d98:PROJECT_MAP.md#sha256:2c4c399c156d1a32dda7e8dd90664e67f8578695c20fd7f786fd9fdf3ba9cf1f`。
- 继承事实：N060 工程/治理 `PARTIAL`（1/1 复核 PARTIAL；MAJOR 以 post-review baseline 补充记录、MINOR/NOTE 修订未再复核）；科学/经验 `SUPPORTED_LIMITED`（仅固定 6 快照/11 注入/候选原型规则；D7 未解决；规则未采纳、GAP-04 未关闭）；N058 `PARTIAL/REFUTED`；N059 `PARTIAL`；N057 `PARTIAL`；E6b `partial`；I2 `NOT EXECUTED/NOT SATISFIED`；MW-001 `RECORDED`；GAP-01 未开始。

## 2. 操作范围（不改旧记录/固定产物）

1. **N060 节点迁入 network**：新增 `N060`（`kind=experiment`、旧 `status=completed`、`engineering_status=PARTIAL`、`scientific_status=SUPPORTED_LIMITED`、scope「Q_GAP04 第二轮受控研究（给定条件下）：6 固定快照/11 注入/干净对照；R6_VERSION/R8_LINE/R8_REF/R9_CONTENT 干净 0 且对应注入检出；R9_HEAD 不能检出 D9_CONTENT；D7 未解决；候选规则未采纳、GAP-04 未关闭；复核 PARTIAL 修订/补充未再复核；非真实领域、不证明 E6b/I2/自主闭环」；`source_refs` 为 `f66c71f...` 的 PREREG/RESULT/REVIEW/EXPERIMENT/REVISION/baseline_supplement）。
2. **新增 2 条有据边**：
   - `Q_GAP04 --derives--> N060`（Q_GAP04 下一轮问题由 N058 结果提出；N060 按 N059 审计 §下一步 2 执行该问题；不表示问题已解决）；
   - `N060 --informs--> Q_GAP04`（N060 限域结果部分回应 Q_GAP04：R6/R8/R9 形态在固定快照可区分、D7 仍未解决；Q_GAP04 保持 open_partial、GAP-04 未关闭）。
   不新增其他边；不增能力节点/探针；不把 N060 连到 Q_E6B。
3. **分支/元数据**：`B_MAIN.node_refs` 追加 N060；其余 7 分支不变；`meta.version` 1.0→1.1；`meta.note` 记录 N061；`meta.known_gaps` 更新（N001–N056 历史 + N058/N060 研究节点覆盖；N057 迁移/审计节点未入网；C 线第二轮 N060 已执行/SUPPORTED_LIMITED 限域、D7 未解决、规则未采纳、GAP-04 未关闭；Q_GAP04 部分 informed 仍 open_partial 未解决；真实领域 GAP-01 未开始；不证明自主连续闭环；保留工具清单/lifecycle/分支/跨问题能力继承缺口、E6b partial/I2 未执行）；`current_position.summary` 更新含 N060 限域结果；`current_position.source_refs` 追加 N060 RESULT/REVIEW 固定引用。
4. **PROJECT_MAP**：节点表补 N060（L001；工程 PARTIAL/科学 SUPPORTED_LIMITED 限固定快照）；关系表补 `Q_GAP04 → N060`、`N060 → Q_GAP04`（有据）；L001 节点/current_state/transition_ref 补 N060；覆盖说明更新为 N001–N056 历史 + N058/N060 研究节点（N057 未入图/网保留说明）；§3.2 网络行/ C 线行更新含 N060；GAP-04 增 N060 已入网说明（仍开放、规则未采纳）；旧记录未改。
5. **测试/文档/入口**：`science/network/test_network.py` 新增 `test_n060_network_flowback`（N060 状态 PARTIAL/SUPPORTED_LIMITED；`path --to N060` 含 `Q_GAP04 --derives--> N060`；`node --id Q_GAP04` 含 N060 informs；位置摘要含 N060；计数 84 节点/113 边/8 分支/7 能力/8 探针；meta.version 1.1）；同步既有版本/摘要断言；更新 `science/network/README.md`、`science/README.md`、`README.md`、`CURRENT.md`。
6. **不做**：不改 N060 固定产物；不改 N058/N059/N051–N057 既有文件/包；不改 CHARTER/DEFINITION/GOVERNANCE/BASELINE/STRUCTURE/AGENTS/历史节点/handoffs/子项目；不新增能力/探针；不采纳规则/不改 checker；不关闭 GAP-04；不执行 C 线下一轮/B 线/I2；不把 N060 写成 PASS/E6b/自主闭环/真实领域。

## 3. 判据、预算与边界

- 成功标准：预注册先于实施；保护文件/N060 固定产物未改；N060 字段/状态/引用与固定记录一致；2 条边有固定依据；旧 83 节点/111 边/旧 status/能力/探针不变（仅追加/meta/B_MAIN/current_position）；`query.py validate`（84/113/8）、`verify-capabilities`（7/8）、`test_network`（≥19）、`check_docs`、5 项工具单测通过；1 轮独立上下文 AI 复核 PASS（I1）。
- 失败/停止：状态/引用错配、旧记录/拓扑被改、测试失败且预算内不能修正、复核未 PASS → `PARTIAL/FAIL` 停止并保留记录。
- 复核预算：1 轮（I1）；超预算停止，不追加。
- 禁止事项：不改规范/基线/历史/子项目/能力；不补造边/因果；不把 N060 结果/回流写成 PASS/规则采纳/GAP-04 关闭/E6b/I2/自主连续闭环；不静默改预注册。
- 修订规则：可修订须记录旧/新、因果事实、前后可比与显式裁定。

## 4. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N060 复核审计 §5/§7.2、N060 固定结果/复核/修订/补充、N059 迁移模式、N042 CAPABILITY_INHERITANCE。
- 改变的决定：按审计把 N060 从文本回流补为可查询网络/地图节点 + Q_GAP04 双向有据关系；不升级裁定、不关闭 GAP-04。
- 失败反例拒绝条件：若无固定依据加边/节点、旧记录/拓扑被改、把 N060/回流写成规则采纳/GAP-04 关闭/E6b/自主连续闭环，或未记录边界，则拒绝并保留记录；后续发现错误按 §6.2 修订保留旧版。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N060；来源：2026-12-26 N060 远端审计 §7.2；`line_transition`：`none`。
