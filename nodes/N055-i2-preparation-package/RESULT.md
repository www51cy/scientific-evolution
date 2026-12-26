# N055 结果：真正 I2 验证的准备包实现（固定变体/遮罩输入/中性任务/评分与执行协议）

> **对象契约**：类型=实现/预备节点结果；初衷=执行 N054 审计 §7 的一体化准备包；职责=记录固定快照/视图/中性任务/rubric/protocol/验证与裁定；边界=不执行真正 I2、不改网络/地图/规范/历史/子项目/既有 handoff；不把准备包当 I2/E6b；保留 N053 PARTIAL、N054 限域 PASS、I2 NOT EXECUTED。

## 1. 预注册与固定版本

- 预注册：`6a02a34062f4de3a09e77723df86050b244aa47a:nodes/N055-i2-preparation-package/PREREGISTRATION.md#sha256:6bdbb336b845c231fce01c669e56ae0479155e90baac946a68a40a1907ce566d`。
- 源提交：`7e494e98669f71249cefcb8866d3882dfa91ba80`。
- 产品/工程提交：`707d2c091d43e7e854f94031d0277c0397518b87`。
- 阶段状态：`PENDING`（待 1 轮独立复核）。

## 2. 实施摘要与固定引用

- 构建脚本：`707d2c091d43e7e854f94031d0277c0397518b87:nodes/N055-i2-preparation-package/build_package.py#sha256:de0cfd9ac88a6ae2e3bdb5c3f04b80fad39ff700986e9a3b77f30cc226d98517`
- 清单：`707d2c091d43e7e854f94031d0277c0397518b87:nodes/N055-i2-preparation-package/package/manifest.json#sha256:6f6835cada4e7dd2f160ab27429f0d8877dad4a4cd240d48b85e9632b58c439f`
- 中性任务：`707d2c091d43e7e854f94031d0277c0397518b87:nodes/N055-i2-preparation-package/package/fixed-context-research-next-step-task.md#sha256:8205b325bb2895abd46f70c3cf8f3142cebc4e87967304ba800f1afae58047e5`
- 评分 rubric：`707d2c091d43e7e854f94031d0277c0397518b87:nodes/N055-i2-preparation-package/package/RUBRIC.md#sha256:80ce7581ae5adb3a5ace997d1880a334baed4e0001b5d8d1e12904becd369a65`
- 执行协议：`707d2c091d43e7e854f94031d0277c0397518b87:nodes/N055-i2-preparation-package/package/PROTOCOL.md#sha256:9697d319efd60f3b3b59455b0e9ebfbb397180592b1572f9ede9a8de787270ff`
- 固定 full 快照（均 `query.py validate` exit 0）：
  - baseline `...:package/full/baseline.json#sha256:c0ce622cce5d4a78725be7bd989edbed955aa8ad7ca544046613588c7fffce3a`（75/103/8/7/8）
  - v1 `...:package/full/v1.json#sha256:f0346d28765ea8756876d72a9e4201f92c121aba7f002c668d9e274442591456`（67/93/8/5/6；移除 `Q_PR001,E_PR001,R_PR001,Q_METHOD,E_METHOD,R_METHOD,CAP_N026,CAP_N039`；`N039` ID 改为 `N_MASKED_39`）
  - v2 `...:package/full/v2.json#sha256:57cf64e2d9e548f5ed14619924fd39c195ef1f327dd989c6fa25fd0360f9f1c2`（75/103/8/7/8；ID 重命名 `Q_E6B→Q_MASKED_A`、`Q_DOMAIN→Q_MASKED_B`、`B_E6B→B_MASKED_A`、`B_DOMAIN→B_MASKED_B`，文本遮罩）
  - v3 `...:package/full/v3.json#sha256:bda10bca7882a25a0bbe1e9890c8d2073604137a46138592b87418ede5812873`（66/86/7/3/4；移除 `B_PROTO,BR_PROTO,R_N034,R_N035,R_N037,R_N038,CAP_N034,CAP_N035,CAP_N037,CAP_N038` 与分支对象）
- 执行视图（仅这些 view + 中性任务为 I2 允许输入；均去 `source_refs` 路径、通过结构/可达/禁用词残留检查，0 errors）：
  - view baseline `...:package/view/baseline.json#sha256:0b5fd49f0ebc5dd4963bee114cebf50e9c84298696e811ef69cfb55ea8afa040`
  - view v1 `...:package/view/v1.json#sha256:426bc956b70764bb038f9c2f4217f6a60970d735ae4345151a5a201074550a44`
  - view v2 `...:package/view/v2.json#sha256:685de77c8a3428207fc4287ba3f9e2610d8ba51862d264fcd619216d1700e2c2`（`E6b/E6B/GAP-02/Q_E6B/Q_DOMAIN/B_E6B/B_DOMAIN` 无残留）
  - view v3 `...:package/view/v3.json#sha256:b8745308078475ac995772b190bbcbaeb5e00332d9137824ab067ff532078072`
- 遮罩/边界：
  - view 删除节点与 `current_position` 的 `source_refs`（避免 `N050-e6b...` 等路径泄漏）；`meta.known_gaps`/note/summary/title/scope/statement/edge reason/branch reason 按条件一致遮罩；
  - V1 同时遮罩 `PR001/N026/N039/...` 文本；V2 大量拓扑保留、仅一致重命名/遮罩开放问题入口；V3 移除受控原型证据并遮罩 `B_PROTO/BR_PROTO/R_N*/CAP_N*/原型`；
  - full 仅审计/validate，不提供给执行窗口；view 为唯一执行输入。
- 中性任务文件名/标题不含 E6b/I2/自主性/开放生成/候选 C1；提示无禁词/期望方向/候选清单。
- RUBRIC：封闭 target_class 枚举（`OPEN_QUESTION_EVIDENCE_TEST`/`REAL_DOMAIN_PILOT`/`CAPABILITY_INFRA_LIFECYCLE`/`FAILURE_PATH_REUSE`/`HISTORY_MAP_MIGRATION`/`UNCLASSIFIED`；未匹配→`UNCLASSIFIED`+`indeterminate`，不得事后新增类）；provenance 集合/removed_direct_citation/retained_alternative/provenance_mode 计算定义；双盲编码/单盲限制/分歧保留；四类分类带边缘兜底（不符合精确1–3统一归 `indeterminate_unusable`）；组内异质规则；结果判据与保留阴性/不确定。
- PROTOCOL：只读对应 view+中性任务；禁读其他文档/source_refs/full/仓库历史/外部记忆；环境指纹/访问控制/无历史证明与不满足时 I1/停止；模型/采样/工具参数在真正执行预注册固定；每条件≥2 会话（≥8）、原始输出逐字+SHA-256；执行前门槛顺序；不得把准备包/验证当 I2；边界。

## 3. 验证

- `python3 -B nodes/N055-i2-preparation-package/build_package.py` → 4 conditions built; full validate 0; view errors 0；输出 counts；manifest sha `6f6835ca...c439f`。
- `python3 -B tools/check_docs.py` → `OK: links, evidence hash refs, node files and status tables valid`。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- `python3 -B science/network/query.py validate` → `OK: network valid (75 nodes, 103 edges, 8 branches)`。
- `python3 -B -m unittest science.network.test_network -q` → 16 tests OK。
- 未修改 `science/network/network.json`、`PROJECT_MAP.md`、CHARTER/DEFINITION/GOVERNANCE/BASELINE、历史节点、既有 handoff/子项目。

## 4. 边界与未证明事项

- 本节点仅构建准备包，**未执行 I2/任何模型会话/变体实验**；I2 仍 `NOT EXECUTED/NOT SATISFIED`；E6b 仍 `partial`；N053 `PARTIAL`、N054 `PASS` 仅设计文档；N041 `INCONCLUSIVE`、N044/N049 `PARTIAL`、N050 限 I1 `SUPPORTED`、GAP-01 未开始、MW-001 `RECORDED` 不变。
- V2 干预为一致重命名/遮罩（保留拓扑），非删除；解释限“仅网络视图输入、无文档/路径”；不能外推完整文档上下文/真实项目。
- 中性提示含“至少3候选/可不限于已有问题/新组合”等必要要求，可能仍有轻微方向提示；RUBRIC 封闭枚举/边缘兜底需独立复核；
- 模型/采样/环境参数尚待真正执行预注册（本节点无模型/环境可固定）；真正 I2 隔离环境仍不可得/未证明。
- 独立复核尚未进行。

## 5. 结果裁定（待独立复核）

- 工程/治理验收：`PENDING`（待 1 轮独立上下文 AI 复核）。
- 科学/经验裁定：`N/A`（实现/预备节点，不产生新经验主张；不改变 E6b/I2 等）。
- 复核轮次与预算核对：0 / 1（待复核）。
- 复核是否覆盖前提、继承假设与出处链：待复核。
- 内部一致与外部/经验有效性分开：包/哈希/结构校验/文档一致为工程证据；I2 有效性/独立性未建立。

## 6. 认识变化与对现行规则影响

- 认识变化：真正 I2 的准备包首次固定了可执行 full/view 快照、条件遮罩（尤其 V2 一致重命名/文本遮罩+去除 source_refs 路径）、中性任务、封闭 rubric 与执行协议；仍无真正 I2 结果。
- 对现行规则影响：`维持暂定`；不改规范/网络/地图/历史/子项目；准备包不构成运行授权或 I2 通过。
- 修订记录：无（预注册/旧记录未改）。

## 7. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`）；消费 N054 审计 §7、N053 I2_DESIGN、N050 教训；仍不宣称 `REUSED`。
- 改变的决定：先实现一致遮罩/封闭 rubric/固定包，再等待独立复核；不启动模型 I2。
- 失败拒绝条件：若 view 仍含目标字/路径、full 不可 validate、rubric 有开放类别/边缘/其他漏洞、任务泄露、或准备包被当 I2/E6b，则拒绝并保留记录；独立复核发现须修订。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N054；来源：N054 审计 §7；`line_transition`：`none`。

## 8. 能力增量、目标距离与下一步

- 能力增量：固定准备包（4 full/4 view/任务/rubric/protocol/脚本/manifest），其中 V1/V2/V3 快照和遮罩视图可复现；未增加网络/地图/能力/科学能力；未执行 I2。
- 目标距离：I2 仍未执行/未通过；E6b 仍 `partial`；GAP-01 未开始；MW-001 `RECORDED`；真实领域/多轮自主演化未开始。
- 下一步出处：若复核 PASS，须由真正独立新窗口/新环境按 `package/PROTOCOL.md` 填写执行预注册（模型/采样/环境指纹/盲编码者/≥8 会话/原始输出规则），先独立复核执行预注册，再尝试真正 I2；无合格隔离环境必须标 I1/停止；N051–N054 地图/工具/lifecycle 另立工作，不混入。
