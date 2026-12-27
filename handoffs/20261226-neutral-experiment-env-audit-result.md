# 中性隔离实验执行环境独立审计结果（2026-12-27）

## 1. 审计身份、对象与独立性

- 仓库：`www51cy/scientific-evolution`，分支 `main`。
- 审计任务：`52a269c3df8e218b34dd9e52b41f74ea335ad578:handoffs/20261226-neutral-experiment-env-audit.md`。
- 固定被审计源提交：`8974016f0ba7dfb34013c278111a717caef497ac`（完整 40 位 commit）。
- 本次审计者：独立上下文 AI 只读审计窗口；未参与环境设计、实现或预检；不是外部人类审计。
- 当前 main 审计开始时 HEAD：`52a269c3df8e218b34dd9e52b41f74ea335ad578`。环境实现固定在 `8974016f0ba7dfb34013c278111a717caef497ac`；后续提交只增加独立审计任务的 subject-visible 范围说明，没有改变被审计环境代码。
- 审计内容：固定源文件哈希、单次/批量预检归档、执行代码静态审查、N071 勘误与状态一致性、批处理随机化与模型记录、隔离自检边界。
- 本轮没有修改环境代码、README、预检、N071 节点、规范、网络或 PROJECT_MAP；没有启动 N072/结果消费实验，也没有审批正式回流。

## 2. 固定文件哈希核验

以下 SHA-256 均按固定源提交 `8974016f0ba7dfb34013c278111a717caef497ac` 的文件内容重新计算，与审计任务中的逐文件声明完全一致：

| 文件 | 任务声明 SHA-256 | 核验 |
|---|---|---|
| `tools/neutral_experiment_env/README.md` | `f9d6b4aba2e35c48cafeabde27a68486566d8488a6b1a56c16c43d3fdd511844` | MATCH |
| `tools/neutral_experiment_env/neutral_runner.py` | `e22f11577126047e0cb890906df63a434a5917980f63e5ae4eba1527d1ead8e0` | MATCH |
| `tools/neutral_experiment_env/run_batch.py` | `7d8d70c8bf858070a569fe93856cbf1a60c27794575f31188a9669edd2f94b2b` | MATCH |
| `tools/neutral_experiment_env/system_prompt.txt` | `c89fc7837365e91a119be006e8a854128e93b81b311ced367094ad283499c1b1` | MATCH |
| `tools/neutral_experiment_env/test_neutral_env.py` | `c0745864c7ec39e8c0ded809beacc2935b7c2be14de51cbb52b53236d4af0e81` | MATCH |
| `preflight/single/run/meta.json` | `00789f0a8fabeef34e2ec7aa02776e848fb9b7ee2226344b54b12cd722df2dd0` | MATCH |
| `preflight/single/run/transcript.session.jsonl` | `20f8a46dea6310e9b3ed60c0ac0062112ce8f91c3102b93ec0f2bb6bfd697222` | MATCH |
| `preflight/batch/batch_manifest.json` | `f51fa522e2aa9ea73d23d823a20ddae558d60a895a79544b3f3af0844d0ac87b` | MATCH |

审计任务中的 README 哈希重复列出一次，两处均匹配。

N071 勘误 `575f47b164328cf108b014a7b87acfdb23a9b29b:nodes/N071-second-round-result-consumption/ERRATA.md` 的 SHA-256 也与任务引用 `29283c67dbaf68b3d54656d534acd9c2e4b2fc258ce452e622f93ae06bfb87b5` 一致。

## 3. 预检归档与哈希复核

### 3.1 单次预检

读取 `preflight/single/run/meta.json` 及其六个归档文件：

- `input.bin`
- `prompt.txt`
- `stderr.txt`
- `stdout.stream.jsonl`
- `system_prompt.txt`
- `transcript.session.jsonl`

六个文件的实际 SHA-256 和字节数全部与 `meta.json.artifacts` 相符；transcript 记录 25 行、0 个解析错误；meta 记录 `ok=true`、`exit_code=0`、工具列表 `[Read]`、MCP 空、工作目录中只有随机输入文件、无自检错误。

单次输入内容为中性 probe；prompt 使用随机相对文件名。所读取的 transcript/stdout 显示工作目录为随机 `/tmp/<16hex>`，未见源仓库绝对路径、N070/N071、原始实验臂名称或 git 提交状态泄漏。

### 3.2 批量预检

`batch_manifest.json` 的 SHA-256 与任务声明一致；manifest 记录 2/2 成功、每臂一次、seed `preflight-seed`，两次 run 使用不透明随机 run_id。两个 run 的 `meta.json` 均为 `ok=true`，每个 run 的六个归档文件（input/prompt/stderr/stdout/system prompt/transcript）实际 SHA-256 与字节数均逐项匹配各自 meta。

批量 manifest 包含 arm 标签、原始输入路径和映射，这是实验者侧映射文件；它位于输出根目录，不在研究主体工作目录中。主体工作目录只包含随机文件名输入。该边界与设计一致。

### 3.3 预检发现的模型路由差异

单次及两份批量预检的记录都显示：

- 请求模型：`sonnet`
- CLI init 报告模型：`claude-sonnet-5-5`
- assistant 消息实际模型：`deepseek-v4.1-flash`

原始 stream/transcript 进一步记录 custom endpoint 路由，以及 Sonnet 5.5 请求失败后发生 fallback。两批量 run 的实际 assistant 模型相同，但并非请求模型或 init 报告模型。

这说明元数据三层记录确实发挥作用，成功暴露了路由偏差；但当前 runner/batch 只记录，不把实际模型偏离预期或跨臂模型不一致视为失败。对需要因果比较的实验，这是实质性混杂风险，见 MAJOR-2。

## 4. 代码静态审查

### 4.1 已支持的工程设计

1. 工作目录、HOME、CLAUDE_CONFIG_DIR 分别使用随机 16 位十六进制目录；目录权限设为 0700，输入文件设为只读 0400。
2. 输入以随机 `item-<16hex>` 名称复制到临时工作目录，主体提示仅插入该随机相对名称。
3. `_minimal_env` 使用显式环境白名单，不继承调用方完整环境；API key 只通过进程环境传递，不直接写入元数据。
4. CLI 参数使用 `--bare`、空 `--setting-sources`、`--strict-mcp-config`、`--restricted`、`--tools Read`、`--permission-mode dontAsk`、`--disable-slash-commands`；stdin 重定向到 DEVNULL。
5. runner 检查 init cwd、工具列表、MCP、Read 路径解析、工作目录额外文件、单一 init/result、stdout/transcript 解析、API key/源仓库路径/禁泄漏词扫描及进程退出码。
6. 相对 Read 路径按工作目录解析；绝对路径、`..` 与 symlink 的最终解析结果若逃出工作目录，会被记录为越界读取并令 run 失败。
7. 超时会尝试对进程组发送 SIGTERM，随后 SIGKILL；临时工作目录/HOME/config 在 finally 中清理。
8. 批处理对每个 arm 使用同一 runner、模型参数、提示模板和系统提示；每个 repeat block 每臂恰好运行一次；run_id、工作目录和输入名不透明。
9. 文档明确声明这不是 OS/容器级隔离，不构成 I2、E6b、科学结论或运行授权；安慰剂结构等价、提示中性和重复次数留给未来预注册与独立审查。

### 4.2 发现

#### MAJOR-1：盲化禁泄漏扫描未在主体读取前检查输入字节

证据：

- `run_once` 将源输入字节复制到临时工作目录的随机文件名，并另存为归档 `input.bin`。
- `subject_visible` 扫描列表包含 prompt、system prompt、stdout、stderr 和 transcript，但不包含 `input_copy_path`（`input.bin`）。
- `run_batch` 虽然把 arm label、原始输入路径/文件名/stem 与 forbidden_tokens 加入扫描词表，但这些词没有在模型读取输入之前对输入字节做拒绝检查。
- 审计任务已明确要求把 `input.bin` 纳入 subject-visible 产物检查。

影响：

如果输入 JSON/文本本身含有原始 arm 标签、源路径或实验身份提示，模型会先读取这些内容；当前扫描无法在执行前阻止该泄漏。即使后续 transcript 因模型复述而命中扫描，也只是事后标记失败，无法撤销主体已经看到的信息。

修复要求：

- 在启动 CLI 前，对将要复制给主体的输入字节执行源仓库绝对路径、arm label、原始输入路径/文件名/stem、明确 forbidden_tokens 的扫描；命中则拒绝启动。
- 对确属实验处理内容、必须保留的语义词，采用预注册的显式 allowlist，并与“臂标签/路径/执行身份”禁泄漏词分离；不得通过整体关闭输入扫描绕过。
- 将输入字节的扫描结果纳入 meta 与 batch manifest，并增加“输入含臂标签/路径”的负向单测。

#### MAJOR-2：实际模型偏离请求值或跨臂不一致不会使批次失败

证据：

- `neutral_runner.py` 记录 requested、init_reported、assistant_messages 三层模型信息，但未要求它们满足预注册的模型约束。
- `run_batch.py` 的总 `ok` 只取决于每个 run 的 `meta.ok`；没有检查所有 run 的实际 assistant model 是否相同，也没有检查每个 run 是否唯一模型。
- 本次预检实际显示 requested=`sonnet`、init=`claude-sonnet-5-5`、assistant=`deepseek-v4.1-flash`，但 run 仍为 `ok=true`，批次 `ok=true`。

影响：

模型/供应路由是实验条件的一部分。不同 arm 若被路由到不同模型、模型 fallback 或同一 run 内模型变化，候选与选择差异就可能由模型变化造成，而非处理内容。当前日志能揭示一部分偏差，却不会阻止将混合模型结果作为成功批次接受。

修复要求：

- 在预注册中明确“允许的实际模型标识/供应路由”及同臂/跨臂一致规则。
- runner 对实际 assistant model 集合为空、多模型或不符合允许清单 fail-closed；batch 再对所有 run 的实际模型/供应路由执行跨臂一致性检查。
- 若研究本身比较模型，应把模型作为显式实验因子分层设计，不得混在同一 arm 对照中。
- 将 fallback、provider/custom endpoint 与模型变化纳入批次失败条件或显式预注册偏差处置。

#### MINOR-1：批处理保证每 block 臂计数相等和随机顺序，不保证位置平衡

证据：

- `build_schedule` 对每个 repeat block 独立随机 shuffle 全部 arm。
- 每个 block 每臂恰好一次，但没有约束各 arm 在第 1/2/3…执行位置上出现次数相等或近似平衡。
- 文档将其称为“顺序平衡 + 随机化”，这一表述强于代码保证。

影响：

小样本/少重复时，某个 arm 可能系统性偏向先执行或后执行，产生顺序效应不平衡。

修复建议：

使用预先生成的平衡随机排列/拉丁方或其他受限随机化方法，并在 manifest 中保存每臂各位置计数；或者将文档改为“block 内随机顺序，不保证位置平衡”，由预注册明确接受的顺序效应控制策略。

#### MINOR-2：CLI 自检没有验证完整的上下文禁用状态

证据：

- runner 检查 init 的 `tools == [Read]` 与 `mcp_servers == []`，但没有检查 `slash_commands`、`skills`、`plugins`、`agents` 或 hook 事件。
- 预检 stdout 的 init 元数据确实包含 `slash_commands: []`、`skills: []`，但同时列出若干内置 agents 与 builtin plugins。当前证据不足以说明这些内置条目实际被激活，也不足以把“没有插件/agent 自动发现”作为自检已验证事实。

影响：

当前最强的直接证据是主体可用工具仅 Read、MCP 为空、工作目录随机且无项目 git 状态；但关于插件/agent/skills/hooks 的排除主要依赖 CLI 参数语义，而不是 runner 的机器断言。CLI 版本或托管策略变化时，可能出现未被自检捕获的上下文来源。

修复建议：

- 对 CLI 版本固定或设定兼容范围。
- 对 init/stream 中可观察的 slash_commands、skills、plugins、agents 与 hook 事件建立明确白名单/拒绝规则；解释允许的内置项，拒绝意外的用户/项目/托管扩展。
- 对无法通过 CLI 元数据证明的项目，明确标为“依赖 CLI 行为/版本，非 runner 自检保证”。

#### NOTE-1：当前实现不是 OS 级安全边界

文档已正确披露：没有独立用户、容器、网络命名空间或防火墙；主要依赖 CLI restricted 模式与工作目录限制。不得把本环境描述为抵御恶意 CLI、内核级路径绕过或宿主机入侵的安全沙箱。

#### NOTE-2：预检的实际路由是 custom endpoint

预检 transcript 显示 customEndpoint 路由、非 Anthropic 服务标记及模型 fallback。该事实被元数据记录，不是路径泄漏；未来实验须明确记录 provider/endpoint 身份，不能仅凭 CLI 版本或请求别名宣称使用某个模型供应商。

## 5. 测试与复现边界

### 已完成

- 固定文件 SHA-256：任务列出的全部 8 项均匹配。
- 单次预检归档：6/6 artifact 哈希与字节数匹配。
- 批量预检：2/2 run 成功记录；每个 run 的 6/6 artifact 哈希与字节数匹配；manifest 记录 seed、顺序、arm 映射、输入哈希和结果。
- 静态读取 6 个单测函数：成功路径、相对 Read 路径、源仓库路径泄漏、越界 Read、额外工作区文件、批量随机/计数/目录不透明。
- 检查 N071 `RESULT.md` 与 `ERRATA.md`：旧因果措辞已显式更正；最终仍为工程/治理 `PARTIAL`、科学/经验 `INCONCLUSIVE`、复核预算 1/1 已用尽；正式网络/PROJECT_MAP 回流仍暂缓。
- 检查 GitHub Actions：固定环境源提交没有关联的 push workflow run。

### 未完成 / 未声称

- **未运行** `python3 -B -m unittest discover -s tools/neutral_experiment_env -p 'test_*.py' -v`。本审计运行容器无法解析 `github.com`，尝试克隆固定仓库失败；本窗口未取得可执行的本地仓库副本。没有把构造者预检或静态阅读冒充单测复跑。
- 未在本窗口运行 Claude CLI 单次 probe 或越界 Read probe；没有调用实验模型/外部 API。
- 未独立复算 CLI 的 `--bare`/`--restricted` 内部实现；依据固定版本预检 stream 和代码参数做有限检查。
- 未做多进程并发、超时强杀失败、symlink 竞态、恶意 CLI 或宿主机隔离测试。
- 未验证任何真实研究问题、安慰剂内容等价、结果消费因果效果或 I2。

因此，本报告是固定提交的独立静态审查与归档哈希复核，不是环境的完整动态安全审计。

## 6. N071 勘误与全局状态核验

- N071 `ERRATA.md` 的 SHA-256 与其固定引用一致。
- 当前 N071 `RESULT.md` 已采用勘误后的文本：保留 WITH 引用 N070 具体数值且两臂输出不同的单对观察；明确条件泄漏、单对无重复/盲化/随机化，严格因果归因不成立。
- N071 最终状态仍为工程/治理 `PARTIAL`、科学/经验 `INCONCLUSIVE`；复核预算 1/1 用尽。
- N070/N071 正式网络与 PROJECT_MAP 回流仍暂缓。正式网络未因本轮审计被修改。
- E6b 仍 `partial`；I2 未执行；MW-001 为 `RECORDED`；GAP-01 未开始。

## 7. 独立审计裁定

<badge>PARTIAL</badge>

**工程/治理：`PARTIAL`（不签发环境 PASS，不批准用于正式结果消费实验）。**

理由：中性目录、最小环境、受限 Read、原始归档、hash 追溯、fail-closed 自检框架有真实实现和一致的预检记录；但输入内容盲化检查缺失、模型路由偏差未 fail-closed 两项直接影响未来反事实研究内部效度的 MAJOR 尚未修复；此外位置平衡与 CLI 上下文排除自检仍有次级缺口。单测未能独立复跑，进一步限制本次验收范围。

### 必须修订并重新审计

1. 修复 MAJOR-1：启动主体前扫描实际输入字节中的 arm label、原始路径/文件名和禁泄漏词；明确处理允许出现的科学语义词；新增负向测试。
2. 修复 MAJOR-2：预注册实际模型/供应路由约束；runner 与 batch 对模型偏离、多模型输出及跨臂模型不一致 fail-closed。
3. 处理 MINOR-1：实现位置平衡随机化或收窄文档承诺，并保存位置计数。
4. 处理 MINOR-2：增强 CLI 上下文元数据断言/版本固定与白名单，说明 builtin agents/plugins 的可观察状态。
5. 在有固定仓库副本的环境重新执行独立审计任务指定的完整 unittest 命令；补测路径、symlink、超时清理与上下文泄漏负例。

以上均由构造窗口修订；本独立审计窗口不修改环境代码或任务源文件。

### 重审触发

构造窗口完成上述修订并产生新的完整 commit 后，另立/使用新的独立审计结果，固定新 commit，复核修改与新增负向测试，实际运行单测及安全探针。修订前保持环境 `PARTIAL`。

## 8. 边界与下一步裁决

- 本轮只写入本审计结果文件；没有改环境代码、环境 README、预检证据、N071 预注册/原始输入输出/复核意见、规范、基线、network.json 或 PROJECT_MAP。
- 没有启动 N072，没有执行结果消费实验，没有批准 N070/N071 正式回流。
- **下一步裁决：先修复两个 MAJOR，再处理随机化/CLI 自检缺口，之后由独立窗口重新审计。通过前不使用该环境开展 N072 或其他需要盲化的结果消费实验。**
- **距总目标：** 当前已经从“没有中性隔离执行工具”推进到“有固定输入、随机工作区、受限 Read、完整预检归档和可追溯哈希的基础设施原型”；但尚未建立经独立验证的可信实验执行条件，因此仍不能可靠地区分“研究结果语义改变判断”与“模型路由/输入身份泄漏改变判断”。科研网络的真实结果消费因果链尚未闭合，E6b/I2/真实领域迁移状态不变。
