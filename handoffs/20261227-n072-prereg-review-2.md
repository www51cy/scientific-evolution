# 任务：N072 预注册 v2 独立审查（针对 `PARTIAL` 修订后的新固定版本）

## 1. 任务身份与角色

- 任务类型：对 N072 预注册修订版 v2 的独立只读审查；**不是运行实验、不是生成输入、不是结果复核、不是网络回流**。
- 执行角色：独立复核者（全新独立上下文 AI；未参与 N072 起草/修订、环境构造/修订、动态验证或本次修订）。不得由构造者自审或代签。
- 写回目标：直接 `main`，唯一写回文件 `handoffs/20261227-n072-prereg-review-2-result.md`；不得修改 N072 预注册/RESULT/CODEBOOK/REVISION、环境代码/预检、旧审计/旧任务、节点、规范、网络、PROJECT_MAP 或其他历史。计算/校验只在 `/tmp` 进行并清理；不调用模型 API、不运行实验。
- 触发与边界：上一轮独立预注册审查 `0ed9b9d...` 判工程/治理 `PARTIAL`，要求修订 MAJOR-1/2、MODERATE-3/4/5、MINOR-1/2/4 并重新固定版本审查；构造窗口已提交 v2 修订。本任务审查 v2 是否逐项修复、是否仍存在阻断项，并给出是否建议进入“明确运行授权/输入生成”的预注册审查裁定；本任务不授予运行授权、不批准 N070/N071 回流。

## 2. 被审查固定版本与旧版对照

- **N072 预注册 v2 固定源提交**：`45344af681c5bbe57fb352fe9d4e1631228ef2d6`（full commit）。
- 逐文件引用（均按该提交字节核验）：
  - `45344af681c5bbe57fb352fe9d4e1631228ef2d6:nodes/N072-neutral-result-consumption-placebo/PREREGISTRATION.md#sha256:27adfa69307260a07e61fafbc3c2f2aef40bb9aab7c3c352236ba25e770b930d`
  - `45344af681c5bbe57fb352fe9d4e1631228ef2d6:nodes/N072-neutral-result-consumption-placebo/PREREGISTRATION_REVISION.md#sha256:223a23247d5d2471c321a79cf3d82dee8a9ca9606d7875ef9a33a5df4f094395`
  - `45344af681c5bbe57fb352fe9d4e1631228ef2d6:nodes/N072-neutral-result-consumption-placebo/CODEBOOK.md#sha256:9f50555e9e10ffbc1d2f749d373b90816ef0c8c10274b4ab90d6623fef1c8974`
  - `45344af681c5bbe57fb352fe9d4e1631228ef2d6:nodes/N072-neutral-result-consumption-placebo/RESULT.md#sha256:83c32177f57587d2478814e7159e08973a98d7107cbd45095343c87b39fd164a`
- 旧版/上轮审查（历史对照，不修改）：
  - 上轮审查结果：`0ed9b9d82be66d0a7722e28c05d5e7271aa47131:handoffs/20261227-n072-prereg-review-result.md#sha256:2d8e16d8a0f5b53ce77355aee6f220d3bde12b3e056b725d9c9483753bf2dd2a`（工程/治理 `PARTIAL`；不建议 v1 直接进入运行授权/输入生成）；
  - 上轮审查任务：`ae1a401b8366fd9eac6105c446e7adc3c17d0a12:handoffs/20261227-n072-prereg-review.md#sha256:cbbc4f76d7982be1f4a878829e504ca2dddb4e724496039021de7a1ae303fa9d`；
  - 旧预注册 v1：`9d69ab1aa6161e992e6e7ed31b423ffd4f761817:nodes/N072-neutral-result-consumption-placebo/PREREGISTRATION.md#sha256:6d7481dc1f57c6fdfcafcb7c4bd0a579f35e4945764c699de2dd5650f2bd5a70`；
  - 动态证据独立消费审计：`0904679bb688d87e589da2015ded4f09e9f80fff:handoffs/20261227-neutral-experiment-env-dynamic-evidence-audit-result.md#sha256:3f97d5dd743a4888fb385f0c67932597527f20c50ba9f4b58647b069318499ac`（`PARTIAL`，只给预注册评估资格，不给运行授权）；
  - 固定环境源：`99e78865a72028ee1a9f3cdd8485ad9dd35119b0`；动态证据提交 `514c5948b813f4203710994d17e62bd84e038e49`。

## 3. 重点核验清单（至少覆盖）

1. **固定性与范围保护**：核对上述文件哈希、提交链、旧版/旧审查未改写；确认 N072 仍仅预注册：无 `inputs/`、`runs/`、模型调用/实验结果；`RESULT.md` 仍 `PENDING`；N070/N071 回流与 E6b/I2/MW-001/GAP-01 状态未变。
2. **逐项修复核验**：
   - **MAJOR-1**：§4.1 扫描词表/允许内容边界是否与实际 `neutral_runner` 硬扫描一致；`forbidden_tokens` 与 `allowed_input_tokens` 是否固定、可执行、无冲突；是否明确 `source_refs` 相对路径、基础网络文本与目标/安慰剂必需 token 属允许内容；输入 manifest 需记录扫描结果的要求是否清楚；
   - **MAJOR-2**：P1 是否收紧为必须引用新增 `R_FIXED_7C3A` 目标特有事实；基线-only 选择 P1=0 且 S5=1 是否明确；CODEBOOK 边界例 A/B/C 是否足以区分；H2/S2/H3 关系是否自洽；
   - **MODERATE-3/4/5**：H4/S3/S1 是否已操作化/限定为描述性；n=10/臂 MDE/RD≥0.40 阈值、`REFUTED` 限定是否一致；CODEBOOK 是否固定正文提取、双编码全量、一致率时点/分母、UNKNOWN、第三裁决、映射脚本提交顺序；
   - **MINOR-1/2/3/4**：scope 长度（98 vs 102）与语义不对称是否记录；措辞是否明确“非真实领域”；是否新增授权后只读环境预检；§1 假设状态与 §11 §6.4 条件是否齐全。
3. **新问题/回归**：检查修订是否引入新矛盾（payload 字符串/长度、allowed/forbidden 词与固定网络文件是否命中、实际文件是否仍可生成/validate 静态兼容、引用是否完整、无短哈希/省略引用）；若不通过，逐项给 BLOCKER/MAJOR/MINOR/NOTE、证据、影响和修复要求。
4. **裁定**：给出工程/治理预注册审查 `PASS | PARTIAL | FAIL`（可限定范围）、科学/经验 `N/A`（无数据）、是否建议进入明确运行授权/输入生成；明确本结果不授予运行授权、不批准回流。若 `PARTIAL/FAIL`，列明重新提交触发条件。

## 4. 结果文件要求

`handoffs/20261227-n072-prereg-review-2-result.md` 须包含：固定源/文件 SHA-256、独立性声明；实际读取/核验/未核验边界；逐项旧发现与回归检查；新发现（如有）；工程/治理裁定与是否建议另行授权（非授权）；范围保护与未运行/未改源声明。构造窗口后续读取并追加消费记录；结果存在不等于验收或运行授权。
