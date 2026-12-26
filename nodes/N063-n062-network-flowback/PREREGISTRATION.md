# N063 预注册：N062 研究结果回流科研推演网络/地图（含 Q_GAP04 关系）

> **对象契约**：类型=建设/回流迁移节点；初衷=执行 2026-12-26 N062 远端审计 §6.3：完成 N062 的 PROJECT_MAP 与 machine network 回流（N062 节点、Q_GAP04→N062 与 N062→Q_GAP04 关系边、L001 node_refs、节点证据表、network README、CURRENT/README、测试）；职责=迁移 N062、2 条有据边、地图/测试/文档；边界=不改 N062 固定产物/旧节点/规范/基线/历史/子项目；不增能力、不采纳规则、不关闭 GAP-04、不执行下一轮 C/B 线/I2、不虚构 N062 已解决 Q_GAP04。

## 1. 起因与固定出处

- 直接出处（远端审计归档）：`edc7f5a0c2c8f85c9945e621199b270090e2ec4e:handoffs/20261226-n062-audit-and-next-step.md#sha256:a4ab0e5af2c9f49dc865a2b0b2eb493f961cb180d4b979509caaccbf04a40ca0` §6.3：“若复核通过或形成明确限域裁定，另立 N063（或等价后继）完成 N062 的 PROJECT_MAP 与 machine network 回流：固定 N062 节点、Q_GAP04→N062 与 N062→Q_GAP04 的因果/信息边，更新 L001 node_refs、节点证据表、network README、CURRENT/README 与测试；不得虚构 N062 已解决 Q_GAP04。”
- 固定源提交：`edc7f5a0c2c8f85c9945e621199b270090e2ec4e`（N063 预注册前 main HEAD；含 N062 复核 PARTIAL/修订/收尾）。
- 固定引用（均在 `edc7f5a0c2c8f85c9945e621199b270090e2ec4e`）：
  - N062 RESULT：`edc7f5a0c2c8f85c9945e621199b270090e2ec4e:nodes/N062-q-gap04-boundaries-study/RESULT.md#sha256:291eb52a679631dcb79e59569b309d6240d2d44762cf7839d28c89ed9eb51228`；REVIEW：`edc7f5a0c2c8f85c9945e621199b270090e2ec4e:nodes/N062-q-gap04-boundaries-study/REVIEW.md#sha256:86c4bc5d5e2bd5a61c7bced552e05835e58985b4929c91a0b506d6a46dcadfbd`；REVISION：`edc7f5a0c2c8f85c9945e621199b270090e2ec4e:nodes/N062-q-gap04-boundaries-study/REVISION.md#sha256:859e268338cf8d1df039b87e76e65f5e496ccc643b5ad666e9911750d1cb133b`；EXPERIMENT：`edc7f5a0c2c8f85c9945e621199b270090e2ec4e:nodes/N062-q-gap04-boundaries-study/EXPERIMENT.md#sha256:830b2fcc54a0e1e523757c0399248c43a12f0da9323f67e308e5d0e08d544eea`；PREREG：`edc7f5a0c2c8f85c9945e621199b270090e2ec4e:nodes/N062-q-gap04-boundaries-study/PREREGISTRATION.md#sha256:de2db7012416907d9250b0d7b2335a15068e1f7c828c5510423cb9f6a3a188ad`；`results.json`：`edc7f5a0c2c8f85c9945e621199b270090e2ec4e:nodes/N062-q-gap04-boundaries-study/results.json#sha256:600acea6d6b308a94b291840cabee6e0199847793c5553253e73fd1ce18f4a08`。
  - 当前网络：`edc7f5a0c2c8f85c9945e621199b270090e2ec4e:science/network/network.json#sha256:a4f0d5193529dd5363207c64e57ef2c759b151461242d53e2f7f809da9c6ae38`（84 节点/113 边/8 分支/7 能力/8 探针，meta.version 1.1）；当前地图：`edc7f5a0c2c8f85c9945e621199b270090e2ec4e:PROJECT_MAP.md#sha256:b8e1ee413ed23bf354e7d3dfa08e64a2b34ec9044a59695b81e345657f945feb`。
- 继承事实：N062 工程/治理 `PARTIAL`（1/1 复核 PARTIAL，3 MINOR 文档/入口修订未再复核、2 NOTE 限制记录）；科学/经验 `SUPPORTED_LIMITED`（固定 8 快照/16 注入/候选原型规则；R7 仅窄矛盾；R9_STRONG 仍启发式；D7 一般语义未解决；H5 仅路径名跳过；非真实领域；规则未采纳、GAP-04 未关闭）；N060 `PARTIAL/SUPPORTED_LIMITED`；N061 `PARTIAL`；N058 `PARTIAL/REFUTED`；E6b `partial`；I2 `NOT EXECUTED/NOT SATISFIED`；MW-001 `RECORDED`；GAP-01 未开始。

## 2. 操作范围（不改旧记录/固定产物）

1. **N062 节点迁入 network**：新增 `N062`（`kind=experiment`、旧 `status=completed`、`engineering_status=PARTIAL`、`scientific_status=SUPPORTED_LIMITED`、`scope`「给定条件下固定 8 快照/16 注入受控研究；H1–H6 按预注册限域支持；R7 仅窄全 PASS 声明矛盾；R9_CONTENT 漏检 D9_FAKE、R9_STRONG 检出但不验证真实性；R6_PARSE 与子模块跳过边界；D7 一般语义未解决；复核 PARTIAL 修订未再复核；非真实领域/不证明 E6b/I2/自主闭环」；`summary` 记候选规则未采纳、不改 checker/基线、GAP-04 未关闭；`source_refs` 为 `edc7f5a0c2c8f85c9945e621199b270090e2ec4e` 的 PREREG/RESULT/REVIEW/EXPERIMENT/REVISION/`results.json`）。
2. **新增 2 条有据边**：
   - `Q_GAP04 --derives--> N062`（N062 按 Q_GAP04 与 N061 审计 §6.2 执行第三轮边界研究；不表示 Q_GAP04 已解决）；
   - `N062 --informs--> Q_GAP04`（N062 限域结果部分回应 Q_GAP04：R6_PARSE/R7_CLAIM/R8/R9_STRONG/子模块边界在固定快照可区分；D7 一般语义未解决、GAP-04 未关闭；Q_GAP04 保持 open_partial）。
   不新增其他边；不增能力节点/探针；不连 Q_E6B。
3. **分支/元数据**：`B_MAIN.node_refs` 追加 N062；其余 7 分支不变；`meta.version` 1.1→1.2；`meta.note` 记录 N063；`meta.known_gaps` 更新（N001–N056 历史 + N058/N060/N062 研究节点覆盖；N057 未入网；N062 SUPPORTED_LIMITED 限域、R7 仅窄、R9_STRONG 启发式、D7 一般语义未解决、规则未采纳、GAP-04 未关闭；Q_GAP04 仍 open_partial；真实领域 GAP-01 未开始；不证明自主连续闭环）；`current_position.summary` 更新；`source_refs` 追加 N062 RESULT/REVIEW。
4. **PROJECT_MAP**：节点表补 N062（L001；工程 PARTIAL/科学 SUPPORTED_LIMITED 限固定 8 快照/16 注入/候选规则）；关系表补 `Q_GAP04 → N062`、`N062 → Q_GAP04`；L001 节点/current_state/transition_ref 补 N062；覆盖说明更新 N001–N056 历史 + N058/N060/N062 研究节点（N057 未入图/网）；§3.2 网络行 85/115/8 与 C 线第三轮行；GAP-04/GAP-07 更新（保持开放/规则未采纳/N057 未入网）；旧记录未改。
5. **测试/文档/入口**：`science/network/test_network.py` 新增 `test_n062_network_flowback`（N062 状态 PARTIAL/SUPPORTED_LIMITED；`path --to N062` 含 `Q_GAP04 --derives--> N062`；`node --id Q_GAP04` 含 N062 informs；位置摘要含 N062；计数 85 节点/115 边/8 分支/7 能力/8 探针；meta.version 1.2）；同步既有版本/计数断言；更新 `science/network/README.md`、`science/README.md`、`README.md`、`CURRENT.md`。
6. **不做**：不改 N062 固定产物；不改 N058–N061/N051–N057 既有文件/包；不改 CHARTER/DEFINITION/GOVERNANCE/BASELINE/STRUCTURE/AGENTS/历史节点/handoffs/子项目；不新增能力/探针；不采纳规则/不改 checker；不关闭 GAP-04；不执行 C 线下一轮/B 线/I2；不把 N062 写成 PASS/E6b/自主闭环/真实领域/已解决 Q_GAP04。

## 3. 判据、预算与边界

- 成功标准：预注册先于实施；保护文件/N062 固定产物未改；N062 字段/状态/引用与固定记录一致；2 条边有固定依据；旧 84 节点/113 边/旧 status/能力/探针不变（仅追加/meta/B_MAIN/current_position）；`query.py validate`（85/115/8）、`verify-capabilities`（7/8）、`test_network`（≥20）、`check_docs`、5 项工具单测通过；1 轮独立上下文 AI 复核 PASS（I1）。
- 失败/停止：状态/引用错配、旧记录/拓扑被改、测试失败且预算内不能修正、复核未 PASS → `PARTIAL/FAIL` 停止并保留记录。
- 复核预算：1 轮（I1）；超预算停止，不追加。
- 禁止事项：不改规范/基线/历史/子项目/能力；不补造边/因果；不把 N062 结果/回流写成 PASS/规则采纳/GAP-04 关闭/Q_GAP04 已解决/E6b/I2/自主连续闭环；不静默改预注册。
- 修订规则：可修订须记录旧/新、因果事实、前后可比与显式裁定。

## 4. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N062 审计 §6.3、N062 固定结果/复核/修订、N061 迁移模式、N042 CAPABILITY_INHERITANCE。
- 改变的决定：按审计将 N062 从文本回流补为可查询网络/地图节点 + Q_GAP04 双向有据关系；不升级裁定、不关闭 GAP-04/Q_GAP04。
- 失败反例拒绝条件：若无固定依据加边/节点、旧记录/拓扑被改、把 N062/回流写成规则采纳/Q_GAP04 解决/GAP-04 关闭/E6b/自主连续闭环，或未记录边界，则拒绝并保留记录；后续发现错误按 §6.2 修订保留旧版。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N062；来源：2026-12-26 N062 远端审计 §6.3；`line_transition`：`none`。
