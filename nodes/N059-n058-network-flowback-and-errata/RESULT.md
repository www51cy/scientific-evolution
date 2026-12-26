# N059 结果：N058 结果回流科研推演网络/地图（含 Q_GAP04 下一轮问题）与 N058 勘误

> **对象契约**：类型=建设/回流迁移节点结果；初衷=执行 2026-12-26 N058 C 线远端审计 §4/§7.2/§7.3/§3.3：把 N058 登记入 PROJECT_MAP 与 network，登记出处/下一轮问题关系，并记录 N058 勘误；职责=记录迁移、节点/边/地图/测试、勘误、复核与裁定；边界=不改 N058 固定产物/旧节点/规范/基线/历史/子项目；不增能力；不执行下一轮 C 研究/B 线复核/I2；不把 N058 回流写成 E6b/自主连续闭环/真实领域。

## 1. 预注册、版本与复核链

- 预注册（原提交）：`49576ff041441157847fdd9013de0799579c78fb:nodes/N059-n058-network-flowback-and-errata/PREREGISTRATION.md#sha256:280e899ca9784962268c627b0524604cc735ac86d17724da14059f9439d1ba04`；
- 预注册哈希引用订正（提交实施前校验；内容未变，仅改正 PROJECT_MAP 固定引用 `2d5c2612...`→`eeedd2691c59a7b313960382dd51fc7da1ae376568c616eba102c21d471d37c1`；旧版保留于 git 历史）：`76853d7297b45ceaf6ef8e392d3cc57c1c60267f:nodes/N059-n058-network-flowback-and-errata/PREREGISTRATION.md#sha256:268ae0c48eceb443f0cea35ee8b8d535abfb6d81974fac357ae3f229a39bc3e5`。
- 固定源提交：`b2c851e00fd0350134be59523d099274d7043f26`。
- 产品/工程提交：`ad3434b3bea286c836f368092ff2df6a1a0b436c`；待复核结果提交：`00a8e90f88550d9ccdc34642a0c20c1626097579`；复核后修订提交：`0d377a9105c247b81744a8775c64e250faecd196`。
- 独立复核（1/1 轮，I1）：`0d377a9105c247b81744a8775c64e250faecd196:nodes/N059-n058-network-flowback-and-errata/REVIEW.md#sha256:43700ab1641704f138aebae0a7c9272bb90b823623697ab91a9906bdf8efc774`（对象提交 `00a8e90f88550d9ccdc34642a0c20c1626097579`）→ **`PARTIAL`**（无 BLOCKER/MAJOR；2 MINOR、4 NOTE；核心回流/哈希/测试/ERRATA 全部通过并实际复跑）。
- 修订记录：`0d377a9105c247b81744a8775c64e250faecd196:nodes/N059-n058-network-flowback-and-errata/REVISION.md#sha256:9ed481a85d433729faf126ccda5b9cad339aa19d8a9b5558585a98c02f400758`。
- 当前阶段状态：`PARTIAL`（1/1 复核 PARTIAL；文档口径发现已修订但未再复核，不签发 PASS）。

## 2. 实施摘要与固定引用

- 网络：`ad3434b3bea286c836f368092ff2df6a1a0b436c:science/network/network.json#sha256:d745687bed3c295e9a3557e8a9a5cdfebb36b1a3f4ca1653b0a9da0c1bcd50a6`
  - 节点 81→83：新增 `N058`（kind=experiment，status=completed，engineering `PARTIAL`，scientific `REFUTED`，scope「给定条件下固定快照受控研究（S0–S3，10 注入）；复合假设否证；H2 R9 局部支持；复核 1/1 PARTIAL，文档/口径修订未再复核；非真实领域/不证明 E6b/I2」；source_refs 为 `b2c851e00fd0350134be59523d099274d7043f26` 的 PREREG/RESULT/REVIEW/EXPERIMENT/REVISION）与 `Q_GAP04`（kind=question，status=open_partial，下一轮问题；source_refs 为 N058 RESULT/EXPERIMENT）。
  - 边 109→111：`N015 --informs--> N058`（N015 D6–D9 漏检/未测误报率构成研究缺口；审计 §8.2 触发 C 线）、`N058 --informs--> Q_GAP04`（N058 REFUTED/局部支持结果引出下一轮问题；未执行）；无其他边；未增能力节点/探针（7/8）。
  - 分支/元数据：`B_MAIN.node_refs` 追加 N058、Q_GAP04；其余 7 分支不变；旧 81 节点/109 边/旧 status/能力/探针不变；`meta.version` 0.9→1.0；`meta.note` 记录 N059；`meta.known_gaps` 更新（N001–N056 历史 + N058 研究节点覆盖；N057 未入网；C 线首轮 N058 已执行/REFUTED/R9 局部支持，下一轮 Q_GAP04 未执行，真实领域 GAP-01 未开始，不证明自主连续闭环；保留工具清单/lifecycle/分支/跨问题能力继承缺口、E6b partial/I2 未执行）；`current_position.summary` 更新；`open_questions` 追加 Q_GAP04；`source_refs` 追加 N058 RESULT/REVIEW。
- 地图：`ad3434b3bea286c836f368092ff2df6a1a0b436c:PROJECT_MAP.md#sha256:da8379bd94e81bf56f1d1cff6927de22f617772ac368cef8ce2bb3aed139cdad`（节点表 +N058；L001 状态/引用 +N058；关系表 +N015→N058、+N058→Q_GAP04；覆盖说明 N001–N056 历史 + N058 研究节点、N057 未入图；§3.2 网络行 83/111/8 与 C 线 N058 行；GAP-04/GAP-07 更新；旧 N001–N056 记录未改）。
- 测试：`ad3434b3bea286c836f368092ff2df6a1a0b436c:science/network/test_network.py#sha256:3e16dba19ea4a769c9014c7e15ef9a4b4ccfb060a9c0ad271f0b71fec8ab4a29` 新增 `test_n058_network_flowback`，同步既有版本/摘要断言；共 18 tests。
- 说明：`ad3434b3bea286c836f368092ff2df6a1a0b436c:science/network/README.md#sha256:1cf51757574164bce7eba0be8a95586134ed60a00e7a6d9793bff9be7ef21cab`、`ad3434b3bea286c836f368092ff2df6a1a0b436c:science/README.md#sha256:c905b49980ddc6b8026623c0095915203047f650e0c48f3a6b237a8d22ab0e54`。
- N058 勘误：`ad3434b3bea286c836f368092ff2df6a1a0b436c:nodes/N058-c-line-checker-detection-study/ERRATA.md#sha256:9cdb337e04039882b521d6cba1fbde5d595541b6646da8e86430765915ff1587`（记录审计 §3.3：输出路径表述（临时 worktree 在 `/tmp`，最终 `results.json` 写节点目录）、`extended_detected` 指标语义、R6/R8/R9 实现/范围边界；不改 N058 固定产物；N058 仍 PARTIAL/REFUTED）。

## 3. 验证（独立复核已实际复跑；原待办保留说明）

- `python3 -B science/network/query.py validate` → `OK: network valid (83 nodes, 111 edges, 8 branches)`。
- `python3 -B science/network/query.py verify-capabilities` → 7 能力/8 探针全 PASS。
- `python3 -B -m unittest science.network.test_network -q` → 18 tests OK。
- `python3 -B tools/check_docs.py` → `OK: links, evidence hash refs, node files and status tables valid`。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- 原实施阶段“待最终复核前复跑/待复跑”待办已由独立复核实际复跑完成（见 `REVIEW.md` §4：全部 exit 0）；未改 N058 固定产物/N051–N057 既有文件/规范/基线/历史/子项目/能力；未执行下一轮 C/B 线/I2。

## 4. 复核发现与修订

- 独立复核（对象 `00a8e90f88550d9ccdc34642a0c20c1626097579`）判 `PARTIAL`：无 BLOCKER/MAJOR；核心网络/地图/哈希/测试/ERRATA/保护文件均通过（复核者实际复跑全部检查与测试）。
- MINOR：RESULT §7“修订记录：无/预注册未改”与预注册哈希订正记录矛盾；RESULT §2 标题残留“（产品提交待固定）”。NOTE：§3“待复跑”注记、笔误“出处处”、叙述缩写、Q_GAP04 `open_partial` 语义。
- 修订提交 `0d377a9105c247b81744a8775c64e250faecd196` 记录 `REVISION.md`；更新后的 `RESULT.md` 已更正标题、§7 修订记录（预注册哈希订正、N058 勘误、复核后修订）、笔误、§3 复跑状态与叙述缩写；网络/地图/ERRATA/预注册内容未改。
- 预算 1/1 已用尽，修订后未再复核；N059 工程/治理维持 `PARTIAL`。
- 远端推进说明：复核对象 `00a8e90...` 之后远端新增审计归档 `291656e`/`f26e30c`/`2984dac`（仅新增 `handoffs/20261226-n058-n059-audit-and-next-step.md` 与导航）；本节点不改变这些提交，审计 §7 下一步另立节点处理。

## 5. 边界与未证明事项

- 本节点仅做网络/地图回流与勘误；未执行下一轮 C 线研究（Q_GAP04 未执行）；未做 B 线（N056 修订再复核/I2）；E6b 仍 `partial`；I2 `NOT EXECUTED/NOT SATISFIED`；MW-001 `RECORDED`；GAP-01 未开始；N058 `PARTIAL/REFUTED`、N053/N055/N056/N057 `PARTIAL`、N054 限设计文档 `PASS` 不变。
- 网络仍非完整历史：N057 迁移/审计节点未入网；N015/N040/N041 工具未入能力清单；lifecycle 未实施；部分分支归属未登记；能力继承仅工具/探针调用审计、跨问题复用未证明。
- N058 研究由外部裁决工作包触发，不证明 AI 无前史自主选择研究问题或连续闭环；网络回流/节点存在不代表科学能力/E6b。
- 复核为 I1（独立上下文 AI，同仓库、非无前史远端/新机器/外部人类）；非 I2 验证或外部审计；修订后版本未再复核。

## 6. 结果裁定

- 工程/治理验收：`PARTIAL`（1/1 轮独立复核 `PARTIAL`：核心回流/哈希/测试/ERRATA 通过，文档口径发现已在 `0d377a9105c247b81744a8775c64e250faecd196` 修订，按预算未再复核，不签发 PASS；后继新工作包须新预注册+新复核预算）。
- 科学/经验裁定：`N/A`（迁移/回流/勘误节点；不产生新经验主张；不改变 N058 `REFUTED`/E6b/I2 等）。
- 复核轮次与预算核对：1 / 1（已用尽）。
- 复核是否覆盖前提、继承假设与出处链：是；复核核验预注册顺序/哈希、N058/Q_GAP04 字段/2 边、旧节点/能力/探针保护、地图/入口同步、ERRATA、保护文件并实际运行全部校验测试；修订后版本未再覆盖。
- 内部一致与外部/经验有效性分开：迁移/哈希/测试/勘误一致为工程证据；网络回流不代表科学能力/闭环。

## 7. 认识变化与对现行规则影响

- 认识变化：N058 结果与 Q_GAP04 进入可查询网络/地图（83/111/8，meta 1.0）；N058 勘误明确输出路径/指标/规则边界；N057 仍未入网。
- 对现行规则影响：`维持暂定`；不改规范/基线/历史；网络/地图为派生视图；N058 结果已回流但不升级裁定。
- 修订记录：预注册哈希引用订正（`49576ff...`→`76853d7...`，旧版保留，内容未变）；N058 勘误为新增记录；复核后文档/口径修订见 `0d377a9105c247b81744a8775c64e250faecd196:nodes/N059-n058-network-flowback-and-errata/REVISION.md#sha256:9ed481a85d433729faf126ccda5b9cad339aa19d8a9b5558585a98c02f400758`。

## 8. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`）；消费 N058 审计 §4/§7.2/§7.3/§3.3、N058 固定结果/复核、N057 迁移模式、N042 CAPABILITY_INHERITANCE；不宣称 `REUSED`。
- 改变的决定：按审计把 N058 从摘要回流为网络/地图节点 + 下一轮问题节点，并做勘误；不执行下一轮研究。
- 失败拒绝条件：若无固定依据加边/节点、旧记录/拓扑被改、把 N058/回流写成 E6b/自主闭环/真实领域、或未记录勘误，则拒绝并保留记录；后续发现错误按 §6.2 修订保留旧版。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N058；来源：2026-12-26 N058 C 线远端审计 §4/§7.2/§7.3/§3.3；`line_transition`：`none`。

## 9. 能力增量、目标距离与下一步

- 能力增量：2 节点（N058/Q_GAP04）/2 边/地图覆盖/1 项测试/N058 勘误；未增加科学能力/能力节点/真实领域。
- 目标距离：E6b 仍 `partial`；I2 未执行；GAP-01 未开始；MW-001 `RECORDED`；C 线首轮给定条件下研究完成并回流，但下一轮 Q_GAP04 未执行、连续闭环未形成；B 线未推进。
- 下一步出处：按审计 §7 另立节点：① Q_GAP04 下一轮 C 线研究（R9 标题存在 vs 来源内容有效性、D8 独立固定 commit 行 vs hash-ref、R6 版本感知、D7 语义；先新预注册，扩快照/注入/干净对照，不改 checker 或沿用事后规则）；② B 线新工作包对 N056 修订版独立复核；③ A 线工具清单/lifecycle/分支归属/跨问题实际复用。不自动执行。
