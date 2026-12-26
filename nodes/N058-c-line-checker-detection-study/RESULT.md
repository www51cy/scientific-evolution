# N058 结果：C 线后继研究——确定性规则对 D6/D8/D9 的检出与误报评估（给定条件下）

> **对象契约**：类型=经验研究节点结果；初衷=执行 2026-12-26 N056–N057 远端审计 §8.2/§8.4：从 N015/GAP-04 固定历史缺口推进一次可检验 C 线后继研究并回流结果；职责=记录实验、逐假设裁定、复核、修订与结果回流；边界=无外部领域数据、非真实领域科学；不改 `tools/check_docs.py`/BASELINE/规范/历史节点/子项目；不执行 I2/B 线。

## 1. 预注册、版本与复核链

- 预注册（原提交）：`5e6a6597e4a4134ec33f63342706efde4bb24e2f:nodes/N058-c-line-checker-detection-study/PREREGISTRATION.md#sha256:9e5ddd459be59feaf173eb9b0cab8ec13083f90839bd70498be8eddc369be9f1`（旧版保留）。
- 预注册证据引用格式修订（内容/规则/预测不变；修订提交晚于实验，仅扩展 11 处 `` `...: `` 为完整 `27f868b...:` 引用）：`088fb567a34d6337d98bbb56a633b7a56dcf836f:nodes/N058-c-line-checker-detection-study/PREREGISTRATION.md#sha256:56e206fb13c53bec0c7cb391d4b703262da714da575b210cba8ba77bf0fe9350`；修订记录：`088fb567a34d6337d98bbb56a633b7a56dcf836f:nodes/N058-c-line-checker-detection-study/PREREGISTRATION_REVISION.md#sha256:282db39adec2520edc6304af38035fc7050405b073e2446b0fca3fdb62e331bf`。
- 固定源提交：`27f868b4b37f048898093d37e8e0c27e9cf4b5f3`。
- 产品/实验提交：`872ba893900ef3d7c108f37b22601e03eb1dbf7c`。
- 复核对象提交：`e185e24f38c9d608559842a94f2c1dc52817e6d4`；复核后修订提交：`77dd94575e181a7ac4cf155365c13ecafecf8a09`。
- 独立复核（1/1 轮，I1）：`77dd94575e181a7ac4cf155365c13ecafecf8a09:nodes/N058-c-line-checker-detection-study/REVIEW.md#sha256:2667304141ea5f6c8c4850261f745336a526d578ee866bf2e251d45f6ebf8aa1`（对象提交 `e185e24f38c9d608559842a94f2c1dc52817e6d4`）→ **`PARTIAL`**（无 BLOCKER/MAJOR；5 MINOR、3 NOTE；核心实验独立逐字节复现）。
- 修订记录：`77dd94575e181a7ac4cf155365c13ecafecf8a09:nodes/N058-c-line-checker-detection-study/REVISION.md#sha256:60f9523160c333790169dee385f88d3c9ffe9a22c2ce70b5db60f1e30fe7c5f8`。
- 当前阶段状态：`PARTIAL`（1/1 复核 PARTIAL；文档/口径发现已修订但未再复核，不签发 PASS）；科学/经验 `REFUTED`（复合假设否证；H2 局部支持保留）。

## 2. 实验与结果

- 实验脚本：`77dd94575e181a7ac4cf155365c13ecafecf8a09:nodes/N058-c-line-checker-detection-study/run_detection_study.py#sha256:a8a2da629cda7750eeea3b75a0791643a45bf37b6f4c6e4ae166a2ea89769df2`（未改）
- 机器结果：`77dd94575e181a7ac4cf155365c13ecafecf8a09:nodes/N058-c-line-checker-detection-study/results.json#sha256:ed9337bf80eac668b38ba7d108d77a412ed221f89c45bd0c84424cb37a390483`（未改；复核者在 `/tmp` worktree 初始化子模块后复现同哈希）
- 研究报告：`77dd94575e181a7ac4cf155365c13ecafecf8a09:nodes/N058-c-line-checker-detection-study/EXPERIMENT.md#sha256:d8f211c780edadd3b5d1ad4f003e8051e1d063e7be7ae05d58b1b714996239b5`
- 固定快照：S0 `9fa5214f9853cc477bcca5b4b726339bc42b168e`、S1 `6cc060cd0ec0fb8da8c6558c6b772610971d3273`、S2 `76096c1b08003c6023470e047267de593b94e7ef`、S3 `27f868b4b37f048898093d37e8e0c27e9cf4b5f3`。
- 结果摘要：
  - H1（R8 截断哈希引用）：**否证**。D8 注入 `S0` 后 R8=0；干净 S0–S3 R8=0。原因：N015 的 D8 变异替换 S0 快照 `BASELINE.md` 第8行独立“固定提交”行（当前仓库 `BASELINE.md` 同内容在第121行；S0 `BASELINE.md`：`9fa5214f9853cc477bcca5b4b726339bc42b168e:BASELINE.md#sha256:f3d64de6c1a3bb31238606ac478244938764f78b5b43af15c3df92df17e4614f`），不在 `commit:path#sha256:` 引用形状内，预注册规则不匹配。
  - H2（R9 上游来源段）：**局部支持（限定固定快照/规则）**。D9 注入后 R9=1（`README.md: missing upstream source section`）；干净 S0–S3 R9=0。
  - H3（R6 阅读顺序链）：**否证/受限**。干净 `S0` R6=1（`chain line not found`：S0 的 `AGENTS.md` 第7行阅读顺序为旧版，缺 `PROJECT_MAP.md`/`science/README.md`/`BASELINE.md`）；干净 S1–S3 R6=0；D6 注入 S0 后 R6=1 但与干净 S0 误报同为 `chain line not found`，检出与误报不可区分。实现上 R6 在预注册基础上额外要求候选行含 `BASELINE.md`（见 EXPERIMENT §5）。
  - H4（基线复现/D7）：**支持**。快照 S0 自身 `tools/check_docs.py` 检出 D1–D5，未检出 CLEAN/D6/D7/D8/D9；R8/R9 对 D7 0 命中（R6 在 S0 恒报错，不构成 D7 特异检出）。
  - H5（干净快照基线）：**支持**。S0–S3 快照自身检查器均 exit 0。
  - 指标说明：`results.json` 的 `extended_detected` = `baseline.detected OR 任一规则 count>0`，是“任一规则有信号”，不是缺陷特异检出；S0 上 R6 恒报 1 使该列表含 CLEAN/D7/D8 等，逐缺陷判断以 `baseline`/`rules` 与预注册假设为准（见 EXPERIMENT §5）。
  - 复合预注册假设（R6/R8/R9 均检出对应注入且干净快照零误报）被否证；仅 R9 局部成立；阴性/受限结果保留。

## 3. 复核发现与修订

- 独立复核（对象 `e185e24f38c9d608559842a94f2c1dc52817e6d4`）判 `PARTIAL`：无 BLOCKER/MAJOR；核心结果可复现、逐假设裁定/回流/保护文件均通过；MINOR：BASELINE 行号错写第121行（S0 实为第8行）、RESULT §7“修订记录：无”与预注册修订记录矛盾、标题残留“产品提交待固定”、R6/R8 实现细节与预注册字面差异（R6 行过滤、SKIP_DIRS）、`extended_detected` 指标语义易混淆；NOTE：预注册格式修订晚于实验、补充观察范围措辞、回流时点在复核前。
- 修订提交 `77dd94575e181a7ac4cf155365c13ecafecf8a09` 已处理（见 `REVISION.md`）：更正行号（S0 第8行/当前第121行）、RESULT 标题与修订记录矛盾修正、EXPERIMENT 新增 §5 实现细节/指标说明（R6 行过滤、SKIP_DIRS 仅 `.git`/`scientific_evolution_pilot`、`extended_detected` 语义、子模块运行前提）、补充观察限定 4 快照、明确预注册格式修订时序与内容不变；脚本/`results.json`/预注册规则未改。
- 预算 1/1 已用尽，修订后未再复核；N058 工程/治理维持 `PARTIAL`；科学/经验仍 `REFUTED`。

## 4. 结果回流（已执行）

- `CURRENT.md` GAP-04 与“已确立科研事实”表新增 N058 行；`PROJECT_MAP.md` GAP-04 更新为 N058 结果与下一轮条件；`GAP-04` 保持未关闭；候选规则未采纳、未改 `tools/check_docs.py`/BASELINE。
- 下一轮判断：若继续，须新预注册：(i) R9 更大历史范围/负例评估后再决定是否提议纳入检查器；(ii) D8 明确独立固定 commit 行 vs 哈希引用两种形态及合法缩写边界；(iii) R6 版本感知链规则；(iv) D7 语义措辞仍需独立复核/语义判定。
- 附带完成审计 §8.4：N057 预注册 `INPUT_RULING` 引用补全为 `c693c43d8f4bb02e65cd2b6eab8667a690c4f98e:nodes/N057-n051-n056-network-capability-migration/INPUT_RULING_20261226.md#sha256:35e3b65acc059f68ec50cb918620b76de833fe6bb9f4bc368094587d18b16999`（`77dd94575e181a7ac4cf155365c13ecafecf8a09:nodes/N057-n051-n056-network-capability-migration/PREREGISTRATION.md#sha256:d740a93e3ea3a3d7776f5d3a911898c19b75487f831ea9c79a9eaf6cb4d6b52f`）；补正记录：`77dd94575e181a7ac4cf155365c13ecafecf8a09:nodes/N057-n051-n056-network-capability-migration/REVISION_EVIDENCE_REF.md#sha256:82603942816007e1b434c9b8a602e4d12b8285e8ea2a0339e815c7718bcdd6bc`；旧版保留于 git 历史；N057 仍 `PARTIAL`。

## 5. 验证（修订提交复跑）

- `python3 -B tools/check_docs.py` → `OK: links, evidence hash refs, node files and status tables valid`。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- `python3 -B science/network/query.py validate` → `OK: network valid (81 nodes, 109 edges, 8 branches)`。
- `python3 -B -m unittest science.network.test_network -q` → 17 tests OK。
- 复核者独立复现：`/tmp` worktree 复制运行脚本（初始化 `scientific_evolution_pilot` 符号链接）→ `results.json` SHA-256 `ed9337bf...` 逐字节一致；`git status` clean。
- 未改 `tools/check_docs.py`/BASELINE/CHARTER/DEFINITION/GOVERNANCE/STRUCTURE/AGENTS/HANDOFF/历史节点/N015/N055/N056 包/`science/network/network.json`/handoffs/子项目。

## 6. 边界与未证明事项

- 本节点为内部固定快照/规则受控研究（给定条件下）；无外部领域数据；不构成真实领域科学发现、科学能力继承、无前史自主选择、I2 或 E6b；E6b 仍 `partial`、I2 仍 `NOT EXECUTED/NOT SATISFIED`、MW-001 `RECORDED`、GAP-01 未开始。
- 仅 4 快照/10 注入/原型规则；未做误报率大规模评估；R6 版本感知规则与重新设计的 D8 规则未测试；D7 未解决；GAP-04 未关闭。
- 复核为 I1（独立上下文 AI，同仓库、非无前史远端/新机器/外部人类）；非 I2 验证或外部审计；修订后版本未再复核。

## 7. 结果裁定

- 工程/治理验收：`PARTIAL`（1/1 轮独立复核 `PARTIAL`：核心实验/复现/回流/边界通过，5 MINOR 文档/口径发现已在 `77dd94575e181a7ac4cf155365c13ecafecf8a09` 修订，按预算未再复核，不签发 PASS；后继新工作包须新预注册+新复核预算）。
- 科学/经验裁定：`REFUTED`（复合预注册假设被否证；H2 R9 局部支持、H4/H5 支持保留；仅限固定快照/候选规则；非真实领域、不证明科学能力/E6b/I2）。
- 复核轮次与预算核对：1 / 1（已用尽）。
- 复核是否覆盖前提、继承假设与出处链：是；复核核验提交链/受保护文件/哈希/预注册修订/`results.json` 一致性/独立复现/逐假设逻辑/回流；修订后版本未再覆盖。
- 内部一致与外部/经验有效性分开：脚本/结果/报告一致与独立复现为工程证据；结果仅限固定快照与候选规则。

## 8. 认识变化与对现行规则影响

- 认识变化：仅 R9 形态在固定快照局部成立；D8 注入位置（独立固定 commit 行）与哈希引用形状需区分；R6 暴露阅读顺序链版本依赖；D7 仍未解决；`extended_detected` 是“任一规则有信号”而非特异检出。
- 对现行规则影响：`维持暂定`；不改规范/基线/检查器/网络/历史；候选规则不自动采纳。
- 修订记录：无内容/规则修订；预注册引用格式修订见 `PREREGISTRATION_REVISION.md`；N057 引用补正见 `REVISION_EVIDENCE_REF.md`；复核后文档/口径修订见 `77dd94575e181a7ac4cf155365c13ecafecf8a09:nodes/N058-c-line-checker-detection-study/REVISION.md#sha256:60f9523160c333790169dee385f88d3c9ffe9a22c2ce70b5db60f1e30fe7c5f8`。

## 9. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`）；消费 N015 实验/注入脚本、N013 检查器边界、GAP-04、远端 N056–N057 审计 §8.2/§8.4；不宣称 `REUSED`。
- 改变的决定：C 线不等待 B，先以固定历史缺口做一次受控经验研究；结果否证复合假设并回流。
- 失败拒绝条件：若规则无定义/无对照/无失败条件、结果不回流或把原型/阴性写成科学能力，则拒绝；后续修订按 §6.2。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N057；来源：2026-12-26 远端审计 §8.2 + N015/GAP-04；`line_transition`：`none`。

## 10. 能力增量、目标距离与下一步

- 能力增量：实验脚本 + results.json + 研究报告 + 一次否证/部分支持经验结果 + GAP-04 回流；未新增科学能力/网络节点/基线。
- 目标距离：E6b 仍 `partial`；I2 未执行；GAP-01 未开始；MW-001 `RECORDED`；C 线仅完成一次给定条件下研究，未形成连续闭环。
- 下一步出处：按审计 §8 另立节点：B 线新工作包对 N056 修订版独立复核；C 线可另立预注册按 N058 结果设计下一轮（R9 扩展评估/D8 形态/R6 版本感知）；A 线继续工具清单/lifecycle/分支归属。不自动执行。
