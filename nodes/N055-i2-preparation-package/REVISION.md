# N055 复核后修订记录

> **对象契约**：类型=实现/设计修订记录；初衷=记录 N055 复核 PARTIAL 的阻塞项与修订前后状态；职责=保留旧/新差异、依据与复评条件；边界=不改旧提交/旧复核；修订后未追加第二轮复核，状态仍按复核 PARTIAL 保留。

## 1. 复核阻断项（1/1 轮 I1）

- **V2 语义目标线索未遮罩**：原 view V2 仅替换 7 个精确词，但 Q_MASKED_A/B 标题、known_gaps、N049/N050 标题/摘要、开放/自主/隔融等语义线索仍在；manifest 0 errors 不证明目标线索去除。
- **所有 view 路径/历史线索残留**：`meta.source_commit`、`meta.note`、`probe_commands` 含历史 commit/节点路径/工具路径；未去除路径 token。
- **RUBRIC V2 别名/provenance 矛盾**：V2 别名规范化与 `ablation_no_removed`/`provenance_sensitive_only` 定义不一致，同一 V2 记录可被多解。

## 2. 修订（旧 → 新）

- 旧（`707d2c0...`/`299ce8a...` 固定版本）：
  - V2 只做 ID 重命名 + 7 个精确词替换；`meta.source_commit`/note/probe_commands 保留；路径未清；
  - RUBRIC `ablation_no_removed` 含 V2 条款，`provenance_sensitive_only` 未排除 V2；别名规则与计算口径冲突；
  - manifest `removed_nodes` 将重命名节点误报为删除；V1/V3 预注册集合与实际移除（V1 N039 重命名、V3 BR_PROTO 节点）未显式修订；TASK 含“候选清单/新综合候选”措辞。
- 新（本修订提交）：
  - 所有 view 删除 `source_refs`、`meta.source_commit`、`meta.note`；`probe_commands` 替换为同数量占位 `["<probe omitted in view>"]`；路径 token（`nodes/`/`handoffs/`/`science/`/`tools/`）替换 `[PATH]`；`meta.view_note` 固定；
  - V2 在 ID 重命名基础上做**字段级广泛遮罩**：title/summary/scope/capability_scope/statement/reason/branch title·reason/known_gaps 若含目标/开放/自主/隔融/I1/I2/会话/真实领域/GAP-01/外部数据等线索则整字段 `[MASKED]`；root_intent 与 ROOT statement 中“自主”统一 `[MASKED]`；`current_position.open_questions=[]`；V2 语义扫描 0 命中（E6b/E6B/GAP-01/GAP-02/Q_E6B/Q_DOMAIN/B_E6B/B_DOMAIN/开放/自主/真实领域/外部数据/非平凡/目标敏感/I1/I2/消融）；
  - RUBRIC：先做 V2 别名规范化；`removed_direct_citation`/`ablation_no_removed` 仅 V1/V3 删除型可成立；V2 规范化后同集记 `same_retained`，不同集 `other`；`provenance_sensitive_only` 仅由 V1/V3 删除型触发；盲法定义/单编码限制/治理枚举映射明确；
  - manifest 显式 `removed_nodes`（V1 实际移除集合；V3 含 BR_PROTO）与 `renamed_ids`（V1 N039、V2 四项），另有 `node_set_diff_after_rename`；
  - TASK 改“候选范围不预先限定 / 已有条目 / 新提出条目 / 其余未选候选”，去掉“候选清单/新综合候选”措辞；
  - PROTOCOL 明确 V2 为广泛遮罩/重命名（保留拓扑），非纯删除；路径与历史字段清理；manifest/禁用词检查仅为必要条件，需独立复核；V1/V3 计数/集合修正（V1 67/93/8/5/6；V3 66/86/7/3/4）。

## 3. 保留与复评

- 旧提交/包/复核对象保留于 git 历史；本修订后按 1/1 预算未追加第二轮复核；N055 工程/治理维持 `PARTIAL`，不签发 PASS；不得据此启动 I2。
- 复评触发：后继独立复核可重新检查修订包；若仍有 V2 语义/路径泄漏、RUBRIC 规则多解、view 结构失效，按 §6.2 继续修订并保留旧版。
