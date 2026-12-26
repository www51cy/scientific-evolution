# N058 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N058 C 线受控经验研究（D6/D8/D9 规则检出与误报）；职责=记录范围、裁定、发现、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N058 起草/实施；只读检查、哈希重算、临时 `/tmp/n058-review` worktree 独立复现；未修改主仓库）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 复核提交（对象）：`e185e24f38c9d608559842a94f2c1dc52817e6d4`。
- 预注册原提交：`5e6a6597e4a4134ec33f63342706efde4bb24e2f`；格式修订提交：`088fb567a34d6337d98bbb56a633b7a56dcf836f`；实验产品提交：`872ba893900ef3d7c108f37b22601e03eb1dbf7c`；固定源提交：`27f868b4b37f048898093d37e8e0c27e9cf4b5f3`。
- 复核轮次：1 / 1（预注册预算上限；预算已用尽）。

## 2. 总体裁定（被复核版本）

- **工程/治理：`PARTIAL`**（无 BLOCKER/MAJOR；核心实验可逐字节复现、预注册已固定且格式修订保留旧版、H1–H5 裁定与阴性结果如实、回流与受保护文件核对通过、全部检查通过；但存在 5 项 MINOR 与 3 项 NOTE 文档事实/口径问题）。
- **科学/经验：`REFUTED`（复合预注册假设被否证；H2 R9 局部支持保留）**（内部固定快照/规则受控研究，非真实领域科学；不改变 I2/E6b）。

## 3. 发现

1. **[MINOR] BASELINE 行号错误**：`e185e24f38c9d608559842a94f2c1dc52817e6d4:nodes/N058-c-line-checker-detection-study/RESULT.md#sha256:7f753bd656233e13681195e8031520f1575036425760c6b61c998a418492331f` 第20行与 `...:nodes/N058-c-line-checker-detection-study/EXPERIMENT.md#sha256:22921068b8c48405ddce4da4ca976b6411a708e226e4c58a7dfc29b132ccb63e` 第22行称 D8 变异替换 `BASELINE.md` 第121行独立“固定提交”行；实际 S0 快照 `9fa5214f9853cc477bcca5b4b726339bc42b168e:BASELINE.md#sha256:f3d64de6c1a3bb31238606ac478244938764f78b5b43af15c3df92df17e4614f` 共52行，该行在第8行（第121行是当前仓库 `BASELINE.md` 同内容）。不影响 R8=0/H1 否证实质。
2. **[MINOR] RESULT 内部矛盾**：RESULT 第55行“修订记录：无（预注册/旧记录未改…）”与同文件第8行预注册格式修订记录及 `088fb56...:PREREGISTRATION_REVISION.md#sha256:282db39adec2520edc6304af38035fc7050405b073e2446b0fca3fdb62e331bf` 冲突。
3. **[MINOR] RESULT 第13行标题残留“（产品提交待固定）”**，而第10行已固定产品提交 `872ba893900ef3d7c108f37b22601e03eb1dbf7c`。
4. **[MINOR] R6/R8 实现细节与预注册文字不完全一致**：脚本 R6 候选行额外要求 `"BASELINE.md" in ln`（干净 S0 报 `chain line not found` 而非缺 token）；`SKIP_DIRS` 仅 `.git`/`scientific_evolution_pilot`，未列 `qlib`/`nautilus_trader`（本次 worktree 目录为空，不影响 R8=0；H3 否证结论不变）。
5. **[MINOR] `results.json` 的 `extended_detected` 语义易混淆**：该字段为 `baseline.detected OR any rule count>0`，S0 上 R6 恒报 1，故列 CLEAN/D1–D9；RESULT/EXPERIMENT 已透明说明不构成 D7 特异检出，但字段名应改（如 `any_rule_signal`）或附注。
6. **[NOTE] 预注册格式修订时序**：`5e6a659`（预注册）→`872ba89`（实验+回流）→`088fb56`（格式修订）；修订仅扩展 11 处 `...:` 引用（规则/预测/判据不变、旧版保留），但修订记录未明说修订提交晚于实验。
7. **[NOTE] 补充观察范围措辞**：EXPERIMENT 第28行“当前仓库历史中不存在…”实际仅检验 S0–S3 四个快照；RESULT 已限定 4 快照。
8. **[NOTE] 回流时点在独立复核前**：`e185e24f...:CURRENT.md#sha256:6ef854f5853741c9615ad7d4b0f10df30e04f67f849293250becc524edd924b2` 已加 N058 行（状态仍 `PENDING`，表述为暂定/否证，无过度宣称），属流程时序提示。

## 4. 已核验命令与结果摘要

- `HEAD=e185e24f38c9d608559842a94f2c1dc52817e6d4`，工作树 clean；`git diff --name-status 27f868b...e185e24` 仅 `CURRENT.md`、`PROJECT_MAP.md`、`README.md`、N057 `PREREGISTRATION.md`/`REVISION_EVIDENCE_REF.md`、N058 新增文件；受保护文件（`tools/check_docs.py`、`tools/test_check_docs.py`、`BASELINE.md`、CHARTER/DEFINITION/GOVERNANCE/STRUCTURE/AGENTS/HANDOFF、N015/N055/N056、`science/network/network.json`）diff 为空。
- 哈希全部匹配：旧/新预注册 `9e5ddd...`/`56e206...`、修订记录 `282db3...`、脚本 `a8a2da...`、`results.json` `ed9337...`、`EXPERIMENT.md` `229210...`、N057 `REVISION_EVIDENCE_REF.md` `826039...`、N057 预注册 `d740a93...`、`INPUT_RULING` `35e3b6...` 及预注册引用的 N015/N013/tools/固定源文档。
- 预注册修订 diff：仅 4 行、11 处 `...:` 扩展为 `27f868b...:`，其余内容零变更。
- `results.json` 内部一致：`baseline_detected`=`D1..D5`；`clean_rule_findings`=`{R8:0,R9:0,R6:1}`；`clean_baseline_returncodes` 全 0；无遗漏阴性。
- 独立复现：`/tmp/n058-review` worktree 复制运行脚本（初始化 `scientific_evolution_pilot` 符号链接后）→ 输出 SHA-256 `ed9337bf80eac668b38ba7d108d77a412ed221f89c45bd0c84424cb37a390483` 与提交版逐字节一致，退出码/摘要相同；清理完成，主仓库 clean。
- 规则证据：S0 `BASELINE.md` 第8行 `- 固定提交：9b106f94...`，完整 `commit:path#sha256:` 在第14–20行；S0 `AGENTS.md` 第7行旧链缺 `PROJECT_MAP.md`/`science/README.md`/`BASELINE.md`；S0–S3 `README.md` 均有 `## 上游来源`（S0 第11行，S1–S3 第13行）。
- 必需检查：`tools/check_docs.py` rc=0；`tools.test_check_docs` 5 OK；`query.py validate` OK(81/109/8)；`science.network.test_network` 17 OK。
- 回流核验：CURRENT GAP-04/事实表、PROJECT_MAP GAP-04、README N058 行准确反映 H1/H3 否证、H2 局部支持、D7 未解决、规则未采纳、checker/基线未改、GAP-04 未关闭；无过度宣称。
- 逐假设逻辑：H1/H3 否证、H2 局部支持、H4/H5 支持、复合假设被否证与预注册判据相符。

## 5. 残余风险与后续

- 修正 Finding 1–3 文档事实/陈旧文字；对 Finding 4 实现细化显式记录；`extended_detected` 后续版本改名/附注；复现依赖子模块初始化；研究范围仅 4 快照/10 注入；D7 未解决、GAP-04 保持开放。

## 6. 复核后修订记录（构造窗口）

- 构造窗口已在后续修订提交（`REVISION.md` 记录）更正 Finding 1–5：BASELINE 行号改为 S0 第8行（并说明当前仓库第121行）、RESULT 标题/修订记录矛盾修正、EXPERIMENT 增加“实现细节与指标说明”显式记录 R6/R8 实现细化与 `extended_detected` 语义、补充观察限定 4 快照、明确预注册格式修订时序（晚于实验、仅格式、旧版保留）。按预注册 1/1 复核预算未追加第二轮独立复核，N058 工程/治理维持 `PARTIAL`，不签发 PASS；科学/经验仍 `REFUTED`（H2 局部支持保留）；旧提交/旧复核对象保留。

## 7. 复核边界声明

本复核为 **I1 级独立上下文只读 AI 复核**：未参与 N058 起草/预注册/实施；仅临时 worktree 复现检查并清理，未修改主仓库；未执行 I2/模型会话；不是 I2 验证，也不是外部人类审计。工程/治理裁定仅针对固定提交 `e185e24f38c9d608559842a94f2c1dc52817e6d4` 范围；科学/经验结果仅限固定快照/候选规则，非真实领域结论。
