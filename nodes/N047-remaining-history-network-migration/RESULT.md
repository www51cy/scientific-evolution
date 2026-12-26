# N047 结果：剩余历史活动迁入科研推演网络

> **对象契约**：类型=建设/迁移节点结果；初衷=把仍缺的 18 个历史活动迁入网络并补最小边/状态/测试；职责=记录迁移、验证与裁定；边界=不改保护文件/历史/子项目/其他新旧节点/能力/科学裁定；不迁移 N043–N047。

## 1. 预注册与固定版本

- 预注册：`c2c868deb9a96aff87f3180efb38f06adb626c59:nodes/N047-remaining-history-network-migration/PREREGISTRATION.md#sha256:7ccd5ad147b8e190d5a136fdfd566a552f6d36515a6647acfc84942ac4303301`。
- 源提交：`c93c73d55115b4f0d26abf6c609a75496101422a`。
- 产品/工程提交：`ad2e7606c4ca922cc8bc024a6fa7ed9ece3f9872`。
- 复核对象结果版本：`6f51b403cbcbc1fa2521798094f2b22981c04896:nodes/N047-remaining-history-network-migration/RESULT.md#sha256:e3e84bc7e15a61a3d6d6d8e7e1d5f689fa6fccb4aa2f65e7177cf863f6665dac`。
- 复核：1/1 轮独立上下文 AI 复核 **工程/治理 PASS**（无阻塞，5 条非阻塞注记）；科学/经验 `N/A`；详见 [REVIEW.md](REVIEW.md)。

## 2. 实施摘要与固定引用

- 网络：`ad2e7606c4ca922cc8bc024a6fa7ed9ece3f9872:science/network/network.json#sha256:2a69923f2154593ba3ef84fb6ac9be93a577e5e873024757fd878143772ae395`
  - 节点 49→67（+18）：`N001`、`N002`、`N003`、`N010`–`N018`（9 个）、`N023`、`N024`、`N025`、`N029`、`N034`、`N035`。
  - 每节点 `source_refs` 绑定 `f7a1fa1...` 的 PREREG/RESULT/REVIEW（N024 无 REVIEW，仅 PREREG/RESULT，已在 scope 说明）；新增 `engineering_status`/`scientific_status`/`scope`，旧 `status` 保留。
  - 状态映射：N001/N002/N003/N012/N013/N014/N017/N018/N023/N024/N025/N029 `PASS`/`N/A`；N010 `PARTIAL`/`INCONCLUSIVE`；N011 `PASS`/`INCONCLUSIVE`；N015 `PASS`/`SUPPORTED_LIMITED`；N016 `PARTIAL`/`N/A`；N034/N035 `PASS`/`SUPPORTED_LIMITED`。
  - 边 65→93（+28）：定义/治理/结构链 `ROOT→N001→C_DEF/N002→C_GOV/N003`；五问链 `N009→N010→N011`；多窗口/检查器链 `C_GOV→N012→N013→N015→R_CHECK`、`N013→CAP_CHECKER`；基线/自主链 `C_GOV→N014`、`C_N006→N016→N017→C_DEF`；地图链 `C_GOV→N018→E_N019`；资产/协作链 `C_GOV→N023`、`C_GOV→N024→N025/N029→E_N030`；原型链 `N033→N034→N035`、`N034→R_N034`、`N035→R_N035`。所有外部/上下文触发边在 reason 中标注 `REPORTED/候选`，不写成确认单一因果。
  - 分支 8 不变：`B_MAIN.node_refs` 追加 N001/N002/N003/N023/N025/N029/N034/N035；`B_PROV.node_refs` 追加 N016/N017；未新增/删除分支。
  - 能力仍 7/探针 8；旧 49 节点/65 边/8 分支/旧 status/旧字段未改；`meta.version` 0.4→0.5；`meta.known_gaps` 更新为仍缺 N043–N047 自身/工具清单/lifecycle/部分分支归属；`current_position.summary` 更新。
- 测试：`ad2e7606c4ca922cc8bc024a6fa7ed9ece3f9872:science/network/test_network.py#sha256:08e88221401dde5c5c8f54cfd3c93fef0df8cadc755be5425c404944e62af3fb` 新增 `test_remaining_history_migration`（N001/N017/N034/N035 路径、N017 回流、known gaps），并更新既有 known-gap 断言为 `N043–N047 自身`；共 13 tests。
- 说明：`ad2e7606c4ca922cc8bc024a6fa7ed9ece3f9872:science/network/README.md#sha256:92762de5ef81c6b88973ce20bac35760d1216442d0027d584364df4a4843d706`、`ad2e7606c4ca922cc8bc024a6fa7ed9ece3f9872:science/README.md#sha256:5aeee40bbd58ba1cd380ad429a0d59f3f179ab87cbc0c61f25164e4fb5a8b7dc` 更新 67 节点/93 边/8 分支、N047 迁移与剩余缺口。

## 3. 验证

- `python3 -B science/network/query.py validate` → `OK: network valid (67 nodes, 93 edges, 8 branches)`。
- `python3 -B science/network/query.py verify-capabilities` → 7 能力/8 探针全 PASS。
- `python3 -B -m unittest science.network.test_network -q` → 13 tests OK。
- `python3 -B tools/check_docs.py` → `OK: links, evidence hash refs, node files and status tables valid`。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- 抽查：`path --to N001` 显示 `ROOT --expands--> N001`；`path --to N017` 显示 `C_N006 --informs--> N016 --derives--> N017`；`path --to N034/N035` 显示 `N033 --derives--> N034 --derives--> N035`；`node --id N017` 含 `N017 --returns_to--> C_DEF`；`position` known gaps 显示 N043–N047 等剩余缺口。
- 未改 `PROJECT_MAP.md`、CHARTER/DEFINITION/GOVERNANCE/BASELINE、历史节点、N044–N046 产物、子项目、能力节点/探针/旧节点/旧边。

## 4. 边界与未证明事项

- 仍非完整历史：N043–N047 自身未入网/地图；N027/N028 为 handoff 任务非节点；部分新节点未加入既有分支（未新增分支）；工具清单/lifecycle 缺口仍在；N044 历史残留未改。
- 外部/上下文触发边（`C_GOV→N012/N014/N018/N023/N024`、`N018→E_N019`、`N029→E_N030`）标为候选/REPORTED，未作为确认单一因果；N015/N034/N035 活动的科学裁定仅限固定环境。
- 未改变 E6b `partial`、GAP-01 未开始、N041 `INCONCLUSIVE`、MW-001 `RECORDED`；未增加科学能力/真实领域。
- 独立复核：1/1 轮 I1 只读复核 **工程/治理 PASS**（无阻塞，5 条非阻塞注记，见 [REVIEW.md](REVIEW.md)）；科学/经验 `N/A`。

## 5. 结果裁定

- 工程/治理验收：`PASS`（限定范围：18 剩余历史活动节点、28 最小边、状态字段/分支引用/测试/文档；1 轮独立上下文 AI 复核 PASS；非外部人类/I2）。
- 科学/经验裁定：`N/A`（历史迁移/工程节点，不产生新经验主张；E6b `partial`、GAP-01 未开始、N041 `INCONCLUSIVE`、MW-001 `RECORDED` 未升级）。
- 复核轮次与预算核对：1 / 1。
- 复核是否覆盖前提、继承假设与出处链：是；复核核验 53 条 source_refs、28 新边、旧节点/边/分支/能力不变、状态映射、13 tests 与保护文件未改。
- 非阻塞注记（保留，见 REVIEW §4）：CURRENT GAP-07 同步（closure 更新）；`C_GOV→N018` reason 未显式标候选/REPORTED（未改已复核产物，留待后续网络修订）；叙述短写 `f7a1fa1`；PREREG 缺显式核心判断小节；`current_position.source_refs` 未随摘要更新。
- 内部一致与外部/经验有效性分开：节点/边/状态/测试/文档一致为工程证据；不证明历史完整、真实科学或 E6b。

## 6. 认识变化与对现行规则影响

- 认识变化：N001–N035 历史活动（除 N027/N028 任务）均已进入网络；`N001` 等此前缺失活动可由查询恢复；仍缺 N043–N047 自身与部分分支/工具/lifecycle。
- 对现行规则影响：`维持暂定`；不改规范/基线/地图/历史；网络为派生视图，与固定记录冲突以固定记录为准。
- 修订记录：无（预注册/旧记录未改）。

## 7. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`）；消费 N042 活动账/关系候选、N044 GAP_AUDIT、N045 状态语义、N046 RESULT/REVIEW、18 节点固定文件；仍不宣称 `REUSED`。
- 改变的决定：完成 18 个剩余历史活动最小迁移并更新 known gaps；不迁移 N043–N047、不改地图/能力清单。
- 失败拒绝条件：若节点状态/边无固定依据、旧字段/拓扑/裁定被改、或外部触发被写成确认因果，则失败回退并保留记录；若后续发现错误按 §6.2 修订保留旧版。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N046；来源：N046 RESULT/REVIEW 与 N044 GAP_AUDIT；`line_transition`：`none`。

## 8. 能力增量、目标距离与下一步

- 能力增量：18 个历史活动节点、28 条最小边、B_MAIN/B_PROV 引用、1 项迁移测试；未增加科学能力/能力清单/真实领域。
- 目标距离：E6b 仍 `partial`；GAP-01 未开始；网络仍非完整历史（N043–N047 自身等）；无 I2 无前史窗口；MW-001 `RECORDED`。
- 下一步出处：若复核 PASS，下一步可迁移 N043–N047 自身/更新 PROJECT_MAP 覆盖、预注册 I2/开放 E6b 检验，或实施 `lifecycle`/其余 DQ；不自动执行。
