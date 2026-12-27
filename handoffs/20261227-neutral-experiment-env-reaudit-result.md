# 中性隔离实验执行环境 v2 重新独立审计结果

## 1. 审计身份与固定对象

- 仓库：`www51cy/scientific-evolution`，默认分支 `main`。
- 本轮读取时远端 main HEAD：`6d5fa00282ffd042250eff0ee85002a37e4c7983`。
- v2 固定审计源：`eabf6f6df921648808311ca94cc50d86b20258f0`。
- HEAD 与 v2 源的关系：`6d5fa00` 是 `eabf6f6` 的直接后继，比较结果 ahead=1 / behind=0；新增提交只消费上一轮 PARTIAL 结果、更新 CURRENT/HANDOFF、建立本任务及索引，没有改动 v2 环境代码。
- 角色边界：本窗口未参与 v2 代码设计/修订或预检构造；这是独立上下文 AI 的工程/治理审计，不是外部人类安全审计。
- 任务依据：`handoffs/20261227-neutral-experiment-env-reaudit.md`，写回唯一目标为本文件。

## 2. 固定文件 SHA-256 核验

以下均在固定源提交 `eabf6f6df921648808311ca94cc50d86b20258f0` 读取文件内容，并独立计算 SHA-256；全部与任务文件登记值一致：

| 文件 | SHA-256 | 结果 |
|---|---|---|
| `tools/neutral_experiment_env/README.md` | `d4f818eead52790e59183319d3856c7ba6744fe99f1881290529ce4b4ecb9386` | MATCH |
| `tools/neutral_experiment_env/REVISION.md` | `12f092fae7d6252196f87d28b0f24f20737f12ee5d856c8acf095b6d8b1f5fe9` | MATCH |
| `tools/neutral_experiment_env/neutral_runner.py` | `6533e711ee748e90a4511c09bf4aa168e41cb0f8537131eb9273dad13f8e6b17` | MATCH |
| `tools/neutral_experiment_env/run_batch.py` | `407a95eeca4de9e9b709c12c4429db7f08064137c02a6f2bac595827fb4f4d4b` | MATCH |
| `tools/neutral_experiment_env/system_prompt.txt` | `c89fc7837365e91a119be006e8a854128e93b81b311ced367094ad283499c1b1` | MATCH |
| `tools/neutral_experiment_env/test_neutral_env.py` | `79ad6add80e3828d9bf96e0f82898d7dd8f033a2fc1f5991e39029ecbf2d96be` | MATCH |
| `preflight_v2/single/run/meta.json` | `d51adab8a3c685142fb7240f88a41217369e459d14905aa31f8d460e42d1e4ff` | MATCH |
| `preflight_v2/rejected/run/meta.json` | `6b3ad6255968432b77663738131f51ad2feb0661717dac0bfeaca7901efd9766` | MATCH |
| `preflight_v2/batch/batch_manifest.json` | `ea5cd2c64b6a5f82c45fcfa3488a4f540cec8c2869d3ac5a68986b6ed55b200a` | MATCH |

本次可直接核对到的 v2 预检记录显示：单次 probe 的请求/init/stream/transcript/API 模型均为 `deepseek-v4.1-flash`，provider route 为 `customEndpoint`，fallback 为空；拒绝 probe 因输入命中 `arm_label:leak_label_probe` 而记录 `launched=false`、`ok=false`、`exit_code=null`，且只列出 input/prompt/system/meta 静态归档；批次 manifest 为 2 臂 × 2 repeats、4/4 成功，两个臂的位置计数均为 [1,1]，跨 run 模型/provider 一致。

**证据边界：**本轮未完成对所有 v2 预检 artifact 文件逐一下载后的 SHA-256/字节数复算；上表只确认任务登记的九个固定文件哈希。预检 meta/manifest 中的 artifact 哈希与字节数仍需在可执行的仓库副本中完整复算，不把构造者生成的 `ok=true` 作为独立复跑。

## 3. 对上一轮发现的复核

### MAJOR-1：启动前输入/提示扫描

**代码审查：修复成立（限静态审查）。**

`neutral_runner.py` 在启动 CLI 前读取输入字节并对输入、渲染 prompt、system prompt 执行字节精确扫描，扫描项包括 repo root、API key、输入源路径/解析路径/文件名/stem、arm labels 和 forbidden tokens。命中时进入拒绝分支，记录 `launched=false`、`ok=false`、`exit_code=null`，不创建 stdout/transcript；输入副本也加入运行后 subject-visible 扫描。

`allowed_input_tokens` 与身份/臂标签/forbidden 分离，只作显式语义内容声明，不关闭扫描；runner 层还检查它与身份值的重叠。批量层将每个 arm label 传入单次 runner。

预检拒绝样本与该行为一致。相关负向单测覆盖 arm label、源身份/repo 路径拒绝及 CLI marker 不出现。尚未由本窗口实际执行这些测试。

### MAJOR-2：模型/供应路由 fail-closed

**代码审查：核心修复成立（限静态审查）。**

单次执行要求显式非空 allowed_models/allowed_providers，且请求模型必须属于 allowed_models；执行后检查 init model、stream assistant、transcript assistant、API request model、唯一 provider route、allowed provider 和 fallback 事件。批量层再次检查跨 run 模型与路由一致、匹配请求/允许值且无 fallback；run_once 任一失败会使 batch 的 all_runs_ok 失败。

v2 单次预检中三层模型记录和 provider route 与请求值一致，fallback 为空；批量 manifest 同样记录跨 run 一致。相关假 CLI 负向测试覆盖模型偏差、provider 偏差、fallback 和跨臂模型不一致。尚未由本窗口实际执行。

### MINOR-1：位置平衡

**代码审查：修复成立（限算法/静态审查）。**

`build_schedule` 对每个包含 n_arms 个 repeat 的 cycle 随机排列 arm symbol，再生成 n×n Latin-square 轮换；每个 repeat block 各臂恰一次，每个 cycle 每臂在每个 position 恰一次。repeats 非 arm 数整数倍会拒绝。manifest 记录 cycles、position_counts、position_balance_exact 和每个 run 的 position/order_index。固定 seed 决定调度排列；run_id 仍随机，不影响 arm/position 排程。

2 臂 × 2 repeats 预检的每臂 position_counts=[1,1]，与算法预期一致。尚未由本窗口运行可复现性测试。

### MINOR-2：CLI 上下文自检

**代码审查：大部分修复成立，但发现一项新的 fail-closed 时序缺陷。**

版本、tools、MCP、slash/terminal slash、skills、plugins 内置白名单、agents 内置白名单、additional_directories、cwd/original_cwd、apiKeySource、hook events 均有断言。README 明确说明这些是 CLI 可观察元数据与固定版本行为，不是 OS/container 安全边界；也明确列出非 OS 沙箱、非 I2/E6b、非科学结论及语义等价由未来预注册负责的边界。

**新发现 MAJOR-3：CLI 版本不匹配时未在主体启动前拒绝。**

证据路径：`neutral_runner.py` 的执行顺序为：
1. 创建 workspace/HOME/config；
2. 调用 `_claude_version(cli_bin, env, ws)` 获取版本；
3. 不论版本是否在 `SUPPORTED_CLI_VERSIONS`，均继续构造 argv 并 `subprocess.Popen(claude -p ...)` 启动研究主体；
4. 等主体结束并解析 stdout/transcript 后，才计算 `cli_version_ok` 并将 `cli_version_supported` 纳入 checks。

因此，不支持版本仍可能先读取输入、执行主体操作，之后才被判 `ok=false`。这不是严格的启动前 fail-closed；若新版本改变 `--restricted`、工具或配置语义，事后标失败不能撤销已经发生的暴露。测试假 CLI 固定返回 2.1.353，没有覆盖“版本不匹配时主体 marker 必须不出现”的负向测试。

**要求修复：**在正式 `-p` 主体进程启动前，将 CLI version 与 init 版本策略分离：至少在 `--version` 结果不属于固定白名单时立即拒绝，不执行 subject process；再在运行后核对 init version 与同一固定值。补充 fake CLI 不支持版本测试，断言只有 `--version` 被调用、主体 marker 不存在、归档标明 `launched=false`/失败。修复后重新固定提交并独立复审。

## 4. 实际运行与未运行边界

- 已尝试在本窗口克隆固定仓库副本：`git clone --no-checkout --filter=blob:none https://github.com/www51cy/scientific-evolution.git /tmp/scientific-evolution-audit`。
- 结果：失败，当前执行环境无法解析 `github.com`（`Could not resolve host: github.com`）。
- 因无本地固定仓库副本，本窗口**没有**运行任务要求的 `python3 -B -m unittest discover -s tools/neutral_experiment_env -p 'test_*.py' -v`；没有声称 14 项测试通过。
- 本窗口没有可调用的 Claude CLI/API 环境，未独立重跑中性 probe 或拒绝 probe。
- 没有完成所有 preflight_v2 artifact 的独立 SHA/字节数复算。
- 已通过 GitHub 远端读取固定提交文件、任务文件、README/REVISION/runner/batch/test 与预检记录进行静态审查；静态审查不等于动态测试或 CLI 安全验证。

## 5. 裁定

**工程/治理：PARTIAL，不签发环境 PASS。**

| 项目 | 本轮判断 |
|---|---|
| MAJOR-1 输入启动前扫描 | 静态修复成立；动态复跑未完成 |
| MAJOR-2 模型/路由 fail-closed | 静态修复成立；动态复跑未完成 |
| MINOR-1 拉丁方位置平衡 | 静态修复成立；动态复跑未完成 |
| MINOR-2 CLI 上下文断言 | 静态修复大体成立；动态复跑未完成 |
| MAJOR-3 CLI 版本启动前拒绝 | 新发现，未修复 |
| 14 项离线测试 | 本窗口未运行 |
| v2 preflight artifacts | meta/manifest内容可读；未逐一独立复算全部 artifact 哈希/字节数 |
| OS/container 隔离 | 不提供；文档已披露限制 |

## 6. 范围与状态保护

- 本轮只审计 v2 固定源及其远端任务；没有修改 v2 环境源代码、文档、预检、N071 记录、规范、BASELINE、正式网络或 PROJECT_MAP。
- 没有启动 N072，没有执行新的结果消费实验。
- 不批准 N070/N071 正式网络或 PROJECT_MAP 回流。
- N071 继续保持工程/治理 PARTIAL、科学/经验 INCONCLUSIVE；E6b partial、I2 未执行、MW-001 RECORDED、GAP-01 未开始。
- 预检只是环境 probe，不是科学结果；本裁定不证明 E6b/I2、无前史自主或科学演化闭环。

## 7. 下一步科研经理裁决与距总目标

**下一步：**先修复 MAJOR-3：不支持 CLI 版本必须在 subject process 启动前拒绝，并补充负向单测。随后在可访问 GitHub 的干净仓库副本中独立运行 14 项测试，逐一复算全部 preflight_v2 artifact 哈希/字节数，并在允许条件下独立执行中性 probe 与启动前拒绝 probe；再由新的独立窗口审计修订后的固定提交。上述验收前不启动 N072、不回流 N070/N071。

**距总目标：**执行环境已经从 v1 的两个 MAJOR/两个 MINOR 修复到可静态支持四项修复的 v2 原型，但仍存在版本控制未能在主体启动前 fail-closed 的新缺口，且缺少本窗口动态复跑。当前仅推进了科研推演网络的实验可信度基础设施；科研成果可重复、可归因地改变后继研究、正式回流并被机器能力继承仍未证明，真实科研推演闭环尚未成立。
