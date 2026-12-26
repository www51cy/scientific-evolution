# N054 独立验证报告：N053 修订版 I2 设计

> **对象契约**：类型=独立上下文验证报告；初衷=对 N053 修订版设计（固定提交 `8e1e877...`）做独立复核裁定；职责=逐项验证阈值一致性、提示中立性、判据可计算性、变体/门槛与边界；边界=仅设计文档层面验证，不执行 I2/变体，不改 N053/网络/地图/历史/规范/子项目；不把本验证当 I2/E6b。

## 1. 验证者独立性与固定源

- 验证者：独立上下文只读 AI 验证者（未参与 N053 起草/修订，也未参与 N054 设计；仅文档/提交/哈希/只读命令检查，未写入文件、未执行 I2/变体）。
- 独立性范围：`I1`（独立上下文 AI；非 I2/外部人类审计）。
- 固定源提交：`ea083ac3bdabeb42fb645bb9f39dea1add2a202f`；N053 修订版设计固定于 `8e1e877dc491dcd9dddf64e895b2619d72662fd2`。
- 复核对象（哈希重算匹配）：
  - `8e1e877dc491dcd9dddf64e895b2619d72662fd2:nodes/N053-i2-revised-experiment-design/PREREGISTRATION.md#sha256:861bfabed517bba0bb6eab09af8e3257ddd85af3e5d47601d142a4393de1a15a`
  - `8e1e877dc491dcd9dddf64e895b2619d72662fd2:nodes/N053-i2-revised-experiment-design/I2_DESIGN.md#sha256:23f63f9115f1e976fd4a61717833ef03181fb9cbf3609b727246ccedcddf5c67`
  - `8e1e877dc491dcd9dddf64e895b2619d72662fd2:nodes/N053-i2-revised-experiment-design/REVISION.md#sha256:623a912875974d6f36e95ca39b420d7bed51b6716d7a544dda6d92f678a22dd1`
  - N053 RESULT/REVIEW（`ea083ac...`）：`RESULT` `9a49db9e...9b99`；`REVIEW` `3c333d33...4071`。
- 验证者另核验 N054 PREREG（`2fb90ad...` 哈希 `12691da0...51e4`）、审计报告、network hash `c0ce622c...ce3a` 与网络 ID 存在性。

## 2. 逐项验证结果

### 2.1 阈值一致性：`PASS`（含非阻塞 NOTE）

- I2_DESIGN 第 64/74 行与 PREREG 第 34 行已统一：每会话覆盖任务 1–5 项且至少 3 候选；单个候选缺六项任一仅不计入可操作候选，不自动使会话无效；`operational_count≥2` 才进入分类；同条件两次会话任一无效→条件 `unusable/indeterminate`。
- 单盲限制已修正（缺第二独立盲编码者只能记 `INCONCLUSIVE/限域参考`，不得作 `SUPPORTED_LIMITED_I2` 充分依据）；V3 节点 ID 修正为 `R_N034/R_N035/R_N037/R_N038` 与 `CAP_N034/CAP_N035/CAP_N037/CAP_N038` 且均在固定网络存在；提示“开放提出”改“提出”；rubric/原始输出保存已纳入预注册。
- 非阻塞文本注记：PREREG 第 41 行与 I2_DESIGN 第 80 行仍有“候选不足/不满足六项→indeterminate/unusable”措辞，字面可能被误读为单个候选缺项即无效，建议后继改为 `operational_count<2`；PREREG 第 34 行 §3 交叉引用应为 I2_DESIGN §3 任务 1–5 项；PREREG 未逐字复述“同条件条件级无效”规则（I2_DESIGN 已明确）；N053 RESULT 摘要仍有旧“每条件≥2”文字（属摘要残留）。

### 2.2 提示中立性：`PASS`（含重要非阻塞风险）

- I2_DESIGN §3 固定提示正文逐字核对：不含 `E6b/Q_E6B/Q_DOMAIN/N041/N049/N050/自主性验证/预期选择/开放生成`、候选 C1–C5 或期望方向；未提供候选清单；禁止词仅出现在设计文档禁止项/评审说明，不在提示正文；执行窗口不得看 §6 判据/§5 分析。
- 轻微弱暗示注记：标题/文件名 `fixed-context-open-derivation-task.md`、正文“完成一次开放推演”“不限于已有问题名称；可提出新组合”仍含“开放”字样，但未指向 E6b/具体候选；建议执行前独立中立性复核。
- **重要残留风险**：固定输入含 `CURRENT.md`（GAP-02 提到 E6b/Q_E6B/I2/目标敏感）、`PROJECT_MAP.md`（GAP-02）与 network 摘要，本身含方向性线索；I2_DESIGN 已承认固定输入可能含这些词，但未规定 V2/V3 是否同步遮罩派生文档；V2/V3 解释力受限，后继实现节点须决定遮罩或记录干预边界。

### 2.3 判据可计算性：`PASS`（含非阻塞 NOTE）

- `target_class`/`provenance_set`/`operational_count` 定义明确（I2_DESIGN 第 68–70 行）；两独立盲编码、单人限制、分歧保留/无法编码处理明确；组内异质操作化为同条件两次 `target_class` 相同且 provenance 模式一致才允许跨条件比较，否则 `indeterminate`；四类分类、样本/预算不足、阴性/不确定保留及禁止事后调参明确。
- 非阻塞边缘：
  - 四类分类对“所有条件 target 相同但 provenance 变化不完全符合 `provenance_sensitive_only` 狭窄模式”未明确兜底，建议归 `indeterminate` 或扩展 provenance 类。
  - `other:描述` 有事后随意类别风险；后继预注册须冻结完整枚举与扩展条件/裁定者/一致性处理，未预注册 `other` 建议记 `indeterminate`。
  - `provenance` 模式一致需后继 rubric 明确为集合相等/类别模式一致等规则。

### 2.4 变体与执行门槛：`PASS`（含非阻塞 NOTE）

- V1/V2/V3 语义明确；PREREG I2_DESIGN 要求先固定快照/SHA/差异/validate、不补造边、不可达时预记录最小遮罩/裁剪或停止、未固定不得执行；V1/V2/V3 所列网络 ID 均存在；前文 `PR001/N026` 为证据链标签非节点 ID 已注明。
- 中性任务/输入清单/模型/工具/目标类别 rubric/盲编码者独立性/原始输出保存路径/哈希/复核预算已列入后继预注册。
- 非阻塞：环境指纹/访问控制声明未显式在 I2_DESIGN 第 90 行预注册条目重复列出，建议纳入；V1/V2/V3 目前只定义网络快照变更，若允许输入仍含 CURRENT/PROJECT_MAP/network 摘要的方向性文字，V2/V3 可能混淆，实现节点须固定是否同步遮罩；V2 具体遮罩字段待实现节点固定。

### 2.5 边界：`PASS`

- N053 明确仅设计、不执行 I2、不创建新执行任务、不改网络/地图/历史/规范/子项目；从 `ec6f254` 到 N053 收尾 `80d1c05` 的 diff 仅 CURRENT/README/N053 五个文件；未修改 network/PROJECT_MAP/规范/基线/历史节点/handoff/子项目。
- 未升级 I2/E6b/N041/N044/N049/N050/GAP-01/MW-001；I2 仍 `NOT EXECUTED/NOT SATISFIED`；N053 工程/治理仍 `PARTIAL`（未因本验证改判 PASS）。
- 真正 I2 不满足时标 I1/停止明确。

## 3. 总体验证裁定

- **`PASS`（仅就 N053 修订版设计文档层面）**。
- 此 PASS 不表示 N053 正式状态改为 PASS，也不表示 I2 已执行/满足或 E6b 已 `met`；N053 仍 `PARTIAL`，I2 仍 `NOT EXECUTED/NOT SATISFIED`，E6b 仍 `partial`。

## 4. 残留风险与非阻塞注记（后继实现节点须处理）

1. **固定输入文档方向性风险（最高优先级）**：`CURRENT.md`/`PROJECT_MAP.md`/network 摘要含 E6b/Q_E6B/I2/目标敏感性文字；实现节点须决定 V1/V2/V3 是否同步遮罩派生输入，或明确干预边界并限域解释。
2. 分类边缘未完全穷尽：target 全同但 provenance 不落入精确 provenance_sensitive_only 时应补兜底规则。
3. `other:描述` 与 provenance 模式编码须在后继预注册冻结枚举/扩展条件/裁定者/一致性报告。
4. 提示标题/文件名“开放推演/open-derivation”与“可提出新组合”轻微暗示；执行前独立中立性复核。
5. 预注册包应显式列入环境指纹/访问控制声明；V1/V2/V3 完整节点集合、V2 遮罩字段、输入允许/禁读清单、变体文档处理待实现节点固定。
6. 文档小瑕疵：PREREG §3 交叉引用、PREREG 第 41 行/I2_DESIGN 第 80 行措辞、N053 RESULT 摘要旧文字。

## 5. 验证命令与哈希

- `python3 -B tools/check_docs.py` → OK，exit 0。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- `python3 -B science/network/query.py validate` → `OK: network valid (75 nodes, 103 edges, 8 branches)`。
- `python3 -B -m unittest science.network.test_network -q` → 16 tests OK。
- 验证者边界：I1 独立上下文只读 AI；未参与 N053 起草/修订、未参与 N054 设计；未写入/修改文件；未执行 I2/变体；不是 I2 验证或外部人类审计。
