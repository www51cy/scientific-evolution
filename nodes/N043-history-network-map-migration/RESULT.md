# N043 结果：N036–N042 科研历史迁入 PROJECT_MAP 与科研推演网络

> **对象契约**：类型=建设/上下文迁移节点结果；初衷=执行 N042 候选 A 与最小修订建议，把已证历史活动/关系/能力继承迁入地图与科研推演网络；职责=记录迁移、验证与裁定；边界=不改保护文件/历史/子项目，不补造因果，不宣称 E6b/真实领域科学。

## 1. 预注册与固定版本

- 预注册：`8d207ec8ab953bab689488f55354513403eb5cf8:nodes/N043-history-network-map-migration/PREREGISTRATION.md#sha256:86e6516857a486db2d7f2e30d8ddacf5de6e2953ba299d432e437388ff1a0c89`。
- 源提交：`0b5adef563dab49908f2d63fc9fd1d11abb6a53f`。
- 产品/工程提交：`baf96f34ac9609ebba6e6d5703f768f804e6e5f4`。
- 复核对象结果版本：`d80cc1fa2d141e76e6a94f5aedde617e69f14945:nodes/N043-history-network-map-migration/RESULT.md#sha256:00bc35915824c017b04e677b1fcb17553e0268c924681c851eac3a1cee518763`。
- 复核：1/1 轮独立上下文 AI 复核 **工程/治理 PASS**（无阻塞，7 条非阻塞注记）；科学/经验 `N/A`；详见 [REVIEW.md](REVIEW.md)。

## 2. 实施摘要与固定引用

- 地图：`baf96f34ac9609ebba6e6d5703f768f804e6e5f4:PROJECT_MAP.md#sha256:160ec6dbc02efe7d49f5078397132f44664393a05a5f78de1f1b88ac9db10f5e`
  - 节点表补 N036–N042（7 行）；L001 node_refs/current_state 补 N036–N042；L007 补 N019；覆盖说明更新为 N001–N026、N029–N042 已登记（N043 自身未入图）。
  - 关系表补 N018→N019、N032/审计→N036、N033→N036、N036→N037、N037→N038、N038→N039、N039/审计+委方→N040（外部主导候选）、N040→N041、N041/远端任务→N042、N015/N026/N034/N035/N037/N038/N039→N040 能力/原型入清单；保留全部旧失败/阴性记录。
  - §3.2 增加 N040–N043 网络与历史迁移成果行；GAP-02 补 N041 `INCONCLUSIVE`；新增 GAP-07 说明网络仍非完整历史与清单外工具。
- 网络：`baf96f34ac9609ebba6e6d5703f768f804e6e5f4:science/network/network.json#sha256:7b683528f66b4a165e8fe5ff6a267500d1c1907d79e5b6d36fdff3138a6e60e8`
  - 节点 39→48（+9）：`N032`、`N033`、`N036`–`N042` 活动/审计节点，均含固定 `source_refs`。
  - 边 40→63（+23）：从 `C_N031` 经 `N032/N033` 到 `N036`，再 `N036→N037→N038→N039→N040→N041→N042`；活动→结果 `R_N037`/`R_N038`/`R_METHOD`；`N040→7 能力节点`；`N041/N042→Q_E6B` 有限信息边；`N039→N040` 与 `C_N031→N032` 明确标外部触发/候选，不写成单一因果。
  - `B_MAIN` node_refs 加入 N032/N033/N036–N042；`current_position` 摘要与 `meta.known_gaps` 更新（明确仍缺 N001–N003/N010–N018/N023–N025/N029/N034–N035 等完整活动；N043 自身未入；工具未入能力清单）；`Q_E6B`/`Q_DOMAIN`、`R_PR001` 及 7 能力/8 探针不变。
- 说明：`baf96f34ac9609ebba6e6d5703f768f804e6e5f4:science/network/README.md#sha256:c3e10d791e8ec84d91583c1a4c3861f5f7f1dc486267b941cb62adadb391e045`（更新 48 节点/63 边/7 分支计数、N043 迁移范围、`--network` 全局参数示例与已知缺口，标题改 N040–N043）。
- 测试：`baf96f34ac9609ebba6e6d5703f768f804e6e5f4:science/network/test_network.py#sha256:1b980207500e6a1886c9ded1be109404c7b51cd22d198d5ba445037de2685682`（新增历史迁移测试，9 项）。
- 索引/入口：`baf96f34ac9609ebba6e6d5703f768f804e6e5f4:science/README.md#sha256:45a135359a73da3581a7131dd8667abad652e30284e687b0e93158e6142d65bf`、`baf96f34ac9609ebba6e6d5703f768f804e6e5f4:CURRENT.md#sha256:eb60463db12ff70313be9735fd8887c623f36df1d03130ba2d1991f3df11b28a`、`baf96f34ac9609ebba6e6d5703f768f804e6e5f4:README.md#sha256:05201a616219f17db2ed8c51ca2c0c62acec766977717f2057f5727e8f103f0c` 同步覆盖范围与 N043 阶段状态。

## 3. 验证

- `python3 -B science/network/query.py validate` → `OK: network valid (48 nodes, 63 edges, 7 branches)`。
- `python3 -B science/network/query.py verify-capabilities` → 7 能力/8 探针全部 PASS，`OK: all capability probes passed`。
- `python3 -B -m unittest science.network.test_network -q` → 9 tests OK（含 `test_history_migration_nodes_and_path`）。
- `python3 -B tools/check_docs.py` → `OK: links, evidence hash refs, node files and status tables valid`。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- 查询抽查：`path --to N042` 显示 `ROOT...C_N031 --informs--> N032 --derives--> N036 --derives--> N037 --derives--> N038 --derives--> N039 --derives--> N040 --derives--> N041 --informs--> N042`；`position` 摘要含 N036–N042 与已知缺口；`node --id N036` 含入/出边。
- 保护文件未改：`CHARTER.md`、`DEFINITION.md`、`GOVERNANCE.md`、`STRUCTURE.md`、`AGENTS.md`、`BASELINE.md`、历史节点、`science/network/network.json` 之外的既有能力脚本/结果、子项目均未修改（仅版本化修改地图/网络/README/tests/入口与 N043 节点文件）。

## 4. 边界与未证明事项

- 仍未迁移完整历史：N001–N003、N010–N018、N023–N025、N029、N034–N035 等缺完整活动节点；N043 自身未入图/网；N015/N040 网络工具与 N041 反事实工具未入能力清单。
- 未新增科学实验/真实数据；未改变 N026 `REFUTED`、N041 `INCONCLUSIVE`、E6b `partial`、MW-001 `RECORDED`、GAP-01 未开始。
- 关系中的外部触发/候选（`C_N031→N032`、`N039→N040`）已在 reason/地图标注；不当作单一因果；N042 REVIEW 7 条非阻塞注记保留，不静默重写 N042 产物。
- 独立复核：1/1 轮 I1 只读 AI 复核 PASS（无阻塞，7 条非阻塞注记）；非外部人类/I2。

## 5. 结果裁定

- 工程/治理验收：`PASS`（限定范围：N032/N033/N036–N042 历史迁入地图/网络与测试/入口同步；1 轮独立上下文 AI 复核 PASS；非外部人类/I2）。
- 科学/经验裁定：`N/A`（地图/网络/上下文迁移，不产生新经验主张；不改变 N026 `REFUTED`、N041 `INCONCLUSIVE`、E6b `partial`、MW-001 `RECORDED`、GAP-01 未开始等既有裁定）。
- 复核轮次与预算核对：1 / 1。
- 复核是否覆盖前提、继承假设与出处链：是；复核核验固定提交链、9 新节点 source_refs、23 新边、地图覆盖、保护文件未改与全部命令。
- 内部一致与外部/经验有效性分开：地图/网络/测试/检查器一致为工程证据；不证明历史完整、真实科学或 E6b。
- 非阻塞注记（保留，不阻断 PASS）：N032/N041 `status=completed` 未细分为 PARTIAL/INCONCLUSIVE（标题/摘要/引用/边理由保留）；N043 预注册导航短写；预复核入口“实施中”措辞（closure 更新）；2 条补充结构/信息边（N036→C_GOV、N042→Q_E6B）未在 N042 关系表列；N036→N037 边 reason 未提委方并行触发；测试对 N036 断言偏弱；`meta.version` 0.1→0.2 未在预注册单列。后续网络修订可补强，不在 closure 静默改已复核产物。

## 6. 认识变化与对现行规则影响

- 认识变化：N036–N042 曾未进入地图/网络；本次迁移后地图覆盖至 N042（N043 自身待后继）、网络可查询 N032/N033/N036–N042 的路径与关系；同时明确 N043 不是完整历史迁移。
- 对现行规则影响：`维持暂定`；不改 CHARTER/DEFINITION/GOVERNANCE/BASELINE；地图/网络为派生视图，与固定记录冲突仍以固定记录为准。
- 修订记录：无（预注册与旧节点未改）；在 N042 审计建议范围内执行迁移。

## 7. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`）；消费 N042 审计产物、N040/N041 网络 schema、地图/GAP 规则与固定证据；仍不宣称 `REUSED`。
- 改变的决定：将 N042 的“只建议”转为受控迁移；仅写入有固定记录的关系，对候选/外部触发显式标注；未迁入无证据活动或能力。
- 失败拒绝条件：若发现新边/节点无固定证据、地图归属与固定 RESULT 冲突、路径不可达、删改旧失败/阴性、把候选写成确定因果或升级 E6b/能力，则本迁移失败并回退；若后续固定记录显示关系不成立，按 §6.2 修订并保留旧版。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N042；来源：N042 RESULT/CURRENT_POSITION 候选 A 与 handoff 消费记录；`line_transition`：`none`。

## 8. 能力增量、目标距离与下一步

- 能力增量：地图/网络活动节点 +9、边 +23、分支更新；新增历史迁移测试；未增加科学判断能力/真实领域能力/能力节点清单（仍 7 能力/8 探针）。
- 目标距离：E6b 仍 `partial`；GAP-01 未开始；网络仍非完整历史（GAP-07）；无 I2 无前史窗口；完整科研推演网络尚未恢复。
- 下一步出处：若复核 PASS，下一步可预注册迁移剩余缺失历史（N001–N003/N010–N018/N023–N025/N029/N034–N035）与能力清单决定，或让 AI 使用更新后的网络做下一初衷选择；不得直接无预注册继续扩写；不再以纯功能扩张替代历史迁移。
