# 任务：中性隔离可审计实验执行环境独立审计

## 1. 任务身份与角色

- 任务类型：对已构建基础设施的独立只读审计（不是 N072 实验，不是结果消费重跑，不是正式网络/地图回流）。
- 执行角色：独立复核者（独立上下文 AI 审计窗口；未参与该环境的设计/实现/预检；非外部人类审计）。
- 写回目标：直接 `main`，唯一写回文件 `handoffs/20261226-neutral-experiment-env-audit-result.md`；不得修改源任务、环境代码/文档/预检、节点记录、规范、网络、PROJECT_MAP 或其他历史记录。若需要测试，只在 `/tmp` 下创建临时文件/目录并自行清理。
- 触发与边界：本任务由 2026-12-26 N071 远端审计裁决（先建立并独立审计中性执行环境，通过后才能另立新节点/新预注册/新复核预算）引出；审计通过也不自动启动 N072 或回流 N070/N071。

## 2. 被审计固定版本

- **环境固定源提交**：`8974016f0ba7dfb34013c278111a717caef497ac`（full commit）。
- 环境规格与用法：`8974016f0ba7dfb34013c278111a717caef497ac:tools/neutral_experiment_env/README.md#sha256:f9d6b4aba2e35c48cafeabde27a68486566d8488a6b1a56c16c43d3fdd511844`
- 请以以下逐文件完整引用为准：
  - `8974016f0ba7dfb34013c278111a717caef497ac:tools/neutral_experiment_env/README.md#sha256:f9d6b4aba2e35c48cafeabde27a68486566d8488a6b1a56c16c43d3fdd511844`
  - `8974016f0ba7dfb34013c278111a717caef497ac:tools/neutral_experiment_env/neutral_runner.py#sha256:e22f11577126047e0cb890906df63a434a5917980f63e5ae4eba1527d1ead8e0`
  - `8974016f0ba7dfb34013c278111a717caef497ac:tools/neutral_experiment_env/run_batch.py#sha256:7d8d70c8bf858070a569fe93856cbf1a60c27794575f31188a9669edd2f94b2b`
  - `8974016f0ba7dfb34013c278111a717caef497ac:tools/neutral_experiment_env/system_prompt.txt#sha256:c89fc7837365e91a119be006e8a854128e93b81b311ced367094ad283499c1b1`
  - `8974016f0ba7dfb34013c278111a717caef497ac:tools/neutral_experiment_env/test_neutral_env.py#sha256:c0745864c7ec39e8c0ded809beacc2935b7c2be14de51cbb52b53236d4af0e81`
  - `8974016f0ba7dfb34013c278111a717caef497ac:tools/neutral_experiment_env/preflight/single/run/meta.json#sha256:00789f0a8fabeef34e2ec7aa02776e848fb9b7ee2226344b54b12cd722df2dd0`
  - `8974016f0ba7dfb34013c278111a717caef497ac:tools/neutral_experiment_env/preflight/single/run/transcript.session.jsonl#sha256:20f8a46dea6310e9b3ed60c0ac0062112ce8f91c3102b93ec0f2bb6bfd697222`
  - `8974016f0ba7dfb34013c278111a717caef497ac:tools/neutral_experiment_env/preflight/batch/batch_manifest.json#sha256:f51fa522e2aa9ea73d23d823a20ddae558d60a895a79544b3f3af0844d0ac87b`
- 上下文（非本任务修改对象）：N071 远端审计 `76918177c3a36286294592c9fd1fb3041b96425e:handoffs/20261226-n071-remote-state-audit-and-next-step.md#sha256:eb0bf6c1d6157851ba36c1b8423011a0fb0094aaed9b1bcd7907ba6c7947999d`；N071 显式勘误 `575f47b164328cf108b014a7b87acfdb23a9b29b:nodes/N071-second-round-result-consumption/ERRATA.md#sha256:29283c67dbaf68b3d54656d534acd9c2e4b2fc258ce452e622f93ae06bfb87b5`。

## 3. 审计问题与核验清单

请只读审计固定提交 `8974016f0ba7dfb34013c278111a717caef497ac` 中的 `tools/neutral_experiment_env/`，至少覆盖：

1. **哈希与基线**：核对上列全部文件哈希、`meta.json` 内记录的 artifact 哈希与 `batch_manifest.json` 一致性；确认 N071 ERRATA/RESULT 与 N071 审计结论一致且未改变科学裁定。
2. **代码与参数安全**：逐行审查 `neutral_runner.py`/`run_batch.py`：
   - 中性临时工作目录、随机输入名、HOME/config 隔离、最小环境白名单；
   - CLI 参数是否确实禁用项目/用户设置、CLAUDE.md、记忆、插件、hooks、MCP、slash commands，并只保留 restricted Read；
   - 提示模板占位符替换、源仓库路径/API key/禁泄漏词扫描、fail-closed 条件、超时/异常清理；
   - 相对/绝对/`..`/symlink/路径解析边界、并发或异常时是否可能泄漏或写出目录外；
   - 是否有自检可被绕过、遗漏的泄漏渠道或无意义检查。
3. **实际可复跑性**：
   - 离线运行 `python3 -B -m unittest discover -s tools/neutral_experiment_env -p 'test_*.py' -v`（预期 6 项；请记录实际结果）；
   - 核对 `preflight/single/run` 与 `preflight/batch` 原始归档（含 transcript/stream/stderr/prompt/meta）是否可离线复算；对 **subject 可见产物**（`prompt.txt`/`system_prompt.txt`/`stdout.stream.jsonl`/`stderr.txt`/`transcript.session.jsonl` 与 `input.bin`）检查是否存在源仓库路径、N070/N071 标识、原始 arm/路径标签、API key 或不应含的上下文；`batch_manifest.json` 是实验者映射元数据（按设计包含 arm 映射、设计/输入路径），不在 subject 可见目录且不得被误当作主体上下文，但需核对其位置与内容边界；
   - 可选：在 `/tmp` 用环境自身做一次仅含中性 probe（如“reply OK”）的单次运行；如测试越界 Read，请注意环境会把越界尝试记为失败（这是设计行为），只确认错误信息不泄露源仓库路径。不得运行结果消费/项目相关实验。
4. **结构性保证与边界**：
   - 批量随机化/顺序平衡、seed/顺序/映射记录、run 目录与 subject 输入不透明；
   - 是否对称处理所有 arm；是否明确把安慰剂结构等价、提示语义中性和重复次数留给未来预注册/独立审查，而没有越权声称；
   - 文档是否明确不构成 OS/容器隔离、I2、E6b、科学结论、运行授权或网络回流；是否有过度声明或遗漏限制。
5. **审计裁定**：给出工程/治理 `PASS | PARTIAL | FAIL`（可附限定范围）及发现（BLOCKER/MAJOR/MINOR/NOTE），每项含证据、复现命令/结果、影响及修复建议；若 `PARTIAL/FAIL`，列出必须修订项与重新审计触发，不自行修改环境。结论仅为环境审计，不裁定 N072 科学假设、不批准 N070/N071 回流。

## 4. 结果文件要求

`handoffs/20261226-neutral-experiment-env-audit-result.md` 须包含：

- 所用固定源提交、实际读取文件与哈希；声明独立性范围（非外部人类、未参与构造）；
- 实际运行命令/输出摘要、未运行/未验证事项；
- 工程/治理裁定、分级发现、证据、修复建议；
- 明确边界：未改源环境/未启动实验/未审批网络回流；
- 结论的复评/重审条件。

执行窗口不修改本任务文件或 `handoffs/README.md`；构造窗口后续读取结果并追加消费记录。

## 消费记录（仅构造窗口追加，2026-12-27）

- 读取审计结果：`46ae329b5f871391d1c3aca35766e961606b3585:handoffs/20261226-neutral-experiment-env-audit-result.md#sha256:55a6a20bdcac6439bf066c1321e5d5fe91269a49cee748dec9b31d23e20ade7d`（初次写入 `e65f150b9c6e85606954edf12f3906340f078dfa`，文书整理 `46ae329b5f871391d1c3aca35766e961606b3585`）。
- 实际读取/复算范围：完整读取审计结果与固定源 `8974016f0ba7dfb34013c278111a717caef497ac` 的代码/预检/发现；构造窗口本地实际运行 14 项单测通过（不是独立复核）。
- 消费/验收裁定：独立审计工程/治理 `PARTIAL`（不签发环境 PASS），接受 MAJOR-1/MAJOR-2/MINOR-1/MINOR-2 与“未执行测试”的审查边界；不将本结果当 PASS。
- 处置：按发现修订为 v2 于 `eabf6f6df921648808311ca94cc50d86b20258f0`（`tools/neutral_experiment_env/`，见 `REVISION.md`）；保留 v1 `preflight/` 与旧审计不改写；不启动 N072、不回流 N070/N071。
- 下一步：另立重新审计任务 `handoffs/20261227-neutral-experiment-env-reaudit.md`；v2 待独立重新审计，通过前不验收。
