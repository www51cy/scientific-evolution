# N060 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N060 C 线第二轮受控研究（Q_GAP04）；职责=记录范围、裁定、发现、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N060 起草/实施；只读检查、哈希重算、独立重写规则校验、在 `/tmp/n060-review` worktree 独立复现并清理；未修改主仓）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 复核提交（对象）：`e70229c86fc6460955a7f7312ddf01fdf2846a69`。
- 预注册提交：`6efe6d75fc7daa6ac8fdefa4fd3e767182987be1`；产品/实验提交：`0566060aad81d367646da2d64920f32169ac5644`；固定源提交：`4c45b3488823b377af15c5dd7883af854f50666d`。
- 复核轮次：1 / 1（预注册预算上限；预算已用尽）。

## 2. 总体裁定（被复核版本）

- **工程/治理：`PARTIAL`**（核心实验可独立复现、证据哈希全部匹配、H1–H6 与预注册预测一致、保护文件未改、测试通过；但存在 1 项 MAJOR 预注册程序记录缺失与 2 项 MINOR 文档缺陷、2 项 NOTE）。
- **科学/经验：`SUPPORTED_LIMITED`**（仅限固定 6 快照/11 注入/候选原型规则；非真实领域、不证明 E6b/I2/科学能力/自主闭环；候选规则未采纳、GAP-04 未关闭）。

## 3. 发现

1. **[MAJOR] 预注册要求的每例注入 baseline 检出/退出码未记录**
   - 预注册 `6efe6d75fc7daa6ac8fdefa4fd3e767182987be1:nodes/N060-q-gap04-checker-rules-study/PREREGISTRATION.md#sha256:9241f7a15a65d110701445ab7b3acc2e9d0d8aa7d20a3e61ea1b2561900fcaf7` §3 要求 11 例注入记录每例 baseline 检出、退出码与各规则计数。
   - `0566060aad81d367646da2d64920f32169ac5644:nodes/N060-q-gap04-checker-rules-study/run_q_gap04_study.py#sha256:e6b8f46de7cfd8fb7a5e0d1ee96f98609da1bb10f930f6ac71e89ed9479473a6` `run_injected` 仅 `apply_mutation` + `run_rules`，未调用 `run_baseline`；`results.json`（`0dc6dd6c...`）的 `injected_cases` 无 `baseline`/returncode；`EXPERIMENT.md`/`RESULT.md` 未说明该省略或修订。不影响 H1–H6 规则计数结论，但属预注册程序交付缺失，应补记或走新预注册。
2. **[MINOR] RESULT §2 标题残留“（产品提交待固定）”**
   - `e70229c86fc6460955a7f7312ddf01fdf2846a69:nodes/N060-q-gap04-checker-rules-study/RESULT.md#sha256:9e8f71b83a8948f35c7e6c50ad174d5716a5e52cfd546df66e142b49f263ff6f` 第12行，而第9行已固定产品提交 `0566060a...`。
3. **[MINOR] CURRENT 第60行重复插入 N060 状态且与状态表不一致**
   - `e70229c86fc6460955a7f7312ddf01fdf2846a69:CURRENT.md#sha256:6fa354d0c69e4bb38efed7fb505799ebb00fa3036a4045a304df2bbc4248ed7d` 第60行同时有“N060 实施中（待独立复核，Q_GAP04 下一轮受控研究）”与“N060 实施中（待独立复核，Q_GAP04 第二轮 C 线受控研究）”；第128行/README 为 `PENDING`。
4. **[NOTE] R6 实现潜在字面歧义**：`run_q_gap04_study.py` 第105–113行以“含 `→` 且含 `README.md`”取首行并 `find("README.md")`；若候选行仅在 `science/README.md` 出现 `README.md` 可能子串误匹配；本次 S0–S5 均只有1候选行且链符合预期；第115行 `present` 未使用。建议后续用词边界/明确 token 解析。
5. **[NOTE] SKIP_DIRS 未列 `qlib`/`nautilus_trader`**（脚本第29行）；本次 worktree 中这些目录为空未影响结果；若在已初始化子模块环境运行可能扫描额外 `.md`。另“证明 R9_HEAD 不足”建议改为“表明（限定于构造注入）”；整体 `SUPPORTED_LIMITED` 已限定。

## 4. 已核验命令与结果摘要

- 变更范围 `git diff --name-status 4c45b34..e70229c` 仅 N060 5 文件 + CURRENT/PROJECT_MAP/README；受保护文件无 diff。
- 提交链 `6efe6d7^=4c45b34`、`0566060^=6efe6d7`、`e70229c^=0566060`。
- 证据引用自动校验：N060 文档全部 `commit:path#sha256`（PREREG 12、RESULT 4）匹配；预注册 `9241f7a1...`、脚本 `e6b8f46d...`、`results.json` `0dc6dd6c...`、`EXPERIMENT.md` `86bd35c2...` 与提交一致。
- 独立规则复算（不复用 N060 脚本）：S0–S5 干净 `R6_VERSION/R8_LINE/R8_REF/R9_HEAD/R9_CONTENT=0/0/0/0/0`；11 注入逐项计数与 `results.json` 完全一致；上游来源正文均 350 非空白字符含 `SHA-256` 与 `/root/`；R6 候选链 S0 旧核心链、S1–S5 核心+可选三 token 顺序正确。
- 独立复现：`/tmp/n060-review` worktree（固定 `e70229c`，链接 `scientific_evolution_pilot`）运行脚本 → `results.json` SHA `0dc6dd6cd6d4315041652e8d45a858aa25162d55cadc05e303a5e7adecacb366` 逐字节一致；清理完成，主仓 clean。
- 测试：`tools/check_docs.py` OK；`tools.test_check_docs` 5 OK；`query.py validate` OK(83/111/8)；`science.network.test_network` 18 OK。
- 回流核对：CURRENT 第35/44行、PROJECT_MAP 第175行 GAP-04 与结果一致；README 第82行 PENDING；line 字段完整；边界（未采纳、GAP-04 开放、未证明 E6b/I2/真实领域/自主闭环）保留。

## 5. 残余风险与后续

- 若需 N060 达到无 MAJOR/PASS，应补充记录 11 例注入 baseline 检出/退出码，或按治理记录预注册程序偏差并走新预注册/复核；预算 1/1，不能静默补写或事后调规则。
- 修复 RESULT 标题与 CURRENT 重复状态文本；后续评估 R9_CONTENT 启发式误报、R6 可选 token 缺失、D7 语义、更大语料/其他仓库、子模块扫描边界；规则仍未采纳、GAP-04 仍未关闭。

## 6. 复核后修订记录（构造窗口）

- 构造窗口在后续修订提交（`REVISION.md` 记录）：新增 **post-review** `run_baseline_supplement.py` 与 `baseline_supplement.json`，在固定 11 注入案例上运行快照自身 `tools/check_docs.py`，如实记录 baseline 均 rc=0/未检出（明确标注为复核后补充、不修改原 `results.json`/规则/预测/预算）；修正 RESULT §2 标题与 H4 措辞（“表明（限定于构造注入）”）、EXPERIMENT H4 措辞、CURRENT 第60行重复状态；R6/SKIP_DIRS NOTE 记录为限制不静默改脚本。修订未再复核，N060 工程/治理维持 `PARTIAL`，科学/经验维持 `SUPPORTED_LIMITED`（限定）；旧提交/旧复核对象保留。

## 7. 复核边界声明

本复核为 **I1 级独立上下文只读 AI 复核**：未参与 N060 起草/预注册/实施；仅 `/tmp/n060-review` 复现后清理，未修改主仓；未执行 B 线/I2/下一轮研究；不是 I2 验证，也不是外部人类审计。工程/治理裁定仅针对固定提交 `e70229c86fc6460955a7f7312ddf01fdf2846a69` 范围；科学/经验结果仅限固定快照/候选规则。
