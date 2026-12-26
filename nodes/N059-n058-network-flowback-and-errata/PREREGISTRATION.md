# N059 预注册：N058 结果回流科研推演网络/地图（含 Q_GAP04 下一轮问题）与 N058 勘误

> **对象契约**：类型=建设/回流迁移节点；初衷=执行 2026-12-26 N058 C 线远端审计 §7.2/§7.3：在不改写旧记录前提下把 N058 作为 L001 研究节点登记入 PROJECT_MAP 与 machine-readable network，登记历史缺口→N058 与 N058 结果→下一轮问题关系，并处理审计 §3.3 的 N058 勘误（输出路径/指标说明）；职责=迁移 N058+Q_GAP04 节点、2 条有据边、地图行/关系、文档/测试、N058 勘误与独立复核；边界=不改 N058 固定结果/脚本/`results.json`/旧包/规范/基线/历史节点/子项目；不新增能力；不执行下一轮研究/I2/B 线；不把 N058 写成 E6b/自主选择/真实领域/连续闭环。

## 1. 起因与固定出处

- 直接出处（远端审计归档）：`b2c851e00fd0350134be59523d099274d7043f26:handoffs/20261226-n058-audit-and-next-step.md#sha256:af08372fe7263172580ac9f041a0f0e190fdcb2e8ce35f8acbfdb191bb9e9cea` §4/§7.2/§7.3：
  - §4：N058 已回流 CURRENT/README/GAP-04 摘要，但尚未进入 PROJECT_MAP L001 节点/关系表与 network.json（节点/边/meta/known_gaps/文档/测试）；
  - §7.2：“在不改写旧记录的前提下，将 N058 作为 L001 研究节点登记到 PROJECT_MAP 节点表/关系表；至少登记审计裁决/历史缺口 → N058 的出处关系及 N058 阴性/局部支持结果 → 下一轮问题的关系。更新 machine-readable network 的节点、边、meta/known_gaps 与网络文档/测试，使 N058 可查询；所有新边必须有固定证据，不补造因果。”
  - §7.3：下一轮 C 线研究由 N058 阴性结果产生（R9 扩展/D8 形态/R6 版本感知/D7 语义），新规则须先预注册；本节点仅登记下一轮问题节点，不执行研究。
  - §3.3 第 5 项：N058 预注册 §3 称临时 worktree 与结果文件只写 `/tmp`，脚本实际将最终 `results.json` 写入 N058 节点目录；应在后继勘误中明确“临时 worktree 在 /tmp，最终 results.json 写入节点目录”。
- 固定源提交：`b2c851e00fd0350134be59523d099274d7043f26`（N059 预注册前 main HEAD；含 N058 独立复核 PARTIAL 与修订后状态）。
- 固定引用（均在 `b2c851e00fd0350134be59523d099274d7043f26`）：
  - N058 RESULT：`b2c851e00fd0350134be59523d099274d7043f26:nodes/N058-c-line-checker-detection-study/RESULT.md#sha256:1982deb793a43e37cb8c9cb05152cd20d8cd70634c8b52f03dfa98b03b0063f8`；REVIEW：`b2c851e00fd0350134be59523d099274d7043f26:nodes/N058-c-line-checker-detection-study/REVIEW.md#sha256:2667304141ea5f6c8c4850261f745336a526d578ee866bf2e251d45f6ebf8aa1`；EXPERIMENT：`b2c851e00fd0350134be59523d099274d7043f26:nodes/N058-c-line-checker-detection-study/EXPERIMENT.md#sha256:d8f211c780edadd3b5d1ad4f003e8051e1d063e7be7ae05d58b1b714996239b5`；PREREG（修订版）：`b2c851e00fd0350134be59523d099274d7043f26:nodes/N058-c-line-checker-detection-study/PREREGISTRATION.md#sha256:56e206fb13c53bec0c7cb391d4b703262da714da575b210cba8ba77bf0fe9350`；REVISION：`b2c851e00fd0350134be59523d099274d7043f26:nodes/N058-c-line-checker-detection-study/REVISION.md#sha256:60f9523160c333790169dee385f88d3c9ffe9a22c2ce70b5db60f1e30fe7c5f8`；`results.json`：`b2c851e00fd0350134be59523d099274d7043f26:nodes/N058-c-line-checker-detection-study/results.json#sha256:ed9337bf80eac668b38ba7d108d77a412ed221f89c45bd0c84424cb37a390483`。
  - N015 EXPERIMENT：`b2c851e00fd0350134be59523d099274d7043f26:nodes/N015-first-empirical-cycle/EXPERIMENT.md#sha256:8bb8d8a5d24bed953bf1f27ae31b09ebeb68f43186de8b2f8f4fe7fd6a07ae0b`；RESULT：`b2c851e00fd0350134be59523d099274d7043f26:nodes/N015-first-empirical-cycle/RESULT.md#sha256:7ca97dcd8409588119beb0f93ef600a0d7424be8f00f4a2c935f66f806ec181d`。
  - 当前网络：`b2c851e00fd0350134be59523d099274d7043f26:science/network/network.json#sha256:f5d7cf49db298dddd6c97c26e6fae656f6f1bfaaed149af1b6dfe4937b00a761`（81 节点/109 边/8 分支/7 能力/8 探针，meta.version 0.9）；当前地图 `b2c851e00fd0350134be59523d099274d7043f26:PROJECT_MAP.md#sha256:2d5c2612dcf8321d33e459f1651c8fd91e9eb714233a83f2727577e277149da7`。
- 继承事实：N058 工程/治理 `PARTIAL`（1/1 复核 PARTIAL，文档/口径发现已修订未再复核）；科学/经验 `REFUTED`（复合假设否证；H2 R9 局部支持保留；固定快照/给定条件下、非真实领域）；GAP-04 未关闭；E6b `partial`；I2 `NOT EXECUTED/NOT SATISFIED`；MW-001 `RECORDED`；GAP-01 未开始；N053/N055/N056/N057 `PARTIAL`。

## 2. 操作范围（不改旧记录/固定产物）

1. **N058 节点迁入 network**：新增 `N058`（`kind=experiment`、旧 `status=completed`、`engineering_status=PARTIAL`、`scientific_status=REFUTED`、scope「给定条件下固定快照受控研究；复合预注册假设否证；H2 R9 局部支持；复核 PARTIAL 修订未再复核；非真实领域/不证明 E6b/I2」；summary 如实记录 H1/H3 否证、H2 局部支持、H4/H5 支持、D7 未解决；`source_refs` 为 `b2c851e...` 的 PREREG/RESULT/REVIEW/EXPERIMENT/REVISION）。
2. **新增下一轮问题节点**：`Q_GAP04`（`kind=question`、`status=open_partial`、title「GAP-04 下一轮：R9 扩展评估/D8 形态区分/R6 版本感知/D7 语义能否在固定快照上检出且零误报？」；`source_refs` 为 `b2c851e...` 的 N058 RESULT/EXPERIMENT），登记 N058 结果引出的下一轮问题；不执行该研究。
3. **新增 2 条有据边**：
   - `N015 --informs--> N058`（N015 固定快照 D6–D9 漏检与未测误报率构成 N058 研究缺口；审计 §8.2 触发 C 线）；
   - `N058 --informs--> Q_GAP04`（N058 否证/局部支持结果与下一轮判断引出 Q_GAP04：R9 扩展评估/D8 形态/R6 版本感知/D7 语义）。
   不新增其他边（不把 N058 连到 Q_E6B/E6b 证明；不补造 N057 边因 N057 自身未入网）；不增能力节点/探针。
4. **分支/元数据**：`B_MAIN.node_refs` 追加 `N058` 与 `Q_GAP04`；其余 7 分支不变；`meta.version` 0.9→1.0；`meta.note` 记录 N059；`meta.known_gaps` 更新（N001–N056 历史活动/过程 + N058 研究节点已覆盖；C 线首轮给定条件下研究已执行/REFUTED/R9 局部支持，下一轮未执行，真实领域 GAP-01 未开始，不证明自主连续闭环；保留 N015/N040/N041 工具未入能力清单、lifecycle、部分分支、跨问题能力继承证据缺口、E6b partial/I2 未执行）；`current_position.summary` 更新包含 N058 结果与限域事实；`current_position.open_questions` 追加 `Q_GAP04`；`current_position.source_refs` 追加 N058 RESULT/REVIEW 固定引用。
5. **PROJECT_MAP**：节点表补 N058（L001；状态 PARTIAL/REFUTED 限固定快照）；关系表补 `N015 → N058`、`N058 → Q_GAP04`（有据，不补造）；L001 行节点表/current_state/transition_ref 补 N058，并在当前状态/节点关系中登记 Q_GAP04（问题节点不入 N 节点表）；覆盖说明更新为 N001–N056 活动/过程 + N058 研究节点（N057 迁移/审计节点仍未入图，保留说明）；§3.2 增 C 线研究行；GAP-04 增 N059 网络回流说明（保持未关闭）；旧 N001–N056 记录/关系未改。
6. **N058 勘误文件**：新增 `nodes/N058-c-line-checker-detection-study/ERRATA.md`，记录审计 §3.3：预注册 §3 输出路径表述（临时 worktree 在 `/tmp`，最终 `results.json` 写入节点目录）；`extended_detected` 为“任一规则有信号”非特异检出、原始 JSON 保留未覆写；R6/R8 实现细化/范围限制（详情见 EXPERIMENT §5/REVIEW/REVISION）；不改 RESULT/REVIEW/REVISION/`results.json`/脚本/预注册规则。
7. **测试/文档/入口**：`science/network/test_network.py` 新增 `test_n058_network_flowback`（N058 节点状态 PARTIAL/REFUTED；`path --to N058` 含 `N015 --informs--> N058`；`node --id Q_GAP04` 存在；位置摘要含 N058/Q_GAP04；计数 83 节点/111 边/8 分支/7 能力/8 探针；meta.version 1.0）；同步既有版本/摘要断言；更新 `science/network/README.md`、`science/README.md`、`README.md`、`CURRENT.md`。
8. **不做**：不改 N058 固定产物；不改 N051–N057 既有文件/包；不改 CHARTER/DEFINITION/GOVERNANCE/BASELINE/STRUCTURE/AGENTS/历史节点/handoffs/子项目；不新增能力/探针；不执行下一轮 C 研究/B 线复核/I2；不把 N058 写成 E6b met/无前史自主选择/真实领域/连续闭环；不删除阴性结果。

## 3. 判据、预算与边界

- 成功标准：预注册先于实施；保护文件/N058 固定产物未改；N058/Q_GAP04 字段/状态/引用与固定记录一致；2 条边有固定依据；旧 81 节点/109 边/旧 status/能力/探针不变（仅追加/meta/B_MAIN/current_position）；`query.py validate`（83/111/8）、`verify-capabilities`（7/8）、`test_network`（≥18）、`check_docs`、5 项工具单测通过；ERRATA 记录准确；1 轮独立上下文 AI 复核 PASS（I1）。
- 失败/停止：状态/引用错配、旧记录/拓扑被改、测试失败且预算内不能修正、复核未 PASS → `PARTIAL/FAIL` 停止并保留记录。
- 复核预算：1 轮（I1）；超预算停止，不追加。
- 禁止事项：不改规范/基线/历史/子项目/能力；不补造边/因果；不把 N058 结果或网络回流当连续闭环/E6b/I2；不静默改预注册。
- 修订规则：可修订须记录旧/新、因果事实、前后可比与显式裁定。

## 4. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N058 固定结果/复核、N058 审计 §4/§7.2/§7.3/§3.3、N057 迁移模式、N042 CAPABILITY_INHERITANCE。
- 改变的决定：按审计把 N058 结果从不完整摘要回流为可查询网络/地图节点与下一轮问题，并做勘误；不继续扩张节点数以外的无据内容。
- 失败反例拒绝条件：若无固定依据加边/节点、旧记录/拓扑被改、把 N058/回流写成 E6b/自主连续闭环/真实领域，或未记录勘误，则拒绝并保留记录；后续发现错误按 §6.2 修订保留旧版。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N058；来源：2026-12-26 N058 C 线远端审计 §4/§7.2/§7.3/§3.3；`line_transition`：`none`。
