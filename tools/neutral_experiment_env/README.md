# 中性隔离可审计实验执行环境（基础设施；待独立审计）

> **对象契约**：类型=实验执行基础设施代码/文档（非科学节点、非结论、非运行授权）；初衷=按 2026-12-26 远端审计 §7，先建立中性、隔离、可审计的执行环境，修复 N071 暴露的路径/目录名与 session gitStatus 泄漏及单对无重复问题；职责=为未来新预注册实验提供独立、中性、随机化、可归档的单次/批量研究主体会话执行与自检；边界=不启动 N072、不定义 N072 假设/安慰剂内容/判据、不运行结果消费实验、不做正式网络/PROJECT_MAP 回流、不证明 E6b/I2/无前史自主，也不替代独立审计。

## 1. 来源与状态

- 来源裁决：`76918177c3a36286294592c9fd1fb3041b96425e:handoffs/20261226-n071-remote-state-audit-and-next-step.md#sha256:eb0bf6c1d6157851ba36c1b8423011a0fb0094aaed9b1bcd7907ba6c7947999d` §7：先建立并独立审计中性执行环境；通过后才能另立新节点、新预注册与新复核预算。
- 当前状态：**建设完成，待独立审计**；未获独立审计通过前不构成环境 `PASS`、不启动 N072、不回流 N070/N071。

## 2. 目的与非目标

**要解决的已发生缺陷（N071 复核）**：输入路径/文件名与目录名暴露 with/without 身份与期望；session `gitStatus` 注入 N071 相关提交；只有一对输出、无随机化/顺序平衡/多组重复；原始 transcript 与模型/环境元数据未入固定仓库。

**非目标**：不选择研究问题、不生成结果节点/安慰剂内容、不判断研究输出质量、不代替实验预注册、不把“跑完且自检通过”当作科学结论、不建立无前史隔离窗口（I2）。

## 3. 环境契约

### 3.1 中性性与隔离

每次研究主体运行（`neutral_runner.py`）：

1. 在 `--tmp-root`（默认 `/tmp`，且必须位于源仓库之外）创建三个独立随机 16 位十六进制目录：工作目录、临时 `HOME`、临时 `CLAUDE_CONFIG_DIR`；没有项目前缀/语义标签。
2. 把输入字节复制到工作目录，使用随机文件名 `item-<16位十六进制>`（无扩展名、无 with/without/result/pilot 等语义）；工作目录内仅有该文件；运行结束后检查工作目录无额外文件。
3. 渲染用户提示：模板必须含 `{{INPUT_FILE}}`，只替换为该随机相对文件名；渲染后的提示不得包含源仓库路径；模板/系统提示不得含源仓库路径，否则在运行前拒绝。
4. 使用最小环境变量白名单：`PATH=/usr/local/bin:/usr/bin:/bin`、`HOME`、`CLAUDE_CONFIG_DIR`、`NO_COLOR`、`ANTHROPIC_API_KEY`、可选 `ANTHROPIC_BASE_URL`，以及 CLI 非必要网络/更新关闭标志；不继承项目/会话/子代理变量。不得把 API key 写入任何证据文件（运行后扫描）。
5. 调用 Claude CLI：`--bare --strict-mcp-config --setting-sources "" --restricted --tools Read --permission-mode dontAsk --disable-slash-commands --model <requested> --output-format stream-json --verbose --system-prompt <neutral system prompt> <rendered user prompt>`；标准输入重定向 `/dev/null`。
   - `--bare`/空 setting sources/独立 HOME/config 阻止项目 `CLAUDE.md`、用户设置、记忆、插件、hooks、slash commands、MCP 与既有会话；
   - `--restricted` + `--tools Read` 只保留 Read 且文件工具限制在工作目录；无 Bash/WebFetch/写工具；
   - cwd 是 `/tmp/<16hex>`，不是 git 仓库，不注入项目提交历史或 gitStatus。
6. 归档原始产物（见 §3.3）并在任何自检失败时返回非零/`ok=false`。

### 3.2 批量随机化与结构对称

`run_batch.py` 接收设计 JSON（见 §4）：

- 每个 arm 在同一 repeat block 内恰好出现一次；每个 block 独立随机洗牌顺序（顺序平衡 + 随机化）；`seed` 可显式提供以便复现，否则随机生成并记录。
- 所有 arm 共享同一模型、提示模板、系统提示、工具集与隔离流程；每次运行使用独立随机 `run_id`、独立工作目录与独立 HOME/config，不共享会话。
- 运行目录与 subject 可见文件名不含 arm 标签或源文件名；`batch_manifest.json` 在输出根目录（主体不可见）记录 seed、顺序、run_id→arm 映射、输入哈希与每个 run 的自检结果。
- 自动把 arm 标签（长度≥4）、源输入路径/文件名/stem（长度≥4）和设计中的 `forbidden_tokens` 作为禁泄漏词扫描 subject 可见产物；命中即 `ok=false`。
- **安慰剂内容的结构等价由实验预注册/审查负责**：环境只能保证所有 arm 被完全对称地处理（同一文件名模式、提示模板、工具与流程）；不能证明两个输入内容在信息结构上等价。

### 3.3 归档产物与元数据

每次运行输出目录（`run_id` 随机）包含：

- `prompt.txt`：渲染后的逐字用户提示；
- `system_prompt.txt`：逐字系统提示；
- `input.bin`：输入字节原样；
- `stdout.stream.jsonl`：CLI 原始 stream-json 输出；
- `stderr.txt`：原始 stderr；
- `transcript.session.jsonl`：CLI 写入隔离 config 的完整会话 transcript（原样复制；含消息/工具调用/工具结果/模型返回；运行要求恰好一个会话文件且非空可解析）；
- `meta.json`：运行时间/耗时/退出码/CLI 版本；请求模型、init 报告模型、assistant 消息实际模型（三者分别记录，防止代理路由差异被隐去）；中性工作目录名与输入名；环境变量名（不含值）；endpoint 哈希（不含 URL/key）；命令 argv（prompt 以占位符脱敏，逐字 prompt 另存）；模板/系统提示/输入哈希；init 事件摘要；全部 tool_use 记录；transcript 行数与解析错误；全部隔离自检结果与泄漏扫描命中；每个归档文件 SHA-256/字节数。

批量运行另有输出根目录 `batch_manifest.json`：设计路径/哈希、模型、提示/系统提示哈希、repeats、seed、打乱策略、arms（标签/输入路径/输入哈希）、按执行顺序的 runs（order_index/run_id/arm/repeat/input_sha256/artifact_dir/ok/errors/exit_code/observed_model）、总成功数。

### 3.4 Fail-closed 自检（任一不满足则 `ok=false`）

- 工作目录位于 tmp root 且不在源仓库内；init `cwd` 等于中性工作目录；
- init 工具列表恰为 `["Read"]`；MCP servers 为空；
- 所有 tool_use 名为 `Read`，且 `file_path`（绝对路径或按工作目录解析的相对路径）解析后位于工作目录内；工作目录结束后只含原中性输入文件；
- 恰好一个 init 事件、一个 result 事件；stdout 与 transcript 可解析；transcript 已捕获且非空；
- 进程退出码 0 且未超时；
- subject 可见产物（`prompt.txt`/`system_prompt.txt`/`stdout.stream.jsonl`/`stderr.txt`/`transcript.session.jsonl`）不含源仓库绝对路径、API key 值、禁泄漏词；
- 任一检查失败、超时、泄漏命中或异常都会写入 `meta.json` 并返回非零（批量记录并最终 `ok=false`）。

## 4. 使用方式

单次运行：

```bash
python3 -B tools/neutral_experiment_env/neutral_runner.py \
  --input <input-file> --prompt-file <template-with-{{INPUT_FILE}}> \
  --out-dir <new-empty-dir> --model <requested-model> \
  [--system-prompt-file <file>] [--forbidden-token <token>]...
```

批量运行设计 JSON（路径相对于设计文件）：

```json
{
  "model": "sonnet",
  "prompt_template_file": "prompt_template.txt",
  "system_prompt_file": "system_prompt.txt",
  "repeats": 4,
  "seed": "optional-recorded-seed",
  "timeout_s": 600,
  "forbidden_tokens": ["optional-semantic-label"],
  "arms": [
    {"label": "treatment_label", "input": "inputs/treatment.json"},
    {"label": "placebo_label", "input": "inputs/placebo.json"}
  ]
}
```

```bash
python3 -B tools/neutral_experiment_env/run_batch.py \
  --design <design.json> --out-dir <new-empty-dir>
```

约束：模板必须含 `{{INPUT_FILE}}`；建议 prompt 明确使用该相对文件名（如 `Read the file {{INPUT_FILE}} in the current directory using that exact relative file name...`），避免模型猜测绝对路径而被 restricted 拒绝（被拒绝也会被记录为越界尝试并使该 run `ok=false`）。

## 5. 组件与预检证据

- `neutral_runner.py`：单次隔离执行/归档/自检；
- `run_batch.py`：设计校验、顺序平衡随机化、批次执行与 manifest；
- `system_prompt.txt`：默认中性系统提示（要求仅在当前工作目录内使用工具）；
- `test_neutral_env.py`：6 个离线单测（假 CLI；覆盖成功产物/中性名/泄漏检测/越界读取/额外文件/相对路径/批量平衡与不透明目录）；
- `preflight/`：**环境冒烟证据，不是科学实验**：
  - `single/`：一次中性单次预检（输入 `neutral probe input`，输出精确 `OK`）；
  - `batch_design.json`、`batch_inputs/`、`batch_prompt_template.txt`、`batch/`：两假臂各一次的中性批量预检。

预检运行结果（2026-12-26，`claude` CLI `2.1.353`）：
- 单次：`preflight/single/run/meta.json` `ok=true`，工具仅 `Read`，工具调用使用相对文件名，MCP 空，泄漏扫描无命中；
- 批量：`preflight/batch/batch_manifest.json` `ok=true`、`successful_runs=2`、`total_runs=2`；两次运行目录仅以随机 `run_id` 命名；
- 模型元数据保留代理差异：请求 `sonnet`；init 报告 `claude-sonnet-5-5`；assistant 消息实际返回模型 `deepseek-v4.1-flash`。未来预注册须明确请求模型并同样记录三者，不能把请求/init 模型当作实际返回模型。
- 原始预检 transcript、stream、stderr、prompt、输入与哈希均在 `preflight/` 固定文件内，可离线复算；审计者也可独立重新运行预检。

离线复跑：

```bash
python3 -B -m unittest discover -s tools/neutral_experiment_env -p 'test_*.py' -v
```

## 6. 已知限制与非保证（不得被过度解释）

1. **非 OS/容器级隔离**：依赖 Claude CLI 的 `--restricted`/`--tools Read` 与最小环境；不提供网络命名空间、独立用户/容器或防火墙。审计应检查实际 CLI 行为与错误路径；若未来发生 CLI 行为变化需重审。
2. **模型/I2 边界**：只保证本地会话上下文与工作目录中性隔离，不保证模型权重/训练先验不含项目知识；不构成 I2 无前史验证，也不构成 E6b/自主结论。
3. **提示层泄漏由实验预注册负责**：环境可阻止运行路径、文件名、gitStatus、环境变量和显式 arm 标签泄漏，但无法自动判断实验者写的提示文本是否包含语义暗示或期望；N072 预注册须固定逐字模板并独立审查提示中性性/安慰剂结构等价。
4. **模型路由差异**：实际返回模型可能不同于请求/init 模型；已保留三者，但不控制上游路由/版本漂移。
5. **随机化范围**：随机化/平衡只覆盖重复顺序与臂运行顺序、随机 run id/工作目录/输入名；不保证单次模型采样无方差，需预注册重复次数与统计分析。
6. **自检不是独立审计**：内置扫描/自检可能漏检未知泄漏渠道或代码缺陷；本环境须先经独立审计通过，才能用于新节点实验。
7. **非科学结果**：`preflight/` 仅是环境冒烟输出，不是 N072/结果消费/网络回流证据；不得进入正式网络或 PROJECT_MAP。

## 7. 独立审计清单（建议下一窗口执行）

1. 固定提交只读检查代码/规范/预检文件哈希；核对 `preflight/` 各 `meta.json` 内 artifact 哈希与 `batch_manifest.json`。
2. 复跑离线单测；审查是否有未覆盖路径（如相对/绝对/`..` 路径、symlink、超时清理、并发、泄漏词边界、环境变量继承）。
3. 检查 CLI 参数是否确实禁用 CLAUDE.md/设置/MCP/slash commands/除 Read 外工具；实际尝试一次中性隔离运行与一次越界 Read 探针，确认拒绝信息不含源仓库路径。
4. 核对批处理顺序平衡、seed 可复现性、run 目录不透明、禁泄漏词是否包含输入源路径/标签、manifest 是否在主体不可见输出根目录。
5. 检查所有 subject 可见产物是否包含源仓库路径、项目提交标识、N070/N071 标识、API key、原始路径/文件名；检查 transcript 与 stdout 是否完整归档，模型元数据三者是否一致记录。
6. 检查提示模板中性与安慰剂结构等价是否属于未来 N072 预注册责任，环境文档是否明确不越权声称 I2/E6b/科学结果。
7. 给出工程/治理审计裁定（`PASS | PARTIAL | FAIL`）、发现分级、复跑/未复跑边界；若发现阻塞，记录修订要求与复评触发。

## 8. 修订与复评

- 本环境是暂定基础设施，可依 `GOVERNANCE.md` §6 修订；独立审计发现的问题须先修订并重新审计，才可用于新预注册节点。
- 未获独立审计通过前：不启动 N072；不重跑受污染结果消费实验；不做 N070/N071 正式网络/PROJECT_MAP 回流；不把本环境的存在/测试通过写成科学能力或 E6b/I2 证据。
