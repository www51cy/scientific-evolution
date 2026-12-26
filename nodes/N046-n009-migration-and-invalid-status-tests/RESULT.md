# N046 结果：N009 历史迁入与非法状态字段校验测试补强

> **对象契约**：类型=建设/验证节点结果；初衷=迁入 N009 最小缺口并为 N045 状态字段补非法值测试，同时记录 N044 历史残留；职责=记录迁移/测试/核验与裁定；边界=不改保护文件/历史/N044/子项目；不改其他历史/拓扑能力；不宣称历史完整/E6b。

## 1. 预注册与固定版本

- 预注册：`27b2017a73029532e20a1e875c9867c2e1b2cd41:nodes/N046-n009-migration-and-invalid-status-tests/PREREGISTRATION.md#sha256:d3da01b4eec998aed4925a48676d868dd66b2fe8c0fe173c745ba7c30bdbc0d9`。
- 源提交：`f0b7d18fdb3346f31ca0f289b96ea087098b4212`。
- 产品/工程提交：`56b5e1a74a1b2a7eae7b5b8422ca256fa71ee806`。
- 复核对象结果版本：`79c8d20a32c1f0b24f656dbd5dbf65192b58da6b:nodes/N046-n009-migration-and-invalid-status-tests/RESULT.md#sha256:e3ecc1c3d3b1f1d6f51e66f016117de07e956cb9dcf0d488215dd1e35d765075`。
- 复核：1/1 轮独立上下文 AI 复核 **工程/治理 PASS**（无阻塞，6 条非阻塞注记）；科学/经验 `N/A`；详见 [REVIEW.md](REVIEW.md)。

## 2. 实施摘要与固定引用

- 网络：`56b5e1a74a1b2a7eae7b5b8422ca256fa71ee806:science/network/network.json#sha256:fd27d1f2af22e19bd8c62e57a4aa081ba8c686a8aff9d15ba02aaa89a690e572`
  - 新增 `N009` 节点（`kind=conclusion`、`status=completed`、`engineering_status=PASS`、`scientific_status=N/A`、`scope=修订开放性/拒绝性判断否证规则（N009 PASS；规则并入 GOVERNANCE §6.4/AGENTS/模板 §11）`），`source_refs` 绑定 N009 PREREG/RESULT/REVIEW（`f7a1fa1...`）。
  - 新增 2 边：`C_GOV --informs--> N009`（治理 §6.1 可修订原则 + 实际错误/委方触发，REPORTED）；`N009 --returns_to--> C_GOV`（N009 规则并入 GOVERNANCE §6.4/AGENTS/模板 §11）。
  - 新增分支 `B_OPEN`（`status=returned`，`origin_refs=C_GOV`，`node_refs=N009`）。
  - 节点 48→49、边 63→65、分支 7→8；能力 7/探针 8 不变；其他节点/字段/旧 status 不变；`meta.version` 0.3→0.4；`meta.known_gaps` 移除 N009 缺失，仍缺 N001–N003/N010–N018/N023–N025/N029/N034–N035 等；`current_position.summary` 补 N009 活动已迁入。
- 测试：`56b5e1a74a1b2a7eae7b5b8422ca256fa71ee806:science/network/test_network.py#sha256:3488bb25139c55eb5adc692a2ede624181d6cb3c068c7a7930e4a92c8553cb0b` 新增 N009 迁移/分支测试与非法状态字段测试（临时副本注入非法 `engineering_status`/`scientific_status`/`scope`，断言 validate 非零与对应错误）；共 12 tests。
- 说明：`56b5e1a74a1b2a7eae7b5b8422ca256fa71ee806:science/network/README.md#sha256:d6ab7c24c034bdee61edd4a9bcb3e5b6faa9c8f308e58981efca035d5cae8e9e`；`56b5e1a74a1b2a7eae7b5b8422ca256fa71ee806:science/README.md#sha256:4d25c3b5a476cc3f748fc3356ae0b165ac421c1af5394632aa39b42a034b0dd6` 同步 49 节点/65 边/8 分支、N009 迁移与 N046 边界。

## 3. N044 历史残留核验

- 确认 N044 `RESULT.md`（`89dbbc7...`）摘要仍写缺 N009/仅结果节点、N044 `STATUS_SEMANTICS_PROPOSAL.md` 枚举示例仍写 N026 简称；N044 历史文件未被本节点修改，残留保留于 N044 历史与 N045 REVIEW 注记；本节点不静默改历史。
- 本节点实际补上 N009 缺口（固定节点/边/分支），但 N044 历史 `PARTIAL` 仍保留不改。

## 4. 验证

- `python3 -B science/network/query.py validate` → `OK: network valid (49 nodes, 65 edges, 8 branches)`。
- `python3 -B science/network/query.py verify-capabilities` → 7 能力/8 探针全 PASS。
- `python3 -B -m unittest science.network.test_network -q` → 12 tests OK（含 `test_n009_migration_and_branch`、`test_invalid_status_fields_rejected`）。
- `python3 -B tools/check_docs.py` → `OK: links, evidence hash refs, node files and status tables valid`。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- 抽查：`path --to N009` 显示 `C_GOV --informs--> N009`；`branches` 显示 `B_OPEN [returned]`；`node --id N009` 含 `N009 --returns_to--> C_GOV` 与 `engineering_status=PASS/scientific_status=N/A`。
- 未改 `PROJECT_MAP.md`、CHARTER/DEFINITION/GOVERNANCE/BASELINE、历史节点、N044 产物、子项目、其他网络节点/边/分支/能力。

## 5. 边界与未证明事项

- 仅迁入 N009；仍非完整历史（缺 N001–N003、N010–N018、N023–N025、N029、N034–N035 等）；未改变其他分支/能力/裁定。
- 未实施 lifecycle/未迁移其他 DQ；未改变 E6b `partial`、GAP-01 未开始、N041 `INCONCLUSIVE`、MW-001 `RECORDED`。
- `C_GOV --informs--> N009` 的非节点触发（会话执行错误/委方指出）为 `REPORTED`，未作为固定外部原件；已在边理由注明。
- 独立复核：1/1 轮 I1 只读复核 **工程/治理 PASS**（无阻塞，6 条非阻塞注记，见 [REVIEW.md](REVIEW.md)）；科学/经验 `N/A`。

## 6. 结果裁定

- 工程/治理验收：`PASS`（限定范围：N009 单节点迁移、N044 残留核验记录、非法状态字段测试；1 轮独立上下文 AI 复核 PASS；非外部人类/I2）。
- 科学/经验裁定：`N/A`（迁移/测试节点，不产生新经验主张；E6b `partial`、GAP-01 未开始、N041 `INCONCLUSIVE`、MW-001 `RECORDED` 未升级）。
- 复核轮次与预算核对：1 / 1。
- 复核是否覆盖前提、继承假设与出处链：是；复核核验 N009 固定引用、49/65/8 计数、旧节点/边/分支/能力不变、非法字段测试、保护文件未改与全命令。
- 非阻塞注记（保留，见 REVIEW §4）：叙述短写/未附 N045 REVIEW 完整引用；N044 残留表述略压缩；network README 第 24 行写 N045 meta.version=0.3（当前 0.4）；预复核入口“实施中”（closure 更新）；PREREG 缺显式核心判断/复评触发完整表述；`C_GOV→N009` 可补“候选，非单一因果”。
- 内部一致与外部/经验有效性分开：节点/边/分支/测试/文档一致为工程证据；不证明历史完整、真实科学或 E6b。

## 7. 认识变化与对现行规则影响

- 认识变化：N009 修订开放性/拒绝性判断规则进入网络，缺口从“完全缺失”降为“已迁移单节点”；仍非完整历史。
- 对现行规则影响：`维持暂定`；不改规范/基线/地图/历史；网络为派生视图，与固定记录冲突以固定记录为准。
- 修订记录：无（预注册/旧记录未改）。

## 8. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`）；消费 N044 GAP_AUDIT、N045 RESULT/REVIEW、N042 关系候选、N009 固定文件；仍不宣称 `REUSED`。
- 改变的决定：仅做 N009 最小迁移与非法状态测试，不扩为全量历史迁移；不改 N044 历史残留。
- 失败拒绝条件：若 N009 边/分支无固定依据、非法字段测试不能复现、或迁移破坏旧字段/拓扑/裁定，则失败回退并保留记录；若后续发现 N009 关系错误按 §6.2 修订保留旧版。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N045；来源：N045 RESULT/REVIEW 与 N044 GAP_AUDIT；`line_transition`：`none`。

## 9. 能力增量、目标距离与下一步

- 能力增量：N009 节点/边/分支迁入、N045 状态字段非法值校验自动化测试（2 项新增，共 12 tests）；未增加科学能力/能力清单/真实领域。
- 目标距离：E6b 仍 `partial`；GAP-01 未开始；网络仍非完整历史（余下缺口见 known_gaps）；无 I2 无前史窗口；MW-001 `RECORDED`。
- 下一步出处：若复核 PASS，下一步可继续预注册剩余历史迁移（N001–N003/N010–N018/N023–N025/N029/N034–N035）或按 N044 消费窗口建议预注册 I2/开放 E6b 检验；`lifecycle`/其余 DQ 仍待预注册；不自动执行。
