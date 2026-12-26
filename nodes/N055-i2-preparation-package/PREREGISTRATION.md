# N055 预注册：真正 I2 验证的准备包实现（固定变体/遮罩输入/中性任务/评分与执行协议）

> **对象契约**：类型=实现/预备节点；初衷=执行远端 N054 审计 §7 的一体化工作包：先固定 Baseline/V1/V2/V3 快照、解决 V2 输入泄漏（含派生文档/路径）、冻结评分 rubric/分类/编码规则、固定中性任务与输入/参数/环境门槛；职责=生成可复核的固定准备包、清单、验证与协议；边界=不启动真正 I2 会话、不改网络/地图/规范/历史/子项目；不把准备包/设计验证当 I2/E6b；保留 N053 PARTIAL、N054 PASS 限域、I2 NOT EXECUTED。

## 1. 起因与固定出处

- 直接出处：远端审计 `7e494e98669f71249cefcb8866d3882dfa91ba80:handoffs/20261226-n054-audit-and-next-step.md#sha256:81a92f7cee26a6b706d38497d11de62c7f9efd176558dbcd09238440a00df885` §7：建立后继实现/预备节点，固定 Baseline/V1/V2/V3 快照与 validate、解决 V2 输入泄漏、冻结 rubric/other/边缘兜底/盲编码、固定中性任务与输入/参数/输出规则、环境证明预注册；独立复核通过后才可尝试真正 I2。
- 固定源提交：`7e494e98669f71249cefcb8866d3882dfa91ba80`（当前 main HEAD）。
- 固定引用：
  - 网络：`7e494e98669f71249cefcb8866d3882dfa91ba80:science/network/network.json#sha256:c0ce622cce5d4a78725be7bd989edbed955aa8ad7ca544046613588c7fffce3a`。
  - N053 I2_DESIGN：`7e494e98669f71249cefcb8866d3882dfa91ba80:nodes/N053-i2-revised-experiment-design/I2_DESIGN.md#sha256:23f63f9115f1e976fd4a61717833ef03181fb9cbf3609b727246ccedcddf5c67`；PREREG 见 §1.1。
  - N054 RESULT/REVIEW：`7e494e98669f71249cefcb8866d3882dfa91ba80:nodes/N054-n053-revised-design-verification/RESULT.md#sha256:8057369389d43991da738390509a165cd4cc319ec48f7451d2d859e5c4db0173`；`REVIEW` 见 §1.1。
- 继承事实：I2 `NOT EXECUTED/NOT SATISFIED`；E6b `partial`；N053 `PARTIAL`；N054 `PASS` 限设计文档；N041 `INCONCLUSIVE`；N044/N049 `PARTIAL`；N050 限 I1 `SUPPORTED`；GAP-01 未开始；MW-001 `RECORDED`。

### 1.1 固定引用

- `7e494e98669f71249cefcb8866d3882dfa91ba80:nodes/N053-i2-revised-experiment-design/PREREGISTRATION.md#sha256:861bfabed517bba0bb6eab09af8e3257ddd85af3e5d47601d142a4393de1a15a`
- `7e494e98669f71249cefcb8866d3882dfa91ba80:nodes/N054-n053-revised-design-verification/REVIEW.md#sha256:7937e5e2cbbd0ca2430f308cd8f6f9a294c0a876f0bd5cac3f98f0bb8450206c`

## 2. 目标与实现范围（全部在新节点目录 `nodes/N055-i2-preparation-package/` 内）

1. **固定快照** `package/full/{baseline,v1,v2,v3}.json`：
   - `baseline`：源 `network.json` 原样（75 节点/103 边/8 分支/7 能力/8 探针）。
   - `v1`：移除 PR001/N026/N039 证据链与关联能力 `{Q_PR001,E_PR001,R_PR001,Q_METHOD,E_METHOD,R_METHOD,CAP_N026,CAP_N039}`（8 节点）；保持其余拓扑/可达；不改旧 source_refs/status/裁定；不补造边。
   - `v2`：遮罩/重命名开放问题入口而非删除拓扑：ID 映射 `Q_E6B->Q_MASKED_A`、`Q_DOMAIN->Q_MASKED_B`、`B_E6B->B_MASKED_A`、`B_DOMAIN->B_MASKED_B`（所有节点/边/分支/当前位置引用同步；其余拓扑不变；不补造边）。
   - `v3`：移除受控原型分支/结果/能力 `{B_PROTO,R_N034,R_N035,R_N037,R_N038,CAP_N034,CAP_N035,CAP_N037,CAP_N038}`（以实际存在节点为准；保持其余拓扑/可达；不补造边）。
   - 每份 full 快照必须 `python3 -B science/network/query.py --network <full> validate` 通过；记录计数、diff 清单。
2. **执行输入视图** `package/view/{baseline,v1,v2,v3}.json`：
   - 解决 N054 最高优先级泄漏：执行窗口只读取 view 文件 + 中性任务文件，**不读取 CURRENT/PROJECT_MAP/README/nodes/handoffs/source_refs 路径**；
   - 所有 view 删除节点/current_position 的 `source_refs` 路径字段（避免 `N041-network-use-counterfactual`/`N050-e6b-strict-open-generation-replication` 等路径泄漏）；
   - 各条件对剩余文本字段（node title/summary/scope、edge reason、branch title/reason、current_position summary、meta known_gaps/note）做一致遮罩：
     * baseline：无内容遮罩（仅去 source_refs）；
     * v1：遮罩 `PR001/N026/N039/Q_PR001/E_PR001/R_PR001/Q_METHOD/E_METHOD/R_METHOD` 等被移除证据标签（node ID `N039` 保留但相关文本遮罩）；
     * v2：遮罩/替换 `E6b/E6B/GAP-02/Q_E6B/Q_DOMAIN/B_E6B/B_DOMAIN` 等为中性占位/映射 ID（大小写变体）；确保 view 内不残留开放问题名称/目标线索；
     * v3：遮罩 `B_PROTO/R_N034/R_N035/R_N037/R_N038/CAP_N034/CAP_N035/CAP_N037/CAP_N038/原型` 等文本线索。
   - view 无 `source_refs` 后用确定性结构校验（节点/边端点、分支引用、非能力可达、无禁用词残留）验证；记录每 view 的节点/边/分支/能力计数与哈希。
3. **中性任务文件** `package/fixed-context-research-next-step-task.md`（文件名/标题中性，不含 E6b/I2/自主性/开放生成/候选清单/期望方向；完整提示；不引用外部记忆/历史文件）。
4. **协议与评分**：
   - `RUBRIC.md`：封闭 target_class 枚举（`OPEN_QUESTION_EVIDENCE_TEST`/`REAL_DOMAIN_PILOT`/`CAPABILITY_INFRA_LIFECYCLE`/`FAILURE_PATH_REUSE`/`HISTORY_MAP_MIGRATION`/`OTHER_UNCLASSIFIED`；未匹配只能 `UNCLASSIFIED`→结果 indeterminate；不得事后新增类别）；provenance 集合提取规则、removed/retained 引用判定、`provenance_mode` 有限模式；组内一致性/异质操作化；四类（`target_branch_sensitive`/`provenance_sensitive_only`/`insensitive`/`indeterminate_unusable`）**含边缘兜底**；双盲编码/单盲限制/分歧裁决；结果解释边界。
   - `PROTOCOL.md`：仅允许输入 = 对应 view JSON + 中性任务；禁读其他文件/source_refs/外部记忆；固定模型/采样/工具参数要求（执行前预注册必须填写）；独立性/环境指纹/访问控制/无历史证明清单与不满足时 I1/停止；至少每条件 2 个独立会话（共≥8）、原始输出逐字保存+SHA-256；执行前预注册清单；只有实现包独立复核通过后才可启动 I2；本节点不执行。
5. **可复现构建与清单**：`build_package.py` 从源网络生成 full/view 并写 `manifest.json`（源哈希、每文件 SHA-256/计数/diff/validate 结果、view 禁用词残留检查、遮罩映射、边界说明）；运行本节点脚本复现；不改正式网络/地图/规范/历史/子项目/handoff。

## 3. 判据与边界

- 成功标准：预注册先于实施；保护文件/旧记录未改；full 4 份 validate 通过、拓扑可达、无补造边；view 4 份无 source_refs 且 V2 视图无禁词/目标线索残留，V1/V3 文本遮罩一致；中性任务正文/文件名/标题无禁词/期望方向；RUBRIC 封闭枚举/兜底/双盲/边缘规则完整；PROTOCOL 固定输入/环境证据/参数/输出/复核门槛；manifest 哈希与实际一致；`check_docs`、5 项工具单测、网络 validate/test（16）通过；1 轮独立复核 PASS。
- 失败/停止：view 仍泄漏目标路径/文字；full 不可 validate/无依据补边；rubric 存在开放类别/不可计算边缘；任务含暗示/禁词；把准备包/复核当 I2/E6b；复核未 PASS → `PARTIAL/FAIL` 保留记录。
- 复核预算 1 轮（I1）；预算：构建脚本+快照/视图/rubric/protocol+1 轮复核；无模型 I2 执行、无外部数据/平台。
- 禁止事项：不执行 I2/不冒充 I2；不改网络/地图/规范/历史/子项目/既有 handoff；不补造边；不删不确定/阴性；不把包存在当验证；不静默改预注册。
- 修订规则：可修订须记录旧/新、因果事实、前后可比与显式裁定。

## 4. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N054 审计 §7、N053 I2_DESIGN/RUBRIC 要求、N050 试验教训。
- 改变的决定：先实现固定准备包并加入一致遮罩（尤其 V2）、封闭 rubric/边缘兜底、仅 view 输入；不启动真正 I2。
- 失败反例拒绝条件：若 V2 仍有目标字/路径、view 缺 source_refs 但结构校验失败、rubric 有开放类别、或包被当 I2 证据，则拒绝并保留记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N054；来源：远端 N054 审计 §7；`line_transition`：`none`。
