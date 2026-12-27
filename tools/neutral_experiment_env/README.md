# 中性隔离可审计实验执行环境 v2.1（基础设施；待重新独立审计）

> **对象契约**：类型=实验执行基础设施代码/文档（非科学节点、非结论、非运行授权）；初衷=修复 2026-12-27 两轮独立审计（工程/治理 `PARTIAL`）指出的 MAJOR-1（输入字节启动前盲化扫描缺失）、MAJOR-2（实际模型/供应路由偏差未 fail-closed）、MINOR-1（位置平衡）、MINOR-2（CLI 上下文自检）及 MAJOR-3（不支持 CLI 版本未在 subject 启动前拒绝），继续保持中性、隔离、可审计与证据归档；职责=为未来新预注册实验提供单次与平衡随机批量运行、启动前输入扫描、显式模型/路由约束、上下文元数据断言、受限 Read 与完整归档；边界=不启动 N072、不定义 N072 假设/安慰剂内容/判据、不运行结果消费实验、不做正式网络/PROJECT_MAP 回流、不证明 E6b/I2/无前史自主，不替代独立审计。

## 1. 状态与来源

- 来源裁决：v2 修订来自 `46ae329b5f871391d1c3aca35766e961606b3585:handoffs/20261226-neutral-experiment-env-audit-result.md#sha256:55a6a20bdcac6439bf066c1321e5d5fe91269a49cee748dec9b31d23e20ade7d`（第一轮独立审计 `PARTIAL`）；第二轮重新审计 `167b611ed8d9473ac22398b40a70627373db96bb:handoffs/20261227-neutral-experiment-env-reaudit-result.md#sha256:a81626ec8a715b741d76ee54fabe961cfe49c766bc8fc40561a3cc8d19efcf3a` 判 v2 工程/治理 `PARTIAL`，发现 MAJOR-3（不支持 CLI 版本未在主体启动前拒绝）并要求修复后重新独立审计。
- 被审计上一版固定源提交：`8974016f0ba7dfb34013c278111a717caef497ac`（v1；其原始 `preflight/` 目录保留为历史证据，不再代表当前代码）。
- 当前状态：**v2.1 修订完成（修复 MAJOR-3），待独立重新审计**；未获独立审计通过前不构成环境 `PASS`、不启动 N072、不回流 N070/N071、不把本地/构造者测试当作独立审计结果。
- 修订记录与旧/新对照：见 [REVISION.md](REVISION.md)。

## 2. v2 修订要点（对照审计发现）

1. **MAJOR-1 启动前输入扫描**：在创建/启动 CLI 之前，对输入字节、渲染后的用户提示、系统提示执行逐字字节扫描：源仓库绝对路径、API key、源输入原始路径/解析路径/文件名/stem、所有 arm 标签、显式 `forbidden_tokens`。命中即**不启动 CLI**，写归档（仅 `input.bin`/`prompt.txt`/`system_prompt.txt`/`meta.json`）并令 `ok=false`。输入字节也纳入运行后 subject-visible 泄漏扫描。`allowed_input_tokens` 是显式、预注册的语义内容 allowlist：与身份/禁止词分离、不得精确等于身份/臂标签/禁止词，不覆盖任何身份扫描，也不能关闭扫描。
2. **MAJOR-2 模型/路由 fail-closed**：单次 runner 要求显式 `allowed_models`（必须含请求模型）和 `allowed_providers`；校验 init 报告模型、stream assistant 模型、transcript assistant 模型、session `api-request` 参数模型、请求模型完全一致且唯一；要求恰好一个 provider 路由且在允许列表；任何 `model_fallback` 事件即失败。批量层再检查所有 run 的 assistant 模型集合和 provider 路由集合一致、匹配请求模型/允许列表、无 fallback；任何缺失/变化/偏差令批次 `ok=false`。
3. **MINOR-1 位置平衡**：`run_batch.py` 按 `n_arms` 个 repeat 为一 cycle 生成随机化的拉丁方排列（每 block 每臂一次，且每 cycle 每臂在每个执行位置恰出现一次）；`repeats` 必须为 arm 数的整数倍（否则设计拒绝）。`batch_manifest.json` 保存 `cycles`、`position_counts`、`position_balance_exact` 及每个 run 的 `position`/`order_index`。
4. **MINOR-2 CLI 上下文断言**：固定并检查受测 CLI 版本 `2.1.353`；断言 init 的 `tools == ["Read"]`、`mcp_servers == []`、`slash_commands == []`、`terminal_slash_commands` 为空、`skills == []`、`plugins` 全部为允许的内置项（`builtin` path + `*@builtin` source）、`agents` 全部为允许的内置 agents、`additional_directories == []`、`cwd` 与 `original_cwd` 都等于中性工作目录、`apiKeySource == ANTHROPIC_API_KEY`；并断言 stream/transcript 中无 hook 事件。允许的内置 plugins/agents 列表见代码常量与 `REVISION.md`；版本/列表变化须重新审计并更新固定值。
5. **MAJOR-3 版本启动前闸门**：在运行 `--version` 后、构造/启动 subject `-p` 进程前校验版本是否在固定白名单 `2.1.353`；不匹配则 `launched=false`、`ok=false`、`exit_code=null`，仅归档静态输入/prompt/system/meta，不启动主体；运行后再单独核对 init `claude_code_version` 与同一固定白名单。
6. **负向/补强测试**：16 项离线单测（假 CLI）覆盖上述所有拒绝路径，并新增“不支持 CLI 版本仅调用 `--version`、主体 marker 不出现”与“init 版本偏离在运行后失败”两项。

## 3. 环境契约（v2）

### 3.1 中性性与隔离

每次研究主体运行（`neutral_runner.py`）：

1. 通过启动前扫描后才创建三个独立随机 16 位十六进制目录（工作目录、临时 HOME、临时 `CLAUDE_CONFIG_DIR`），位于 `--tmp-root` 且不得在源仓库内；无项目前缀/语义标签。
2. 输入字节复制到工作目录的随机文件名 `item-<16位十六进制>`（无扩展名、无语义）；工作目录仅含该文件；结束后断言无额外文件/目录/symlink。
3. 用户提示模板必须含 `{{INPUT_FILE}}`，只替换为该随机相对文件名；模板/渲染提示/系统提示不得包含源仓库路径或身份泄漏词；建议明确指示使用该相对文件名读取。
4. 最小环境变量白名单：`PATH=/usr/local/bin:/usr/bin:/bin`、`HOME`、`CLAUDE_CONFIG_DIR`、`NO_COLOR`、`ANTHROPIC_API_KEY`、可选 `ANTHROPIC_BASE_URL` 及关闭非必要网络/更新/钥匙串/MDM 的标志；不继承项目/会话/子代理变量；API key 不写入证据（运行后扫描确认）。
5. CLI：`claude -p --bare --strict-mcp-config --setting-sources "" --restricted --tools Read --permission-mode dontAsk --disable-slash-commands --model <model> --output-format stream-json --verbose --system-prompt <neutral system prompt> <rendered prompt>`；stdin `/dev/null`；隔离 HOME/config；中性 cwd 非 git 仓库。

### 3.2 启动前扫描与语义 allowlist

- **固定身份/禁止泄漏词（不可被 allowlist 覆盖）**：源仓库解析绝对路径、API key 值、输入原始路径与解析路径、输入文件名、输入 stem、所有 arm 标签、显式 `forbidden_tokens`。
- 启动前扫描三类对象：输入字节（`input_sha256` 对应字节）、渲染后的 `prompt.txt`、`system_prompt.txt`。任一命中即拒绝启动（`launched=false`），记录命中的类别/标签键（不记录 API key/源路径值），仍写入归档 `input.bin`/`prompt.txt`/`system_prompt.txt`/`meta.json` 供审计；不创建 CLI 进程。
- **语义内容 allowlist**：`allowed_input_tokens`（设计/CLI 显式列表）与身份/臂标签/禁止词分离；不得与 `forbidden_tokens`/arm 标签或身份值精确重合（否则配置错误、运行前拒绝）；仅作为预注册的显式语义内容声明记录在 `input_scan`/`batch_manifest`，不关闭或豁免任何身份/禁止词扫描。
- 注意：因为源路径/文件名/stem 也属于硬扫描词，未来输入文件应使用不与输入正文/提示词重合的中性文件名（例如随机 `sample-<hex>.dat`），否则会在启动前被拒绝。扫描为 UTF-8 字节精确子串匹配（区分大小写）。

### 3.3 模型/供应路由约束

- 单次调用必须显式给出 `--allowed-model`（可重复）与 `--allowed-provider`（可重复），且 `--model` 必须在 allowed 列表中；无默认宽松模型。
- 运行后必须满足：stream assistant 模型集合、transcript assistant 模型集合、session `api-request.params.model` 集合均唯一且等于请求模型；init 报告模型等于请求模型；全部在 allowed 列表；provider 路由集合唯一（`api-request-route`）且在 allowed；stream/transcript 无 `model_fallback` 事件。缺失任意元数据、多模型、模型偏差、provider 偏差或 fallback 均 fail-closed。
- 批量设计要求 `model` 属于 `allowed_models`，`allowed_providers` 非空；批处理再对整个批次执行跨 run 模型/路由一致性与 fallback 检查。若实验本身比较模型或供应路由，必须按显式分层分别运行不同批次，不得混入同一对照批次。
- 预检 v2 使用完整实际模型 ID `deepseek-v4.1-flash`（当前 customEndpoint 路由），预检中 init/assistant/api 三层一致且无 fallback；历史 v1 的 `sonnet` 路由偏差记录保留在旧 `preflight/`，作为被修复缺陷的证据。
- **启动前版本闸门**：先以隔离 env 调用 `cli --version`，只有解析出的版本在 `SUPPORTED_CLI_VERSIONS` 内才允许构造/启动 subject 进程；不支持版本直接拒绝，写入 `cli_version_precheck` 与 `isolation_errors=["cli_version_unsupported_before_launch"]`，不产生 stdout/transcript。运行后继续核对 init 版本与同一固定白名单。

### 3.4 归档产物

每次运行输出目录（运行 `run_id` 随机）包含：

- `prompt.txt`：渲染后的逐字用户提示；
- `system_prompt.txt`：逐字系统提示；
- `input.bin`：输入字节原样；
- `stdout.stream.jsonl`、`stderr.txt`：CLI 原始 stream/stderr；
- `transcript.session.jsonl`：隔离 config 中的完整会话 transcript（恰好一个会话文件且非空可解析才通过）；
- `meta.json`：`schema=neutral-isolated-run-v2`、`launched`、时间/耗时/退出码/超时、CLI 版本与 `cli_version_precheck`（--version 观察值/解析值/允许版本/是否通过）、模型约束与三层观察模型（requested/init/stream/transcript/api/providers/fallbacks）、启动前 `input_scan`（passed/hits/allowlist/forbidden/hard categories）、`init_event` 上下文元数据、tool_uses、session transcript 行数、hook events、`isolation_checks`、`isolation_errors`、`leak_scan`、workspace 随机名/中性输入名、环境变量名列表（值不含）、endpoint SHA-256（不含 URL/key）、命令 argv（prompt 占位）、模板/系统/输入 SHA-256、全部归档 artifact SHA-256/字节数。启动前拒绝的 meta 只含静态输入与扫描结果，`launched=false`、`exit_code=null`。

批量输出根目录 `batch_manifest.json`：设计路径/SHA、模型与 allowed 约束、prompt/system 提示 SHA、repeats、seed、拉丁方策略/cycles/position_counts/position_balance_exact、arms（标签/输入路径/输入 SHA）、forbidden/allowed 语义 tokens、按顺序 runs（order/repeat/position/run_id/arm/input_sha/artifact_dir/launched/ok/errors/exit_code/observed_model/input_scan 摘要）、`batch_checks`、`batch_model_checks`、`batch_errors`、成功/总数。manifest 位于输出根、不在 subject 工作目录；它按设计包含 arm 映射与实验者路径。

### 3.5 Fail-closed 检查

任一不满足即 `ok=false`（批量再有 `batch_checks`）：

- 启动前扫描通过且启动前 CLI 版本白名单通过；工作目录位于 tmp root 且不在源仓库；init cwd/original_cwd 均等于中性工作目录；
- 工具仅 `Read`、MCP 空、slash/terminal slash 空、skills 空、plugins 仅允许内置、agents 仅允许内置、additional_directories 空、apiKeySource 为 `ANTHROPIC_API_KEY`、init CLI 版本与启动前预检同属受支持固定版本；
- 所有 tool_use 名 `Read` 且解析后位于工作目录内（相对/绝对/`..`/symlink 最终解析均检查）；工作目录无额外文件；
- 单一 init/result 事件；stdout/transcript 可解析；transcript 捕获且非空；无 hook 事件；
- 模型/路由约束全部通过；无 fallback；
- 进程退出 0 且未超时；
- subject 可见产物（含 `input.bin`、prompt/system、stdout、stderr、transcript）不含 API key、源仓库路径、源输入路径/文件名/stem、arm 标签、禁止词；
- 任何异常/超时清理临时目录（finally）。

## 4. 使用方式

单次（所有模型/路由参数必填）：

```bash
python3 -B tools/neutral_experiment_env/neutral_runner.py \
  --input <opaque-source-file> --prompt-file <template-with-{{INPUT_FILE}}> \
  --out-dir <new-empty-dir> --model <full-requested-model-id> \
  --allowed-model <full-requested-model-id> --allowed-provider <provider> \
  [--system-prompt-file <file>] [--forbidden-token <token>]... \
  [--allowed-input-token <semantic-token>]... [--arm-label <label>]...
```

批量设计 JSON（路径相对设计文件；`repeats` 必须为 arm 数倍数）：

```json
{
  "model": "deepseek-v4.1-flash",
  "allowed_models": ["deepseek-v4.1-flash"],
  "allowed_providers": ["customEndpoint"],
  "prompt_template_file": "prompt_template.txt",
  "system_prompt_file": "system_prompt.txt",
  "repeats": 4,
  "seed": "optional-recorded-seed",
  "timeout_s": 600,
  "forbidden_tokens": ["optional-leak-token"],
  "allowed_input_tokens": ["optional-semantic-content-token"],
  "arms": [
    {"label": "treatment_arm", "input": "inputs/sample-a1b2c3d4.dat"},
    {"label": "placebo_arm", "input": "inputs/sample-b5c6d7e8.dat"}
  ]
}
```

```bash
python3 -B tools/neutral_experiment_env/run_batch.py \
  --design <design.json> --out-dir <new-empty-dir>
```

## 5. 组件与预检证据

- `neutral_runner.py`：v2 单次执行/启动前扫描/模型与上下文自检/归档；
- `run_batch.py`：v2 设计校验、拉丁方位置平衡随机化、跨 run 模型/路由一致性、输入扫描汇总与 manifest；
- `system_prompt.txt`：默认中性系统提示；
- `test_neutral_env.py`：16 项离线假 CLI 单测；
- `preflight_v2/`：**v2 环境冒烟证据（不是科学实验）**：
  - `single/run/meta.json`：`ok=true`、`launched=true`；请求/init/stream/transcript/api 模型均为 `deepseek-v4.1-flash`，provider `customEndpoint`，无 fallback；所有上下文检查为真；input_scan passed，allowed_input_tokens `["neutral"]`；
  - `rejected/run/meta.json`：输入含 `leak_label_probe` 且 `--arm-label leak_label_probe`；`ok=false`、`launched=false`、命令退出 2；input_hits `["arm_label:leak_label_probe"]`；仅保存 `input.bin`/`prompt.txt`/`system_prompt.txt`/`meta.json`，无 stdout/transcript；
  - `batch/`：2 假臂 × 2 repeats = 4 runs；`ok=true`、4/4 成功；`position_counts` 每臂 `[1,1]`、`position_balance_exact=true`；所有 run 实际模型 `deepseek-v4.1-flash`、provider `customEndpoint`、无 fallback；run 目录仅随机 ID、prompt 不含 arm 标签；seed `preflight-v2-seed` 记录、顺序可复现（随机 ID 仍为随机）；
  - 原始 prompt/system/input/stdout/stderr/transcript/meta 与哈希均在 `preflight_v2/` 固定文件内，可复算。
- `preflight/`：**v1 历史证据**（`8974016...` 代码产生）；保留用于追溯审计发现的请求模型 `sonnet`→实际 `deepseek-v4.1-flash` 偏差与旧自检缺口；不代表 v2 行为。

离线测试（构造者本地已跑 16 项通过；独立审计仍须在固定仓库副本实际执行）：

```bash
python3 -B -m unittest discover -s tools/neutral_experiment_env -p 'test_*.py' -v
```

## 6. 已知限制与非保证

1. **非 OS/容器安全边界**：依赖当前固定 CLI 版本 `2.1.353` 的 `--restricted`/`--tools Read` 行为与最小环境；无独立用户/容器/网络命名空间/防火墙，不抵御恶意 CLI、内核级绕过或宿主机入侵。版本或内置列表变化即 fail-closed，须重新审计与更新固定值。
2. **CLI 上下文可观察边界**：slash/skills/plugins/agents/additional_directories/工具/MCP/apiKeySource/cwd 来自 init 元数据断言；hook 依据无 hook 事件；CLAUDE.md/插件内部实现等无法仅由元数据完全证明，标为“依赖 CLI 行为与固定版本”，不是 runner 能独立证明的事实。
3. **模型/路由约束只基于可观察字段**：验证请求、init、stream/transcript assistant、session api-request、provider 路由、fallback 一致；不证明上游服务内部权重/版本未变，也不替代未来预注册的具体模型/路由假设。
4. **非 I2/非科学结论**：只保证本地会话/路径/上下文中性隔离与证据归档；不建立 I2 无前史窗口、不证明 E6b/无前史自主/科学演化能力。
5. **提示与安慰剂语义**：环境能拒绝身份/路径/臂标签泄漏与模型路由偏差，但不能判断实验者提示是否含语义暗示，也不能证明两个 arm 输入的信息结构等价；这些必须由 N072 预注册与独立审查负责。
6. **扫描精度**：启动前/运行后扫描为字节精确子串匹配（区分大小写）；名字很短的源文件/标签可能造成误报式拒绝（fail-closed）。无需把源文件名放入正文；允许的语义内容用显式 `allowed_input_tokens` 声明，不得用它绕过身份禁止词。
7. **自检非独立审计**：代码、本地 16 项测试与预检均由构造者产生，可能仍有遗漏；必须经新的独立审计通过后才可用于 N072。
8. **非科学结果**：`preflight_v2/` 仅为环境冒烟，不是结果消费/网络回流/科学发现证据；不得写入正式网络或 PROJECT_MAP。

## 7. 重新独立审计清单

1. 锁定新完整 commit 与文件哈希；核对 `preflight_v2/` 各 meta/batch manifest 的 artifact SHA-256 与字节数（它们由 `eabf6f6...` 生成，旧记录保留；v2.1 仅新增版本启动前闸门）；确认 `preflight/` 保持 v1 未改动。
2. 在固定仓库副本实际运行 `python3 -B -m unittest discover -s tools/neutral_experiment_env -p 'test_*.py' -v`（16 项），记录输出；审阅测试是否真正覆盖 MAJOR-1/2/3、位置平衡、上下文负例与超时/路径/symlink。
3. 静态审查启动前扫描：是否在启动 CLI 前拒绝臂标签/源路径/文件名/stem/仓库路径/API key/forbidden；allowlist 是否与身份/禁止词分离且不能覆盖/关闭；源输入路径/文件名/stem 与输入字节是否确实纳入 subject-visible。
4. 审查模型/路由 fail-closed：allowed 模型/provider 必填、请求必须 allowed、init/assistant/api/route/fallback 检查；批处理跨 run 一致性；确认 `allowed_models` 非空时仍拒绝 observed 偏差。
5. 审查位置平衡：拉丁方算法、`repeats % n_arms` 强制、`position_counts` 正确性与 seed 可复现性；审查启动前 CLI 版本拒绝路径是否确实在 subject `-p` 前返回（不启动主体）。
6. 审查上下文自检：版本固定、内置 plugins/agents 白名单、slash/skills/MCP/tools/additional_dirs/cwd/apiKeySource/hook 事件；注意其可观察边界与文档限制是否诚实。
7. 实际/独立复跑中性 probe（可选；若运行，建议 `--model deepseek-v4.1-flash --allowed-model deepseek-v4.1-flash --allowed-provider customEndpoint`），核对 init/assistant/route/transcript；可复跑启动前拒绝探针（含臂标签的输入）验证不启动 CLI。
8. 检查文档是否仍过度声明（非 OS 沙箱、非 I2/E6b、非科学结果、非授权）并核对旧/新修订记录保留。
9. 输出工程/治理裁定 `PASS | PARTIAL | FAIL`、发现分级、实际复跑与未复跑清单、修复项与重新审计触发；不得自行批准 N072 或回流。

## 8. 修订与复评

- 本环境为暂定基础设施；本次 v2 修订见 [REVISION.md](REVISION.md)。任何新修订须保留旧记录、重新固定提交并由独立窗口重新审计。
- 重新审计通过前：不启动 N072、不重跑受污染结果消费实验、不做 N070/N071 正式网络/PROJECT_MAP 回流；不把本环境/测试/预检存在写成科学能力或 E6b/I2 证据。
