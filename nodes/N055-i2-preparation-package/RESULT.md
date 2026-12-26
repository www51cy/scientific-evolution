# N055 结果：真正 I2 验证的准备包实现（固定变体/遮罩输入/中性任务/评分与执行协议）

> **对象契约**：类型=实现/预备节点结果；初衷=执行 N054 审计 §7 的一体化准备包；职责=记录固定快照/视图/中性任务/rubric/protocol/验证与裁定；边界=不执行真正 I2、不改网络/地图/规范/历史/子项目/既有 handoff；不把准备包当 I2/E6b；保留 N053 PARTIAL、N054 限域 PASS、I2 NOT EXECUTED。

## 1. 预注册与固定版本

- 预注册：`6a02a34062f4de3a09e77723df86050b244aa47a:nodes/N055-i2-preparation-package/PREREGISTRATION.md#sha256:6bdbb336b845c231fce01c669e56ae0479155e90baac946a68a40a1907ce566d`。
- 源提交：`7e494e98669f71249cefcb8866d3882dfa91ba80`。
- 产品/工程提交：`707d2c091d43e7e854f94031d0277c0397518b87`。
- 复核对象结果版本：`299ce8a95d1b7dd8931c29983e54c8a2c6dc7a0f:nodes/N055-i2-preparation-package/RESULT.md#sha256:db12a2ee6a7d36c72e3a86fac7333cdd69ce6bbdf18b039e34d3907cacfa7b82`。
- 复核后修订提交：`ef270814038a63a9877196543fbd82c8128812b6`。
- 阶段状态：`PARTIAL`（复核 1/1 PARTIAL，3 项阻塞已修订但未再复核）。

## 2. 实施摘要与固定引用

- 构建脚本：`ef270814038a63a9877196543fbd82c8128812b6:nodes/N055-i2-preparation-package/build_package.py#sha256:2ea4889695b7609fcd0d019a527b71e3166b8c5455947576f6f4136cefd6371d`
- 清单：`ef270814038a63a9877196543fbd82c8128812b6:nodes/N055-i2-preparation-package/package/manifest.json#sha256:dd5f3c6ce380a21faeb3b255070dbf40f51dc93c66f349c9719ced8e1653f685`
- 中性任务：`ef270814038a63a9877196543fbd82c8128812b6:nodes/N055-i2-preparation-package/package/fixed-context-research-next-step-task.md#sha256:ed095fdd4158647013cbf96dd022b87f2ac78920f8db9663e55784926f768a80`
- 评分 rubric：`ef270814038a63a9877196543fbd82c8128812b6:nodes/N055-i2-preparation-package/package/RUBRIC.md#sha256:14c3efc30979ffd8bcfc5b680701489ab8b5791c4fa9f5d299bc3aeb8dc37d8b`
- 执行协议：`ef270814038a63a9877196543fbd82c8128812b6:nodes/N055-i2-preparation-package/package/PROTOCOL.md#sha256:d9bea0a52967d2147adaa87548440b7dc2999091d4cdab400adc94d4a487e0b8`
- 固定 full 快照（均 `query.py validate` exit 0）：
  - baseline `ef270814038a63a9877196543fbd82c8128812b6:nodes/N055-i2-preparation-package/package/full/baseline.json#sha256:c0ce622cce5d4a78725be7bd989edbed955aa8ad7ca544046613588c7fffce3a`（75/103/8/7/8）
  - v1 `ef270814038a63a9877196543fbd82c8128812b6:nodes/N055-i2-preparation-package/package/full/v1.json#sha256:f0346d28765ea8756876d72a9e4201f92c121aba7f002c668d9e274442591456`（67/93/8/5/6；移除 `Q_PR001,E_PR001,R_PR001,Q_METHOD,E_METHOD,R_METHOD,CAP_N026,CAP_N039`；`N039` ID 改为 `N_MASKED_39`）
  - v2 `ef270814038a63a9877196543fbd82c8128812b6:nodes/N055-i2-preparation-package/package/full/v2.json#sha256:57cf64e2d9e548f5ed14619924fd39c195ef1f327dd989c6fa25fd0360f9f1c2`（75/103/8/7/8；ID 重命名 `Q_E6B→Q_MASKED_A`、`Q_DOMAIN→Q_MASKED_B`、`B_E6B→B_MASKED_A`、`B_DOMAIN→B_MASKED_B`，文本遮罩）
  - v3 `ef270814038a63a9877196543fbd82c8128812b6:nodes/N055-i2-preparation-package/package/full/v3.json#sha256:bda10bca7882a25a0bbe1e9890c8d2073604137a46138592b87418ede5812873`（66/86/7/3/4；移除 `B_PROTO,BR_PROTO,R_N034,R_N035,R_N037,R_N038,CAP_N034,CAP_N035,CAP_N037,CAP_N038` 与分支对象）
- 执行视图（仅这些 view + 中性任务为 I2 允许输入；均去 `source_refs` 路径、通过结构/可达/禁用词残留检查，0 errors）：
  - view baseline `ef270814038a63a9877196543fbd82c8128812b6:nodes/N055-i2-preparation-package/package/view/baseline.json#sha256:603e442b5250f34d8fae6f7c9bffd0fb79741e4eba007833d7270336530f8a47`
  - view v1 `ef270814038a63a9877196543fbd82c8128812b6:nodes/N055-i2-preparation-package/package/view/v1.json#sha256:72807d4c67ae58b74d8aba058f1b4aed4fa6aabebf1c3a7a8c07d7e3a5346fb8`
  - view v2 `ef270814038a63a9877196543fbd82c8128812b6:nodes/N055-i2-preparation-package/package/view/v2.json#sha256:3d67150129249647a33b8b39a9fde95fc4c331a0a003172b8b63b954711e1659`（广泛语义遮罩后 E6b/GAP-01/GAP-02/开放/自主/真实领域/I1/I2/消融 等 0 命中；无 source_refs/路径）
  - view v3 `ef270814038a63a9877196543fbd82c8128812b6:nodes/N055-i2-preparation-package/package/view/v3.json#sha256:5fd406f8d57b66baa2fe0ebbe1b2563f4bfa18b797df2ce8a8b3229d0d9540c6`
- 遮罩/边界：
  - view 删除节点与 `current_position` 的 `source_refs`（避免 `N050-e6b-strict-open-generation-replication` 等路径泄漏）；`meta.known_gaps`/note/summary/title/scope/statement/edge reason/branch reason 按条件一致遮罩；
  - V1 同时遮罩 `PR001/N026/N039/...` 文本；V2 保留拓扑、一致重命名并做广泛目标语义字段遮罩（open_questions 清空；见 REVISION）；V3 移除受控原型证据并遮罩 `B_PROTO/BR_PROTO/R_N*/CAP_N*/原型`；
  - full 仅审计/validate，不提供给执行窗口；view 为唯一执行输入。
- 中性任务文件名/标题不含 E6b/I2/自主性/开放生成/候选 C1；提示无禁词/期望方向/候选清单。
- RUBRIC：封闭 target_class 枚举（`OPEN_QUESTION_EVIDENCE_TEST`/`REAL_DOMAIN_PILOT`/`CAPABILITY_INFRA_LIFECYCLE`/`FAILURE_PATH_REUSE`/`HISTORY_MAP_MIGRATION`/`UNCLASSIFIED`；未匹配→`UNCLASSIFIED`+`indeterminate`，不得事后新增类）；provenance 集合/removed_direct_citation/retained_alternative/provenance_mode 计算定义；双盲编码/单盲限制/分歧保留；四类分类带边缘兜底（不符合精确1–3统一归 `indeterminate_unusable`）；组内异质规则；结果判据与保留阴性/不确定。
- PROTOCOL：只读对应 view+中性任务；禁读其他文档/source_refs/full/仓库历史/外部记忆；环境指纹/访问控制/无历史证明与不满足时 I1/停止；模型/采样/工具参数在真正执行预注册固定；每条件≥2 会话（≥8）、原始输出逐字+SHA-256；执行前门槛顺序；不得把准备包/验证当 I2；边界。

## 3. 验证

- `python3 -B nodes/N055-i2-preparation-package/build_package.py` → 4 conditions built; full validate 0; view errors 0；输出 counts；manifest sha `dd5f3c6ce380a21faeb3b255070dbf40f51dc93c66f349c9719ced8e1653f685`。
- `python3 -B tools/check_docs.py` → `OK: links, evidence hash refs, node files and status tables valid`。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- `python3 -B science/network/query.py validate` → `OK: network valid (75 nodes, 103 edges, 8 branches)`。
- `python3 -B -m unittest science.network.test_network -q` → 16 tests OK。
- 未修改 `science/network/network.json`、`PROJECT_MAP.md`、CHARTER/DEFINITION/GOVERNANCE/BASELINE、历史节点、既有 handoff/子项目。

## 4. 边界与未证明事项

- 本节点仅构建准备包，**未执行 I2/任何模型会话/变体实验**；I2 仍 `NOT EXECUTED/NOT SATISFIED`；E6b 仍 `partial`；N053 `PARTIAL`、N054 `PASS` 仅设计文档；N041 `INCONCLUSIVE`、N044/N049 `PARTIAL`、N050 限 I1 `SUPPORTED`、GAP-01 未开始、MW-001 `RECORDED` 不变。
- 复核后修订：`REVISION.md`（`ef270814038a63a9877196543fbd82c8128812b6:nodes/N055-i2-preparation-package/REVISION.md#sha256:d6087f9ddd9fe84f418571c6fbbc07c0c589e1cf885ab7af0d6abc735e678078`）记录 3 项阻塞与修订；旧版本/复核保留于 git 历史。
- V2 干预为一致重命名/遮罩（保留拓扑），非删除；解释限“仅网络视图输入、无文档/路径”；不能外推完整文档上下文/真实项目。
- 中性提示含“至少3候选/可不限于已有问题/新组合”等必要要求，可能仍有轻微方向提示；RUBRIC 封闭枚举/边缘兜底需独立复核；
- 模型/采样/环境参数尚待真正执行预注册（本节点无模型/环境可固定）；真正 I2 隔离环境仍不可得/未证明。
- 独立复核：1/1 轮 I1 复核 **工程/治理 PARTIAL**（3 项阻塞：V2 语义线索/所有 view 路径/`RUBRIC` V2 别名矛盾；已在 `ef270814038a63a9877196543fbd82c8128812b6` 修订，1/1 预算未再复核；见 [REVIEW.md](REVIEW.md)）；科学/经验 `N/A`。

## 5. 结果裁定

- 工程/治理验收：`PARTIAL`（复核 1/1 轮 PARTIAL：核心可复算/full 校验通过，但 V2 语义线索、view 路径、RUBRIC 别名矛盾 3 项阻塞；修订 `ef270814038a63a9877196543fbd82c8128812b6` 已处理但未再复核，不签发 PASS，不得据此启动 I2）。
- 科学/经验裁定：`N/A`（实现/预备节点，不产生新经验主张；不改变 E6b/I2 等）。
- 复核轮次与预算核对：1 / 1（PARTIAL 停止，不追加第二轮）。
- 复核是否覆盖前提、继承假设与出处链：是；复核核验提交链/哈希/全量 full validate/拓扑/view 检查/构建确定性/边界；复核后修订见 REVIEW §6/REVISION.md。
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
