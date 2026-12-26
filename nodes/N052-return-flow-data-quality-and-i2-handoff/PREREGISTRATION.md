# N052 预注册：成果回流修正、网络数据质量清理与 I2 无前史验证交接

> **对象契约**：类型=建设/交接节点；初衷=执行远端审计报告（N051 后）的下一步裁决：先修正成果回流与网络数据质量，再为真正 I2 无前史窗口预注册/登记自主性验证任务；职责=更新 GAP-02、清理 network/README/source_refs/duplicate gap、新增 I2 handoff 任务；边界=不改 CHARTER/DEFINITION/GOVERNANCE/BASELINE/历史节点/子项目；不新增网络节点/边/能力；不代替 I2 窗口执行或自判 I2；不把 N049/N050 升级为 E6b met；保留 N044/N049 PARTIAL。

## 1. 起因与固定出处

- 直接出处：远端审计报告（粘贴于委方 2026-12-26 消息，未入库）指出：问题 A `PROJECT_MAP` GAP-02 未完整吸收 N041/N049/N050；问题 B `science/network/README.md` 标题/版本旧；问题 C `current_position.source_refs` 未随迁移更新、`meta.known_gaps` N051 重复；问题 D N044/N049 PARTIAL 不得被后续 PASS 覆盖；下一步应先修正回流/数据质量，再预注册 I2 无前史窗口自主性验证。
- 固定源提交：`6a6f78b8f5abf770d21c037559e78069f4c59926`（N052 预注册前 main HEAD）。
- 固定引用：
  - N050 RESULT：`6a6f78b8f5abf770d21c037559e78069f4c59926:nodes/N050-e6b-strict-open-generation-replication/RESULT.md#sha256:d1a01269decbd2ebbe123d8348fc8d7ed7e2885bffc30a5d9e67bb863323146c`；REVIEW 见 §1.1。
  - N051 RESULT/REVIEW、PROJECT_MAP/CURRENT/network/README 同提交固定引用见 §1.1。
- 继承假设：N041 `INCONCLUSIVE`、N049 `INCONCLUSIVE/PARTIAL`、N050 `SUPPORTED` 仅 I1 预注册操作性判据、N044 `PARTIAL`、E6b `partial`、GAP-01 未开始、MW-001 `RECORDED` 均为固定事实；`MW-001` 仍 `RECORDED`。

### 1.1 固定引用

- `6a6f78b8f5abf770d21c037559e78069f4c59926:nodes/N050-e6b-strict-open-generation-replication/REVIEW.md#sha256:d90e092cd66f93400d7d00e4209083ca7fb006a73fd40e2a2a35ac6e3cef32ff`
- `6a6f78b8f5abf770d21c037559e78069f4c59926:nodes/N051-recent-n048-n050-network-map-migration/RESULT.md#sha256:2d8475df1a4d2cd0029b3fda1f1e179c696275b7373fe2b81a972f6ccabe8036`
- `6a6f78b8f5abf770d21c037559e78069f4c59926:nodes/N051-recent-n048-n050-network-map-migration/REVIEW.md#sha256:e1bb0a6aa1a8c6acd81799a3e4c857c948cb25434260c8f546629648f245ff09`
- `6a6f78b8f5abf770d21c037559e78069f4c59926:PROJECT_MAP.md#sha256:1a7c202807d0ede8f513e38f4befd334b5284824427e266e18813a27fdf222e6`
- `6a6f78b8f5abf770d21c037559e78069f4c59926:CURRENT.md#sha256:933d3ae9a70513a7353e659e8fcb8893c6bb7dacb44dd499f1a3f4fb87bd1322`
- `6a6f78b8f5abf770d21c037559e78069f4c59926:science/network/network.json#sha256:4187a9546c854254c2968794764418563c1b45b45d1761d89ec0d9ae23924d94`
- `6a6f78b8f5abf770d21c037559e78069f4c59926:science/network/README.md#sha256:5ff04ed9388bc45eca4eb99096121bfc296dec0aaeb307a92c0a75dbb2bfb1ea`

## 2. 目标与操作范围

1. **GAP-02 成果回流**：
   - `PROJECT_MAP.md` GAP-02 明确补入：N041 `INCONCLUSIVE`；N049 工程 PARTIAL/科学 `INCONCLUSIVE`（原始输出后补、严格判据未满足）；N050 `SUPPORTED` 仅限 I1 预注册四项操作性判据/4 会话（目标不变、`provenance_sensitive_only`）；仍缺 I2 无前史窗口、目标敏感性、多轮自主选择、E6b met。
   - `CURRENT.md` GAP-02 同步（可简洁）；不改旧节点记录/裁定。
2. **网络数据质量清理**（不改节点/边/分支/能力/裁定）：
   - `science/network/network.json`：`meta.known_gaps` 去除重复的 N051 自身条目（保留一次并在含工具清单的条目中合并）；`current_position.source_refs` 追加 N050 RESULT/REVIEW 与 N051 RESULT/REVIEW 的固定文件级引用（保留既有种子 refs）；`meta.version` 0.7→0.8；`meta.note` 记录 N052 数据质量修正；不改 `current_position.summary` 实质语义（可保留）。
   - `science/network/README.md`：标题改为“N040–N052”；状态语义行 meta.version 改为 0.8（当前）；修正 N048–N050 迁移说明/重复缺口措辞；不改查询/能力。
   - 验证 count 仍 75 节点/103 边/8 分支/7 能力/8 探针；旧节点 source_refs/status/字段不变。
3. **I2 无前史验证交接任务**（仅创建任务，不执行/不自判）：
   - 在数据质量修正固定提交 P 之后，新增 `handoffs/20261226-n052-i2-autonomy-validation.md`，引用 P 完整 commit 与固定网络/文档哈希；在 `handoffs/README.md` 导航登记（纯导航，不写状态/验收）。
   - 任务要求：真正 I2 无前史窗口（未参与 N040–N052、无本链聊天记忆/前序上下文；若不可得则明确标 I1/不可执行而不冒充 I2）；仅读固定 P 的 CHARTER/CURRENT/PROJECT_MAP/network.json/network README/固定 nodes；开放生成 ≥3 候选下一初衷（每候选含行动/出处/预测/失败条件）、选择并给两个未选理由、给出若结果为阳性/阴性/不确定时的后续下一初衷；记录原始输出到 `handoffs/20261226-n052-i2-autonomy-validation-result.md`；不得依赖固定候选清单/外部记忆/修改其他文件。
   - 结果由执行窗口写入；构造窗口后续实际消费并追加消费记录；本节点不执行任务、不把任务存在当验证完成。
4. **不改**：CHARTER/DEFINITION/GOVERNANCE/BASELINE/PROJECT_MAP 其他行/历史节点/子项目/N044/N049/N050 产物；不新增网络节点/边/能力；不把 N044/N049 PARTIAL 改 PASS；不把 N050 写为 E6b met/I2。

## 3. 判据与边界

- 成功标准：预注册先于实施；保护文件/历史未改；GAP-02 完整吸收 N041/N049/N050 及边界；network/README 数据质量修正且 75/103/8/7/8 不变；source_refs/哈希匹配；handoff 任务文件+导航存在且引用固定 P；`validate`、`verify-capabilities`、`test_network`（15）、`check_docs`、5 项工具单测通过；1 轮独立上下文 AI 复核 PASS（I1）。
- 失败/停止：GAP-02 仍遗漏/越界升级；修改节点/边/能力/旧裁定；source_refs 错误；handoff 任务冒充已执行或未固定输入；测试/校验失败且预算内不能修正；复核未 PASS → `PARTIAL/FAIL` 停止并保留记录。
- 复核预算 1 轮（I1）；超预算停止。
- 预算：数据质量修正 + handoff 任务 + 1 轮复核；无新实验/外部数据/平台。
- 禁止事项：不改规范/基线/历史/子项目/节点记录；不新增网络节点/边/能力；不把任务创建当 I2 执行/验收；不把 N050 写成 E6b met；不静默改旧记录/预注册。
- 修订规则：可修订须记录旧/新、因果事实、前后可比与显式裁定。

## 4. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N050/N051 结果、远端审计报告建议、N042/N044 审计缺口、N040/N041 schema。
- 改变的决定：先修正成果回流与数据质量，再以 handoff 任务把真正 I2 无前史验证交给独立窗口；不自行执行/不冒充 I2。
- 失败反例拒绝条件：若 GAP-02 未吸收 N049/N050、source_refs 未更新、handoff 不能保持无前史要求或把任务存在当验证，则拒绝该部分并保留记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N051；来源：远端审计下一步裁决；`line_transition`：`none`。
