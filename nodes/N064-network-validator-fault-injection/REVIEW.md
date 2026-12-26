# N064 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N064（网络校验器损坏检出边界；N015 故障注入方法跨问题复用）；职责=记录范围、裁定、发现、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N064 起草/实施；只读检查/哈希重算/在 `/tmp/n064_repro_review` 克隆固定提交独立复现并清理；未修改主仓）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 复核提交（对象）：`fb5faab3c51d7756ef0a2eb5e2609c725c605b80`。
- 预注册提交：`e92718081acb9d211d0383eae368ab75808e5326`；产品提交：`b5ade6179ff7743355752c5a06761d3105907510`；固定源提交：`504fefa42da4cf475f697a85061a17b52761998e`。
- 复核轮次：1 / 1（预注册预算上限；预算已用尽）。

## 2. 总体裁定（被复核版本）

- **工程/治理：`PARTIAL`**（无 BLOCKER/MAJOR；核心实验/预测/21 例结果/独立复现/受保护文件/四项检查均成立；但存在 4 MINOR 与 3 NOTE：证据叙述缩略、校验器版本未 fail-closed、V1–V3 级联口径、CURRENT 范围滞后、V7 死代码、部分字段为源码推断非实测、方法迁移边界基本准确）。
- **科学/经验：`SUPPORTED_LIMITED`**（限固定 `504fefa` 网络快照/21 类单变量损坏/当前 `query.py validate`；方法迁移为 I1 给定条件下复用证据；非真实领域；不证明一般验证器安全性、`MW-001 REUSED`、能力清单扩展、E6b/I2 或自主闭环）。

## 3. 发现

1. **[MINOR] 叙述缩写哈希**：`fb5faab...:nodes/N064-network-validator-fault-injection/RESULT.md#sha256:e6ef540397ac15b9b7a68622506f46059a3bff5499cf22bacea1fc164bf79cce` 第17行 `7183b73a...`/`bca1a33e...`；`...:nodes/N064-network-validator-fault-injection/PREREGISTRATION.md#sha256:324968280669f1b1f7b9dff3fab5b3bc004e58d4fcd9f9456a7865afd682aebd` 第18/57行 `504fefa...`；正式引用完整匹配，但应统一。
2. **[MINOR] 校验器输入未在脚本中 fail-closed 固定**：`b5ade6179ff7743355752c5a06761d3105907510:nodes/N064-network-validator-fault-injection/run_network_fault_injection.py#sha256:e278d39c9c9f58d2d334dd46ba1e8d943f25c5ff624704aedd63cff29364c3d3` 第20/118行直接运行工作树 `query.py`，未做 SHA 断言，`results.json` 的 `validator` 只有路径无哈希；当前 `query.py` sha `bca1a33e71bbbcb51de728a40903fb482904c9510000d4a3ffd872cd6ea7405a` 与引用一致故结果有效，但改动后重跑可能静默漂移。
3. **[MINOR] V1–V3 是单数据变异但可触发多个级联错误**：`results.json`（`0c5e9a7f...`）显示 V1 重复 id 同时有悬空边/分支未知引用；V2 删 ROOT 同时 root_intent 不匹配/悬空端点；V3 悬空边同时 Q_DEF 不可达；21/21 预测匹配未受影响，但文档应说明“单一数据变异，校验错误可级联”。
4. **[MINOR] CURRENT 范围滞后**：`fb5faab...:CURRENT.md#sha256:aa51d6b5640997a166429fcaa0999ae1a96f10ff99ee6a5739900ad8b8433919` 第22行仍写 N029–N063，第134行已新增 N064；另第62行“实施中”与 PENDING 不一致。
5. **[NOTE] V7 死代码**：脚本第78行未使用 `h2` 变量；实际翻转逻辑正确，不影响结果。
6. **[NOTE] 源码推断 vs 注入实测**：EXPERIMENT 第24–25行列出的 `stopped_paths`/`verified_capabilities`/`prototype_capabilities` 等字段未逐一注入，系源码推断；应显式区分。
7. **[NOTE] 方法迁移与拒绝边界基本准确**：PREREG 已说明对象/工具变化；CURRENT/PROJECT_MAP/README 保留 GAP-07/GAP-04 未关闭、E6b partial、I2 未执行；无过度宣称。

## 4. 已核验命令与结果摘要

- `HEAD=fb5faab...`，工作树 clean；提交链 `c86d83f→504fefa→e927180→b5ade617→fb5faab`，预注册先于产品；预注册文件在 `e927180..fb5faab` 未变。
- 变更范围 `504fefa..fb5faab` 仅 N064 五文件 + CURRENT/PROJECT_MAP/README；`query.py`/`network.json`/`tools/`/规范/历史/子项目无改。
- 哈希重算全部匹配：`network.json` `7183b73a...`、`query.py` `bca1a33e...`、N015 EXPERIMENT `8bb8d8a5...`、N015 脚本 `f2cda692...`、N042 能力审计 `9d6d3fc8...`、PREREG `32496828...`、脚本 `e278d39c...`、`results.json` `0c5e9a7f...`、EXPERIMENT `9e7d85c8...`。
- `python3 -B tools/check_docs.py` → OK；`tools.test_check_docs` 5 OK；`query.py validate` → `OK: network valid (85 nodes, 115 edges, 8 branches)`；`science.network.test_network` 20 OK。
- 独立复现：`/tmp/n064_repro_review` 克隆固定提交运行脚本 → `results.json` SHA `0c5e9a7f5038f90c451fae25f50078c617cf27c394b80609d8409673d804d449` 逐字节一致；临时目录清理、主仓 clean。
- 结果核对：21 个 case 完整；`observed_detected == (rc!=0)`；V1–V12 rc≠0、V13–V21 rc=0；干净基线 85/115/8。

## 5. 残余风险与后续

- 修订建议：脚本用 `git show <commit>:science/network/query.py` 或断言 SHA 并写入 results.json；CURRENT 第22/62行同步 N064；统一缩写；说明级联错误与源码推断范围；清理 V7 死代码（可在修订或后续节点）。
- 当前科学范围维持 `SUPPORTED_LIMITED`；规则未采纳/未改 query.py/网络；不证明 MW-001 REUSED/E6b/I2/自主闭环。

## 6. 复核后修订记录（构造窗口）

- 构造窗口在后续修订提交（`REVISION.md` 记录）：脚本加 `query.py` 预期 SHA-256 fail-closed 断言并把 validator 哈希写入 `results.json`（重新运行结果逐例一致，新结果哈希记录）；CURRENT 范围/状态同步 N064；RESULT/EXPERIMENT 统一完整提交、说明“单一数据变异可级联错误”与“源码推断 vs 注入实测”；PREREG 叙述缩写修正（旧版保留）；网络/正式 query.py 未改。按 1/1 复核预算未追加第二轮独立复核，N064 工程/治理维持 `PARTIAL`，科学/经验 `SUPPORTED_LIMITED`（限定）不变。

## 7. 复核边界声明

本复核为 **I1 级独立上下文只读 AI 复核**：未参与 N064 起草/预注册/实施；仅在 `/tmp` 克隆复现并清理，未修改主仓；未执行 I2/下一轮研究；不是 I2 验证，也不是外部人类审计。工程/治理裁定仅针对固定提交 `fb5faab3c51d7756ef0a2eb5e2609c725c605b80` 范围；科学/经验结果仅限固定快照/21 类注入。
