# 中性隔离实验执行环境 v2 修订记录

> **对象契约**：类型=基础设施修订记录；初衷=记录 2026-12-27 独立审计（工程/治理 `PARTIAL`）后的 MAJOR/MINOR 修订与保留边界；职责=列旧状态、新状态、依据、修订内容、测试/预检证据与待重新审计状态；边界=不改变 N071 裁定/网络/地图/规范，不启动 N072，不声称已通过重新审计。

## 1. 审计与旧状态

- 独立审计结果：`46ae329b5f871391d1c3aca35766e961606b3585:handoffs/20261226-neutral-experiment-env-audit-result.md#sha256:55a6a20bdcac6439bf066c1321e5d5fe91269a49cee748dec9b31d23e20ade7d`：工程/治理 `PARTIAL`（不签发环境 PASS）。
- 被审 v1 固定源提交：`8974016f0ba7dfb34013c278111a717caef497ac`（旧 README/runner/batch/test/preflight 仍保留在 git 历史与旧 `preflight/` 目录；旧审计结果不改写）。
- 旧状态问题：输入字节启动前未扫描、允许语义 allowlist 未实现且可能被用于绕过；实际模型偏离请求值或跨臂不一致不失败；批量仅 block 内随机、不保证位置平衡；CLI 自检仅 tools/mcp，未检查 slash/skills/plugins/agents/hooks/版本；独立审计窗口未执行单测。

## 2. 修订内容（旧 → 新）

| 发现 | 旧状态 | 新状态 | 依据/验证 |
|---|---|---|---|
| MAJOR-1 | 仅在运行后扫描 prompt/system/stdout/stderr/transcript；输入字节不在扫描范围；无语义 allowlist | 启动 CLI 前扫描输入字节、渲染提示、系统提示中的源仓库路径、API key、源输入路径/名/stem、arm 标签、`forbidden_tokens`；命中则不启动（`launched=false`, `ok=false`，仅归档静态证据与 meta）；`input.bin` 纳入运行后扫描；`allowed_input_tokens` 为独立显式语义列表，仅记录、不可与身份/臂标签/禁止词重合，不关闭任何扫描；`input_scan` 入 meta 与 batch manifest | `neutral_runner.py` prelaunch scan + `input_scan`；单测 `test_prelaunch_input_arm_label_rejected_without_launch`、`test_prelaunch_input_source_identity_and_repo_path_rejected`、`test_allowed_input_tokens_must_be_separate_from_identity_and_forbidden`；`preflight_v2/rejected/` 实际 `ok=false/launched=false` |
| MAJOR-2 | 记录 requested/init/assistant 三层，但无 allowed 约束；模型偏差/fallback/跨臂不一致不失败 | 单次强制 `--allowed-model`/`--allowed-provider` 且请求模型须在 allowed；检查 init/stream assistant/transcript assistant/`api-request.params.model` 全部等于请求模型且唯一、provider 路由唯一且在 allowed、无 `model_fallback` 事件；批量检查跨 run 模型/路由一致、匹配请求与允许列表、无 fallback；任何偏差/缺失 fail-closed | 单测 `test_model_and_provider_constraints_fail_closed`、`test_batch_model_consistency_helper_detects_cross_arm_mismatch`、`test_batch_integration_fails_on_cross_arm_model_mismatch`；`preflight_v2/single` 使用完整模型 ID `deepseek-v4.1-flash`，请求/init/stream/transcript/api 全一致且无 fallback；v1 `preflight/` 的 `sonnet` 偏差保留为历史证据 |
| MINOR-1 | 每 repeat block 随机洗牌各臂，无位置平衡 | 以 `n_arms` 个 repeat 为一 cycle 生成随机拉丁方：每 block 各臂一次且每 cycle 各臂在每个位置恰一次；强制 `repeats % n_arms == 0`；manifest 记录 `cycles`、`position_counts`、`position_balance_exact`、run `position` | `run_batch.py` `build_schedule`/`position_counts`；单测 `test_batch_balanced_latin_square_opaque_and_ok`、`test_batch_requires_repeats_multiple_of_arms`；`preflight_v2/batch` 每臂 `[1,1]`、`position_balance_exact=true` |
| MINOR-2 | 只检查 init `tools == ["Read"]` 与 MCP 空 | 固定受测 CLI `2.1.353`；检查版本、tools、MCP、slash_commands、terminal_slash_commands、skills、plugins（仅允许内置白名单+builtin path/source）、agents（仅允许内置白名单）、additional_directories、cwd/original_cwd、apiKeySource；扫描 stream/transcript 无 hook 事件；文档明确其可观察边界与依赖 CLI 行为 | 常量 `SUPPORTED_CLI_VERSIONS`/`ALLOWED_BUILTIN_PLUGINS`/`ALLOWED_BUILTIN_AGENTS`；单测 `test_context_metadata_rejections`；`preflight_v2/single` 全部检查通过；限制写入 README §6 |
| 测试复跑/补强 | 旧审计窗口未跑单测；旧测试 6 项 | 本地 14 项单测通过（含路径穿越/symlink/超时清理/上下文负例/模型约束/位置平衡）；独立审计窗口仍须在新固定仓库副本自行运行 | `python3 -B -m unittest discover -s tools/neutral_experiment_env -p 'test_*.py' -v` 构造者实跑：Ran 14 tests, OK |

## 3. 预检证据（v2；不是科学实验）

- 新的 `preflight_v2/`：`single/`（一次中性 probe，`ok=true`、完整模型一致、无 fallback、无泄漏命中）、`rejected/`（输入含臂标签的启动前拒绝证据，`ok=false`/`launched=false`/退出 2）、`batch/`（2 臂 × 2 repeats = 4 run，`ok=true`、4/4、位置计数 `[1,1]`、跨 run 模型一致）。
- 旧 `preflight/` 保持原样（v1 历史证据，不再作为当前代码预检）。
- 预检归档包含输入/prompt/system/stdout/stderr/transcript/meta 与内嵌 SHA-256；重新审计应独立复算与自行探针。

## 4. 保留与边界

- 旧 v1 代码/文档/测试/预检仍在 git 历史与旧 commit `8974016...` 可查；旧审计 `46ae329...` 不改写；本修订不改变 N071 `PARTIAL/INCONCLUSIVE`、不启动 N072、不做 N070/N071 正式网络/PROJECT_MAP 回流、不改变规范/基线/网络/地图。
- 已知限制（非 OS 沙箱、非 I2、模型/路由仅基于可观察字段、提示/安慰剂语义等价留给未来预注册、扫描字节精确且可能误拒）见 README §6；不把本地测试通过当作独立审计通过。
- 下一步：为 v2 新固定提交另立新一轮独立审计；通过前环境保持待审计、不得用于 N072/结果消费实验。

## 5. 第二轮独立重新审计（2026-12-27）与 MAJOR-3 修复

- 第二轮审计结果：`167b611ed8d9473ac22398b40a70627373db96bb:handoffs/20261227-neutral-experiment-env-reaudit-result.md#sha256:a81626ec8a715b741d76ee54fabe961cfe49c766bc8fc40561a3cc8d19efcf3a`（工程/治理 `PARTIAL`）：静态确认 v2 对 MAJOR-1/2、MINOR-1/2 的修订成立，但发现 **MAJOR-3**：CLI `--version` 不受支持时，runner 仍会先启动 subject `-p` 进程、事后再标失败，不是启动前 fail-closed；且该审计窗口无仓库副本/CLI，未执行当时要求的 14 项测试与预检 artifact 逐一复算（未运行边界如实保留）。
- **旧状态（被审 v2 固定源 `eabf6f6df921648808311ca94cc50d86b20258f0`）**：`_claude_version` 在 `Popen` 前调用，但仅将版本检查放在主体结束后的 `cli_version_ok`/`cli_version_supported`，不支持版本仍可能读取输入并运行主体。
- **新状态（本修订）**：在 `--version` 结果返回后、构造/启动 subject `-p` 前判断 `precheck_version_num in SUPPORTED_CLI_VERSIONS`；不匹配立即返回拒绝 meta（`launched=false`、`exit_code=null`、`cli_version_precheck.passed=false`、`isolation_errors=["cli_version_unsupported_before_launch"]`，仅静态输入/prompt/system/meta，无 stdout/transcript），并在正常运行 meta 中保留 `cli_version_precheck`；运行后仍单独断言 init `claude_code_version` 与同一固定白名单。
- **新增测试**：`test_cli_version_unsupported_rejected_before_subject_launch`（假 CLI `--version` 返回 2.1.999，断言主体 marker 不出现、无 stdout/transcript、仅 3 静态 artifact + meta）与 `test_cli_init_version_mismatch_flagged_after_run`（`--version` 支持但 init 报告 2.1.999，运行后 `cli_version_supported` 失败）；当前本地共 16 项单测通过（构造者本地运行，非独立复核）。
- **保留**：旧 v1/v2 文件、旧 `preflight/` 与 `preflight_v2/` 均不改写；旧审计不改写；v2.1 仅新增版本启动前闸门，受支持版本下的预检行为不变。N071 `PARTIAL/INCONCLUSIVE`、N070/N071 回流暂缓、不启动 N072 的边界不变。
- **待重新审计**：v2.1 新固定提交需由新的独立窗口审计；通过前环境仍不得用于 N072/结果消费实验。

