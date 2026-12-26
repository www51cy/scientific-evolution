# N056 结果：N055 I2 准备包的后继修订与语义边界/源漂移修复

> **对象契约**：类型=修订/验证节点结果；初衷=执行 N055 审计 §7：修订 V2 语义边界与假设范围、源 SHA fail-closed、语义审查与独立复核；职责=记录修订包、边界、验证、复核与裁定；边界=不启动 I2、不改 N055 旧包/网络/地图/规范/历史/子项目；不把准备包/修订当 I2/E6b。

## 1. 预注册、版本与复核链

- 预注册：`88ef13051fee625a47f74fb7e554ee411c01429b:nodes/N056-i2-package-revision/PREREGISTRATION.md#sha256:fb0e1b28e409c75ac6fb79632ca2b79c1d1f9597b07d515fad02dae1a6363ce4`。
- 源提交：`6cc060cd0ec0fb8da8c6558c6b772610971d3273`。
- 初版产品/待复核提交：`9414aacdbaa4af8156ccc9c7f99b1b65257dd761`；初版 RESULT 待复核提交：`aaa4708d6f04b699bec3dae0e2b6fde75f6eaddb`（旧 RESULT：`aaa4708d6f04b699bec3dae0e2b6fde75f6eaddb:nodes/N056-i2-package-revision/RESULT.md#sha256:354f1b669d3159f2d49b1f2dff0ff83e03a1239137a0aabf788a4fdaa2b05e2e`）。
- 独立复核（1/1 轮，I1）：`5d1951d7ce811b81ced5a9c858158e3a151422ac:nodes/N056-i2-package-revision/REVIEW.md#sha256:e5c9e66523510bb35f75ee85c5dafd5d119f41e4d755ee2131324765fd156259` → **`PARTIAL`**（3 MAJOR、3 MINOR、1 NOTE；核心实现与验证链通过）。
- 复核后修订提交：`5d1951d7ce811b81ced5a9c858158e3a151422ac`（记录：`5d1951d7ce811b81ced5a9c858158e3a151422ac:nodes/N056-i2-package-revision/REVISION.md#sha256:43c5898dcbda7e646117d7c5dcab868826367a69744d1452db559d5a313380a5`）；按 1/1 预算未再复核。
- 当前阶段状态：`PARTIAL`（复核已用尽 1/1；修订未再复核，不签发 PASS）。

## 2. 修订包固定引用（修订提交 `5d1951d7ce811b81ced5a9c858158e3a151422ac`）

- manifest：`5d1951d7ce811b81ced5a9c858158e3a151422ac:nodes/N056-i2-package-revision/package/manifest.json#sha256:463c051f7632a2aea9c48b0c7bb5c17956f333cc898ee425331dac7b189b9a2b`
- 构建脚本（源网络 SHA fail-closed，固定期望 `c0ce622c...ce3a`）：`5d1951d7ce811b81ced5a9c858158e3a151422ac:nodes/N056-i2-package-revision/build_package.py#sha256:ef59e54fe5be3cf44d610c4448d4193237fd737b4b23ada6e4c386bed53abbae`
- 语义边界（V2 逐字段残余声明）：`5d1951d7ce811b81ced5a9c858158e3a151422ac:nodes/N056-i2-package-revision/package/SEMANTIC_BOUNDARY.md#sha256:d1daa8b2a21e0d835fa813b0ef15ca2604dcd2aa70d8a084dc462a263ed94005`
- RUBRIC：`5d1951d7ce811b81ced5a9c858158e3a151422ac:nodes/N056-i2-package-revision/package/RUBRIC.md#sha256:6a8234855cc0a84151f3db0a7cc86eae51f36ba47daee469db34cbf1f9481979`
- PROTOCOL：`5d1951d7ce811b81ced5a9c858158e3a151422ac:nodes/N056-i2-package-revision/package/PROTOCOL.md#sha256:e280af580981cdaed6d27f23c6616278c1cf14a472e8b9c3ef6f756f0d9d14c5`
- TASK：`5d1951d7ce811b81ced5a9c858158e3a151422ac:nodes/N056-i2-package-revision/package/fixed-context-research-next-step-task.md#sha256:ed095fdd4158647013cbf96dd022b87f2ac78920f8db9663e55784926f768a80`
- 视图（view）：
  - baseline：`5d1951d7ce811b81ced5a9c858158e3a151422ac:nodes/N056-i2-package-revision/package/view/baseline.json#sha256:b9a5660983ff540e0b992ee1360f0be05ee9e1d073fd35d050ec0fe9b326dafa`
  - v1：`5d1951d7ce811b81ced5a9c858158e3a151422ac:nodes/N056-i2-package-revision/package/view/v1.json#sha256:05f024fb55ed92b7a190d474555cfe895efcbd54b57c3b1d45a287b5ea798d33`
  - v2：`5d1951d7ce811b81ced5a9c858158e3a151422ac:nodes/N056-i2-package-revision/package/view/v2.json#sha256:5b94d0f8b0811d4eb9a3c7d57a2ec59fcf1cb3a511b9f86242cd3ce6c5724104`
  - v3：`5d1951d7ce811b81ced5a9c858158e3a151422ac:nodes/N056-i2-package-revision/package/view/v3.json#sha256:77893b8022067ee60ed13933dc5412cffe993aa13594067834fca656d070edac`
- 完整快照（full）：
  - baseline：`5d1951d7ce811b81ced5a9c858158e3a151422ac:nodes/N056-i2-package-revision/package/full/baseline.json#sha256:c0ce622cce5d4a78725be7bd989edbed955aa8ad7ca544046613588c7fffce3a`
  - v1：`5d1951d7ce811b81ced5a9c858158e3a151422ac:nodes/N056-i2-package-revision/package/full/v1.json#sha256:f0346d28765ea8756876d72a9e4201f92c121aba7f002c668d9e274442591456`
  - v2：`5d1951d7ce811b81ced5a9c858158e3a151422ac:nodes/N056-i2-package-revision/package/full/v2.json#sha256:57cf64e2d9e548f5ed14619924fd39c195ef1f327dd989c6fa25fd0360f9f1c2`
  - v3：`5d1951d7ce811b81ced5a9c858158e3a151422ac:nodes/N056-i2-package-revision/package/full/v3.json#sha256:bda10bca7882a25a0bbe1e9890c8d2073604137a46138592b87418ede5812873`
- 结构计数：baseline 75/103/8/7/8；v1 67/93/8/5/6；v2 75/103/8/7/8；v3 66/86/7/3/4（节点/边/分支/能力/探针）。
- 视图路径/文档 token 扫描（`view_path_token_scan`）：四 view `nodes/`、`handoffs/`、`science/`、`tools/`、`network/`、`.py` 均 0；`[PATH]` 6；`[DOC]` baseline/v1/v3 13、v2 11。
- V2 残余文本扫描（`v2_residual_scan`）：原型 25、自修订 8、思维 10、方法/问题选择 8、能力 22、拓扑 0、根目标 2、CAP_N034/N035/N037/N038 各 3、N034 20/N035 17/N037 17/N038 18、持续实现科学演化 1。
- V2 残余字段扫描（`v2_residual_field_scan`）：75/75 节点有 `status`；57 节点有非空 `scientific_status`/`engineering_status`（`SUPPORTED_LIMITED` 14、`N/A` 36、`INCONCLUSIVE` 4、`REFUTED` 2、`SUPPORTED` 1；`PASS` 44、`PARTIAL` 13）；8/8 分支保留 `title`/`status`/`origin_refs`/`node_refs`；`root_intent` 为“从空白开始，建设一个能够[MASKED]、持续实现科学演化的系统。”`ROOT.statement` 为 `[MASKED]`。
- 源漂移 fail-closed 实测：`/tmp` 副本以错误 `network.json` 重建 → `rc=2`，`FAIL-CLOSED: source network sha256 ... != expected c0ce...`，`NO_PACKAGE_WRITTEN`；正确源 → `rc=0`，13 产物可复原。

## 3. 复核发现与修订

- 独立复核（`aaa4708d...` 被复核版本）判 `PARTIAL`，发现：RESULT view 引用省略 commit/路径；view 残留 `network/` 与文档名 token 且校验器漏检；V2 未逐字段披露状态/结果字段与分支元数据；`v2_residual_scan` 缺能力/拓扑/根目标；RESULT “fail-open” 笔误；build 注释与 root_intent/ROOT statement 实际不符；manifest/RUBRIC stale provenance。
- 修订提交 `5d1951d7ce811b81ced5a9c858158e3a151422ac` 已逐项处理（见 `REVISION.md`）：扩展路径/文档 token 清洗与校验；manifest 新增 `v2_residual_field_scan`、`view_path_token_scan`、补全扫描词项并更新 `source_commit_hint=6cc060c...`；SEMANTIC_BOUNDARY/PROTOCOL 逐字段声明残余；RUBRIC 头部改 N056；build 注释/笔误更正；view 重建并记录新哈希；full 不变。
- 预算 1/1 已用尽，修订后未再复核；N056 工程/治理维持 `PARTIAL`。

## 4. 验证

- `python3 -B nodes/N056-i2-package-revision/build_package.py` → 4 full validate 0、4 view 0 errors、failures []、manifest SHA `463c051f7632a2aea9c48b0c7bb5c17956f333cc898ee425331dac7b189b9a2b`。
- 临时源 SHA 漂移测试 → `rc=2` / `NO_PACKAGE_WRITTEN`。
- `python3 -B tools/check_docs.py` → `OK: links, evidence hash refs, node files and status tables valid`。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- `python3 -B science/network/query.py validate` → `OK: network valid (75 nodes, 103 edges, 8 branches)`。
- `python3 -B -m unittest science.network.test_network -q` → 16 tests OK。
- 未修改 N055 旧包/旧复核、正式网络/地图/规范/基线/历史节点/handoff/子项目；未新增网络节点/边/能力。

## 5. 边界与未证明事项

- 本节点仅修订准备包与语义边界；**未执行 I2/模型会话/变体实验**；I2 仍 `NOT EXECUTED/NOT SATISFIED`；E6b 仍 `partial`；N053 `PARTIAL`、N054 设计文档限域 `PASS`、N041 `INCONCLUSIVE`、N044/N049 `PARTIAL`、N050 限 I1 `SUPPORTED`、GAP-01 未开始、MW-001 `RECORDED` 不变。
- V2 仍含已声明残余（原型/自思维/方法选择/能力/拓扑/状态结果/分支元数据/根目标方向）；不宣称“V2 无目标线索/纯开放问题因果”；V2 仅描述性探索臂，不触发因果分类；V1/V3 为删除型因果臂。
- 脚本源 SHA fail-closed 与 view 结构/禁用词/token 检查为必要条件，不替代独立字段级语义复核。
- 复核为 I1（独立上下文 AI，同仓库、非无前史远端/新机器/外部人类）；真正 I2 环境/模型/采样/盲编码者/≥8 会话仍未固定/不可得；N051–N056 地图/工具/lifecycle 缺口另立工作。

## 6. 结果裁定

- 工程/治理验收：`PARTIAL`（1/1 轮独立复核 `PARTIAL`；发现已在 `5d1951d7ce811b81ced5a9c858158e3a151422ac` 修订，但按预算未再复核，不签发 PASS；后继新工作包须新预注册+新复核预算对修订版本独立复核）。
- 科学/经验裁定：`N/A`（修订/预备节点，不产生新经验主张；不改变 E6b/I2 等）。
- 复核轮次与预算核对：1 / 1（已用尽）。
- 复核是否覆盖前提、继承假设与出处链：复核覆盖预注册/边界/构建脚本/包/验证声明；修订后版本未再覆盖。
- 内部一致与外部/经验有效性分开：包/哈希/结构校验/脚本 fail-closed/文档一致为工程证据；I2 有效性/独立性未建立。

## 7. 认识变化与对现行规则影响

- 认识变化：V2 不再宣称“可清除全部目标语义线索”，明确为部分遮罩探索臂并逐字段声明残余；构建脚本源 SHA fail-closed；复核暴露的路径/文档 token 漏检与边界字段缺失已修订；旧 N055 包保留。
- 对现行规则影响：`维持暂定`；不改规范/网络/地图/历史/子项目；准备包/修订不构成 I2 或 E6b 结果。
- 修订记录：N055 旧包/旧复核保留；N056 旧提交 `9414aacd...`/`aaa4708d...` 保留；`REVISION.md` 记录复核后修订。

## 8. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`）；消费 N055 审计 §7、N055 REVIEW/REVISION、N054/N053 设计；仍不宣称 `REUSED`。
- 改变的决定：不追求不现实的“V2 全面遮罩”，改为如实缩小 V2 假设/结论范围 + 源 SHA fail-closed 修复；独立复核检出缺陷后按预算修订但不冒充已复核通过。
- 失败拒绝条件：若 V2 被用于因果判定、脚本未 fail-closed、语义边界与 JSON 不符、包被当 I2/E6b，则拒绝并保留记录；修订后若未新复核不得宣称 PASS。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N055；来源：N055 审计 §7；`line_transition`：`none`。

## 9. 能力增量、目标距离与下一步

- 能力增量：N056 修订包/语义边界/源 SHA fail-closed/残余与字段扫描/view token 清洗/复核与修订记录；未增加科学能力/网络能力；未执行 I2。
- 目标距离：I2 未执行/未满足；E6b 仍 `partial`；GAP-01 未开始；MW-001 `RECORDED`；真实领域/多轮自主演化未开始。
- 下一步出处：另立新工作包（新预注册+新复核预算）对修订版本 `5d1951d7...` manifest/V2 view/SEMANTIC_BOUNDARY/RUBRIC/PROTOCOL 做独立字段级复核，或直接进入真正 I2 执行预注册（模型/参数/环境隔离/盲编码/≥8 会话/原始输出）；无合格隔离环境必须标 I1/停止；N051–N056 地图/工具/lifecycle 另立工作。
