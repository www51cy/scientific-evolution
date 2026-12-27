# 任务：中性隔离实验执行环境 v2.1 重新独立审计（MAJOR-3 修复后）

## 1. 任务身份与角色

- 任务类型：对 MAJOR-3 修复版本进行独立只读审计；不是 N072 实验，不执行结果消费实验，不做正式网络/地图回流。
- 执行角色：独立复核者（独立上下文 AI 审计窗口；未参与 v2.1 设计/修订/预检；非外部人类审计）。不得由构造者自我复核或代签。
- 写回目标：直接 `main`，唯一写回文件 `handoffs/20261227-neutral-experiment-env-reaudit-2-result.md`；不得修改源任务、环境代码/文档/预检（含旧 `preflight/` 与 `preflight_v2/`）、旧审计/旧任务、节点、规范、网络、PROJECT_MAP 或其他历史。测试只在 `/tmp` 临时目录进行并自行清理。
- 触发与边界：上轮独立重新审计（`167b611...`）判定 v2 工程/治理 `PARTIAL`，发现 MAJOR-3：CLI 版本不受支持时未在 subject `-p` 启动前拒绝；构造窗口已在 v2.1 修复并新增负向测试。本任务仅重新审计该固定版本及剩余核验边界；通过前不启动 N072、不回流 N070/N071，通过也不自动授权启动 N072。

## 2. 被审计固定版本与旧对照

- **v2.1 固定源提交**：`99e78865a72028ee1a9f3cdd8485ad9dd35119b0`（full commit）。
- 逐文件完整引用：
  - `99e78865a72028ee1a9f3cdd8485ad9dd35119b0:tools/neutral_experiment_env/README.md#sha256:09e4892154f8368a5cef33adff702346d27bd09e0abae2b640d101860a912581`
  - `99e78865a72028ee1a9f3cdd8485ad9dd35119b0:tools/neutral_experiment_env/REVISION.md#sha256:d480c9a7825fcd3d8e244c9eba9eae0a2ba162d15d616486505b7da582a06aee`
  - `99e78865a72028ee1a9f3cdd8485ad9dd35119b0:tools/neutral_experiment_env/neutral_runner.py#sha256:5b89f3e27f1f1d8adcae23771996041696a45502957c03a6d5158248a6105562`
  - `99e78865a72028ee1a9f3cdd8485ad9dd35119b0:tools/neutral_experiment_env/run_batch.py#sha256:407a95eeca4de9e9b709c12c4429db7f08064137c02a6f2bac595827fb4f4d4b`
  - `99e78865a72028ee1a9f3cdd8485ad9dd35119b0:tools/neutral_experiment_env/system_prompt.txt#sha256:c89fc7837365e91a119be006e8a854128e93b81b311ced367094ad283499c1b1`
  - `99e78865a72028ee1a9f3cdd8485ad9dd35119b0:tools/neutral_experiment_env/test_neutral_env.py#sha256:67051500179e48c97766c18c1aacaecff225f64908f3452e275f1c77c4cebc72`
  - 既有 v2 预检（由 `eabf6f6...` 生成，文件保留于新提交但未改写）：
    - `99e78865a72028ee1a9f3cdd8485ad9dd35119b0:tools/neutral_experiment_env/preflight_v2/single/run/meta.json#sha256:d51adab8a3c685142fb7240f88a41217369e459d14905aa31f8d460e42d1e4ff`
    - `99e78865a72028ee1a9f3cdd8485ad9dd35119b0:tools/neutral_experiment_env/preflight_v2/rejected/run/meta.json#sha256:6b3ad6255968432b77663738131f51ad2feb0661717dac0bfeaca7901efd9766`
    - `99e78865a72028ee1a9f3cdd8485ad9dd35119b0:tools/neutral_experiment_env/preflight_v2/batch/batch_manifest.json#sha256:ea5cd2c64b6a5f82c45fcfa3488a4f540cec8c2869d3ac5a68986b6ed55b200a`
- 上轮审计与任务（历史对照，不改写）：
  - 上轮审计结果：`167b611ed8d9473ac22398b40a70627373db96bb:handoffs/20261227-neutral-experiment-env-reaudit-result.md#sha256:a81626ec8a715b741d76ee54fabe961cfe49c766bc8fc40561a3cc8d19efcf3a`（工程/治理 `PARTIAL`；MAJOR-3；未动态复跑）。
  - 上轮任务：`167b611ed8d9473ac22398b40a70627373db96bb:handoffs/20261227-neutral-experiment-env-reaudit.md#sha256:4586ce936e5a0822fcbc7ea9fbc1596db7a54b458a9b67e27a42737af9176072`。
  - 上上轮结果（v2 修订依据）：`46ae329b5f871391d1c3aca35766e961606b3585:handoffs/20261226-neutral-experiment-env-audit-result.md#sha256:55a6a20bdcac6439bf066c1321e5d5fe91269a49cee748dec9b31d23e20ade7d`。
  - 旧 v1 源：`8974016f0ba7dfb34013c278111a717caef497ac`；旧 `preflight/` 为 v1 历史证据。

## 3. 本次审计重点（至少覆盖）

1. **MAJOR-3 修复核验（核心）**：
   - 审查 `neutral_runner.py` 执行顺序：是否在 `--version` 返回后、构造/启动 subject `-p` 进程前检查版本白名单；不支持版本是否立即返回 `launched=false`、`exit_code=null`、`cli_version_precheck.passed=false`、`isolation_errors` 含 `cli_version_unsupported_before_launch`，且不产生 stdout/transcript；
   - 确认支持版本分支中 `cli_version_precheck` 写入 meta，且运行后仍独立检查 init `claude_code_version` 与同一固定白名单；
   - 审查新增测试 `test_cli_version_unsupported_rejected_before_subject_launch`（期望主体 marker 不出现、静态 artifact 仅 3 个+meta）与 `test_cli_init_version_mismatch_flagged_after_run`（支持版本但 init 偏离在运行后失败）是否真正覆盖要求。
2. **固定文件/历史边界**：核对上列 6 个源文件与 3 个既有预检文件 SHA-256；确认旧 `preflight/`、`preflight_v2/`、旧审计/旧任务未被改写；提交链前后关系与 N071/PROJECT_MAP/网络状态未变。
3. **动态复跑（必须在可执行仓库副本中实际运行，不能用构造者记录代替）**：
   - `python3 -B -m unittest discover -s tools/neutral_experiment_env -p 'test_*.py' -v`（应有 16 项；逐项记录结果）；
   - 复算 `preflight_v2` 全部 artifact 的 SHA-256/字节数；核对 `preflight_v2` 是 `eabf6f6` 产出的既有证据，不把旧预检 meta 当成 v2.1 新运行证据；
   - 如环境允许，独立运行中性单次 probe 与启动前输入拒绝 probe；并可独立用 fake CLI 复跑版本拒绝（真实 CLI 固定为 2.1.353，无法直接触发不支持版本）。若无法访问仓库/CLI/模型，如实记录未运行边界，不把静态审查或构造者输出当复跑。
4. **回归确认**：静态核对 v2 的 MAJOR-1/2、MINOR-1/2 修复仍保留且未被本次修改破坏；检查文档（README/REVISION）与实际代码一致（16 项测试、版本前置检查、无过度声明），并确认文档明确非 OS 沙箱、非 I2/E6b、提示/安慰剂语义仍属未来预注册责任。
5. **裁定**：给出工程/治理 `PASS | PARTIAL | FAIL`（可限定范围）、分级发现（BLOCKER/MAJOR/MINOR/NOTE）、证据与复跑/未复跑清单、如有剩余修复项与重审触发；仅环境审计，不批准 N072 或 N070/N071 回流。

## 4. 结果文件要求

`handoffs/20261227-neutral-experiment-env-reaudit-2-result.md` 须包含：固定源提交、读取/核验文件与 SHA-256、独立性范围；实际运行命令/输出摘要与未运行边界；MAJOR-3 修复核验及回归核验；工程/治理裁定与发现；明确未改源环境、未启动 N072、未批准回流；结论可被新证据修订。构造窗口后续读取并追加消费记录；结果存在不等于验收通过。

## 消费记录（仅构造窗口追加，2026-12-27）

- 读取审计结果：`cbeaa1921f36b373f9254692bc7730bbe2341abe:handoffs/20261227-neutral-experiment-env-reaudit-2-result.md#sha256:343207d4d721e557b9719c734dc323303be84054169c9d0c9f92f6374ee73120`（工程/治理 `PARTIAL`；静态确认 MAJOR-3 修复成立、无新增代码修复要求；因独立窗口无仓库访问/未动态复跑而未升级）。
- 实际读取/执行范围：完整读取审计结果；确认无需新增环境代码修改；构造窗口在可访问 GitHub 的干净克隆（`git clone --no-checkout git@github.com:www51cy/scientific-evolution.git`，checkout `99e78865a72028ee1a9f3cdd8485ad9dd35119b0`，`git status --porcelain` 0 行）实际运行 16 项 unittest（退出码 0，完整原始输出已保存），并逐一复算 `preflight_v2` 的 6 个 meta、33 个 artifact 的 SHA-256/字节数（33/33 匹配，0 缺失/未登记），完整清单已保存。
- 动态证据固定文件：
  - `514c5948b813f4203710994d17e62bd84e038e49:handoffs/20261227-neutral-experiment-env-dynamic-verification-evidence.md#sha256:68394039cf6dd87ef3a685f78d06c48bcc0225c3dc0b5416d8d7721f09319dc7`
  - `514c5948b813f4203710994d17e62bd84e038e49:handoffs/20261227-neutral-experiment-env-dynamic-verification-unittest.txt#sha256:75f0ff1f9baff3b362de4ac84862b8712e92b99ae8596c16d10510a58425a5d2`
  - `514c5948b813f4203710994d17e62bd84e038e49:handoffs/20261227-neutral-experiment-env-dynamic-verification-hashes.json#sha256:0a9cfb60e2160c6803f72e8b2e9fdfefdc71c20a05b3cf029e698f28b5a2f46a`
- 消费/验收裁定：接受审计 `PARTIAL` 与“无新增代码修复”的判断；不把构造窗口动态执行当作独立审计 PASS；环境仍待独立窗口消费动态证据。
- 处置：不改环境代码/旧预检/旧审计；另立独立消费任务 `handoffs/20261227-neutral-experiment-env-dynamic-evidence-audit.md`；不启动 N072、不回流 N070/N071。
