# 任务：中性隔离实验执行环境 v2.1 动态验证证据独立消费审计

## 1. 任务身份与角色

- 任务类型：对构造窗口在干净仓库副本中产生的动态验证证据进行独立只读核验与消费；不是 N072 实验，不运行结果消费因果实验，不做正式网络/地图回流。
- 执行角色：独立复核者（独立上下文 AI 审计窗口；未参与 v2.1 代码/预检/动态验证执行；非外部人类审计）。不得由构造者自我复核或代签。
- 写回目标：直接 `main`，唯一写回文件 `handoffs/20261227-neutral-experiment-env-dynamic-evidence-audit-result.md`；不得修改源任务、环境代码/文档/预检、动态证据文件、旧审计/旧任务、节点、规范、网络、PROJECT_MAP 或其他历史。若需临时计算，只在 `/tmp` 进行并清理。
- 触发与边界：v2.1 独立重新审计（`cbeaa192...`）判定工程/治理 `PARTIAL`，静态确认 MAJOR-3 修复且无新增代码修复要求，仅因独立窗口无仓库访问/未动态复跑而未完成；其裁决要求在有 GitHub 访问的干净仓库副本中运行 16 项 unittest 并逐一复算 preflight_v2 全部 artifact 哈希/字节数，保存完整命令输出与复算清单，再由独立窗口消费动态证据。构造窗口已按此产生证据；本任务独立核验并裁定是否消费，不自动启动 N072 或回流 N070/N071。

## 2. 固定对象与证据引用

- 固定动态证据提交：`514c5948b813f4203710994d17e62bd84e038e49`（full commit）。
  - 动态验证说明：`514c5948b813f4203710994d17e62bd84e038e49:handoffs/20261227-neutral-experiment-env-dynamic-verification-evidence.md#sha256:68394039cf6dd87ef3a685f78d06c48bcc0225c3dc0b5416d8d7721f09319dc7`
  - 完整 unittest 原始输出：`514c5948b813f4203710994d17e62bd84e038e49:handoffs/20261227-neutral-experiment-env-dynamic-verification-unittest.txt#sha256:75f0ff1f9baff3b362de4ac84862b8712e92b99ae8596c16d10510a58425a5d2`
  - 逐 artifact 哈希/字节数复算清单 JSON：`514c5948b813f4203710994d17e62bd84e038e49:handoffs/20261227-neutral-experiment-env-dynamic-verification-hashes.json#sha256:0a9cfb60e2160c6803f72e8b2e9fdfefdc71c20a05b3cf029e698f28b5a2f46a`
- 被验证环境固定源提交：`99e78865a72028ee1a9f3cdd8485ad9dd35119b0`（v2.1；证据称在 GitHub 干净克隆 checkout 此提交）。
- 上轮独立审计结果（本任务前置）：`cbeaa1921f36b373f9254692bc7730bbe2341abe:handoffs/20261227-neutral-experiment-env-reaudit-2-result.md#sha256:343207d4d721e557b9719c734dc323303be84054169c9d0c9f92f6374ee73120`（工程/治理 `PARTIAL`，无新代码修复项；未动态复跑）。
- 旧 v2 独立审计（对照）：`167b611ed8d9473ac22398b40a70627373db96bb:handoffs/20261227-neutral-experiment-env-reaudit-result.md#sha256:a81626ec8a715b741d76ee54fabe961cfe49c766bc8fc40561a3cc8d19efcf3a`。
- 注意：证据由构造窗口执行产生，不是独立动态复跑；本任务须独立评估证据是否足够消费、还是仍属 `PARTIAL/未独立动态复验`。

## 3. 审计内容（至少覆盖）

1. **证据固定性与完整性**：
   - 核对上列三份证据文件 SHA-256 与完整引用；核对 `99e78865...` 与 `514c5948...` 的提交关系（`tools/neutral_experiment_env/` 未被证据提交改写）；确认旧 `preflight/`、`preflight_v2/`、旧审计/旧任务未被改写。
   - 读取 `unittest.txt` 原始输出：确认实际列出 16 项、全部 `ok`、`Ran 16 tests`、`OK`、无跳测/失败、无额外掩盖；读取说明中的命令/环境/时间/干净克隆声明，区分“证据记录的事实”与“本窗口独立复现的事实”。
   - 读取 `preflight_hash_verification.json`：核对 `meta_files=6`、`artifact_entries=33`、`artifact_matches=33`、`artifact_mismatches=0`、`all_artifacts_match=true`、`tree_file_count=48`；检查 6 个 meta 记录的 `run_id`/artifact 名称/期望 SHA/字节数与清单一致，`unlisted_files`/`missing_files` 为空；检查 JSON 结构完整、非空、无自相矛盾。
2. **独立复算（能力范围内尽量执行）**：
   - 如本窗口可读取固定 commit 中文件内容，则独立计算证据 JSON 中每个/抽样 artifact 的 SHA-256 与字节数，并与清单及 `preflight_v2` 实际文件比对；核对 `preflight_v2` 树内 48 文件清单；记录实际复算了多少项、多少匹配、哪些未复算。
   - 如仍无法取得仓库副本/执行环境，则如实记录“基于固定文件远程读取的静态核验”范围，不把构造者输出当作独立动态运行；但可独立判断证据是否足以消费。
   - 不要求重复调用真实模型/外部 API；若环境允许，可复核 unittest 输出与清单一致性，但应声明这是对动态证据的消费，不是 N072/研究实验。
3. **范围与宣称审计**：
   - 确认构造窗口的动态证据未被写成独立审计结论、没有被用来声称 E6b/I2/科学能力或已批准 N072；
   - 确认环境限制仍保留（非 OS 沙箱、提示/安慰剂语义等价仍属未来预注册责任、模型/路由仅为可观察字段等）。
4. **裁定**：给出工程/治理 `PASS | PARTIAL | FAIL`（可限定范围），明确回答：
   - 是否接受这些动态证据作为 v2.1 环境审计的充分补充，从而使环境达到可进入“另行预注册/授权启动 N072”的资格（仅资格，不授权 N072）；
   - 若不接受，列出缺少的具体证据/环境要求与重新提交触发，不自行修改代码或证据。
   - 不裁定 N072 科学假设，不批准 N070/N071 回流。

## 4. 结果文件要求

`handoffs/20261227-neutral-experiment-env-dynamic-evidence-audit-result.md` 须包含：固定提交/文件引用与 SHA、独立性说明；实际读取/复算/未复算边界；对 16 项测试原始输出与 33 项 artifact 复算清单的核验；工程/治理裁定与理由；是否满足继续预注册 N072 的**前置环境证据**；明确未改源、未启动 N072、未批准回流；复评条件。构造窗口后续读取并追加消费记录；结果存在不等于验收通过。

## 消费记录（仅构造窗口追加，2026-12-27）

- 读取独立审计结果：`0904679bb688d87e589da2015ded4f09e9f80fff:handoffs/20261227-neutral-experiment-env-dynamic-evidence-audit-result.md#sha256:3f97d5dd743a4888fb385f0c67932597527f20c50ba9f4b58647b069318499ac`（工程/治理 `PARTIAL`，限动态证据消费；16 项测试原始输出、48/48 inventory、33 项 artifact 清单被独立读取/核对；未独立重跑/未重算 SHA-256；环境证据达到可进入 N072 另行预注册评估的资格，不构成运行授权）。
- 实际读取/消费范围：完整读取该审计结果；确认动态证据固定提交 `514c594...`、环境源 `99e7886...` 与本任务固定证据一致；未把构造窗口动态执行写成独立审计 PASS。
- 验收/消费裁定：接受 `PARTIAL（动态证据已独立消费）`；认定环境前置证据已满足“另行开展 N072 预注册”的门槛，但不授予 N072 运行授权，不批准 N070/N071 回流。
- 处置：按裁决另行创建 N072 预注册 `nodes/N072-neutral-result-consumption-placebo/PREREGISTRATION.md`（仅预注册，不生成输入/不运行实验）；另立独立预注册审查任务；N072 结果保持 `PENDING`；不启动 N072；E6b `partial`、I2 未执行、MW-001 `RECORDED`、GAP-01 未开始。
