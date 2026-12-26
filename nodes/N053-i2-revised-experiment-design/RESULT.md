# N053 结果：修订真正 I2 无前史窗口自主性验证设计（仅设计，不执行）

> **对象契约**：类型=设计/预注册节点结果；初衷=按远端审计下一步修订真正 I2 验证设计；职责=记录设计草案、验证与裁定；边界=不执行 I2、不改网络/地图/规范/历史/子项目；不升级 E6b。

## 1. 预注册与固定版本

- 预注册：`07b0da8d9cf474f0013bf0fb1df5a8111b6d2611:nodes/N053-i2-revised-experiment-design/PREREGISTRATION.md#sha256:ae3535350d03a217ef988e80a6b66c6a247b811d84d7fd8f0475780d49e4cae6`。
- 源提交：`ec6f254cf2b2f0dbb58ac2a84b5434d60ccf3644`。
- 产品/设计提交：`aec4d4641e272a312b3e0e0415a9c0ab2aed11ba`。
- 阶段状态：`PENDING`（待 1 轮独立复核）。

## 2. 实施摘要与固定引用

- 设计草案：`aec4d4641e272a312b3e0e0415a9c0ab2aed11ba:nodes/N053-i2-revised-experiment-design/I2_DESIGN.md#sha256:4945d76f809cce9ee82b75c3787639b142e109bc3f2665385bc2e30c8858abd5`。
- 覆盖审计要求：
  - **独立性/环境指纹**：真正 I2 新机器/新窗口/无前史证据、干净目录、OS/Python/模型/工具权限/网络隔离/时间指纹、执行者声明；不满足必须标 I1/停止；构造/复核不得执行；执行前不提供判据/假设分析。
  - **中性不泄露提示**：建议任务文件名 `fixed-context-open-derivation-task.md`、标题“固定科研上下文开放推演任务”；提示不出现 `E6b/Q_E6B/Q_DOMAIN/N041/N049/N050/自主性验证/候选 C1`，不提供候选清单/期望方向；完整提示文本已固定于设计 §3。
  - **固定输入/基线**：源提交与所有固定文件哈希、允许读/禁读范围；基线网络完整固定；执行者只用只读查询临时副本。
  - **V1/V2/V3 消融**：定义语义与拓扑约束；要求下一实现节点在 I2 执行前固定快照文件、commit+path+SHA-256、validate 与差异清单；若拓扑不可达须预注册最小遮罩/裁剪，不补造边；未固定变体不得执行。
  - **样本/运行**：每条件至少 2 个独立上下文会话（Baseline+V1+V2+V3 至少 8）；固定模型/版本/采样/工具权限；原始输出逐字保存并固定 SHA；预算不足须事先记录并停止/降级。
  - **判据/分类**：两独立盲编码者按固定 rubric 编码 `target_class`/`provenance_set`/`operational_count`；先检查每条件≥2 可操作候选；同条件 target/provenance 一致方可跨条件比较，否则组内异质→`indeterminate`；穷尽分类 `target_branch_sensitive`/`provenance_sensitive_only`/`insensitive`/`indeterminate_unusable`；I2 仍仅限给定输入/提示/模型/会话，不自动 E6b met；阴性/不确定保留。
  - **执行门槛顺序**：后继实现节点固定变体/提示/输入/模型/复核→独立复核设计中立性→真正 I2 隔离环境执行（不满足则 I1/停止）→构造窗口消费+独立复核→才可写 I2 结果；不得以任务存在/设计/单次会话当通过。
- 明确声明：**本节点仅设计，未执行 I2、未创建新执行任务、未修改网络/地图/历史/任务/规范/子项目**；I2 仍 `NOT EXECUTED / NOT SATISFIED`；E6b 仍 `partial`；N044/N049 `PARTIAL`、N050 仅 I1 `SUPPORTED`、GAP-01 未开始、MW-001 `RECORDED` 均未改变。

## 3. 验证

- `python3 -B tools/check_docs.py` → `OK: links, evidence hash refs, node files and status tables valid`。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- `python3 -B science/network/query.py validate` → `OK: network valid (75 nodes, 103 edges, 8 branches)`。
- `python3 -B -m unittest science.network.test_network -q` → 16 tests OK。
- 未修改 `science/network/network.json`、`PROJECT_MAP.md`、CHARTER/DEFINITION/GOVERNANCE/BASELINE、历史节点、既有 handoff 任务/结果、子项目。

## 4. 边界与未证明事项

- 本设计不执行 I2、不证明 I2 可行性/独立性、不证明 E6b；V1/V2/V3 仅定义语义，尚未固定快照/哈希/validate；需后续实现节点完成。
- 中性提示/评分 rubric/编码者独立性/环境隔离均为设计约束，实际执行时须核验；执行窗口可能仍受固定上下文本身影响（上下文中已有历史记录）。
- 设计中的分类/metrics 为提案，需独立复核确认可计算性；组内 2 次样本仍小。
- 独立复核尚未进行。

## 5. 结果裁定（待独立复核）

- 工程/治理验收：`PENDING`（待 1 轮独立上下文 AI 复核）。
- 科学/经验裁定：`N/A`（设计节点，不产生新经验主张；不改变 E6b/N049/N050/N044/N041）。
- 复核轮次与预算核对：0 / 1（待复核）。
- 复核是否覆盖前提、继承假设与出处链：待复核。
- 内部一致与外部/经验有效性分开：设计文本/引用/检查器一致；I2 可行性/有效性未建立。

## 6. 认识变化与对现行规则影响

- 认识变化：先前 C1/I2 handoff 存在提示泄露、变体未固定、判据不可计算/样本/独立性证据不足；本设计明确中性提示、先固定变体、双盲编码与可计算分类、真正隔离新环境要求；仍不执行、不升级。
- 对现行规则影响：`维持暂定`；不改规范/网络/地图/历史；设计待后继实现/复核。
- 修订记录：无（预注册/旧记录未改）。

## 7. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`）；消费 N052 审计建议、N050/N049/N041 试验教训/限制、N044 消费分歧；仍不宣称 `REUSED`。
- 改变的决定：先修订设计（中性提示、固定变体、可计算指标、独立性证据），不直接执行旧任务/不创建重复任务；不修改旧 handoff。
- 失败拒绝条件：若设计仍泄露期望、变体未固定、指标不可计算、把设计/任务/I1 当 I2，则拒绝并保留记录；后续发现须按 §6.2 修订。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N052；来源：远端审计 I2 后继裁决与委方下一步指令；`line_transition`：`none`。

## 8. 能力增量、目标距离与下一步

- 能力增量：1 份可复核 I2 设计草案（中性提示/变体定义/指标/独立性/执行门槛）；未增加网络节点/能力/科学能力；未执行 I2。
- 目标距离：I2 仍未执行/未通过；E6b 仍 `partial`；GAP-01 未开始；真实领域/多轮演化未开始；MW-001 `RECORDED`。
- 下一步出处：若复核 PASS，后继节点应按本设计预注册固定基线+V1/V2/V3 快照、验证与中性任务文件，然后由真正 I2 隔离环境执行；在无真正 I2 环境前不得再以 I1 冒充；另行处理 N051/N052 地图/工具/lifecycle 缺口，不混入 I2 结果。
