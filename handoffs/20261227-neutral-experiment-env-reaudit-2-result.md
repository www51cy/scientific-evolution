# 中性隔离实验执行环境 v2.1 重新独立审计结果

## 1. 固定对象与独立性

- 仓库：www51cy/scientific-evolution，分支 main。
- 本轮读取时 main HEAD：901e459576691b2652615f89a325224fa4f64027。
- 被审计固定源：99e78865a72028ee1a9f3cdd8485ad9dd35119b0。
- 任务：handoffs/20261227-neutral-experiment-env-reaudit-2.md；任务 SHA/blob：251adaa17fdcba7f5f87cd91b7ff959c1d8c2573。
- 唯一结果写回路径：本文件。
- 本窗口未参与 v2.1 设计、修订或预检构造；属于独立上下文 AI 的工程/治理审查，不是外部人类安全审计。
- main 最新提交 901e459 消费上一轮 PARTIAL、建立本轮任务并更新入口；固定环境源仍为 99e78865。未见本轮任务要求之外的环境源变更。

## 2. 固定文件 SHA-256

以下 9 项均从固定提交 99e78865 读取内容并独立计算 SHA-256，与任务登记值一致：

| 文件 | SHA-256 | 结果 |
|---|---|---|
| tools/neutral_experiment_env/README.md | 09e4892154f8368a5cef33adff702346d27bd09e0abae2b640d101860a912581 | MATCH |
| tools/neutral_experiment_env/REVISION.md | d480c9a7825fcd3d8e244c9eba9eae0a2ba162d15d616486505b7da582a06aee | MATCH |
| tools/neutral_experiment_env/neutral_runner.py | 5b89f3e27f1f1d8adcae23771996041696a45502957c03a6d5158248a6105562 | MATCH |
| tools/neutral_experiment_env/run_batch.py | 407a95eeca4de9e9b709c12c4429db7f08064137c02a6f2bac595827fb4f4d4b | MATCH |
| tools/neutral_experiment_env/system_prompt.txt | c89fc7837365e91a119be006e8a854128e93b81b311ced367094ad283499c1b1 | MATCH |
| tools/neutral_experiment_env/test_neutral_env.py | 67051500179e48c97766c18c1aacaecff225f64908f3452e275f1c77c4cebc72 | MATCH |
| preflight_v2/single/run/meta.json | d51adab8a3c685142fb7240f88a41217369e459d14905aa31f8d460e42d1e4ff | MATCH |
| preflight_v2/rejected/run/meta.json | 6b3ad6255968432b77663738131f51ad2feb0661717dac0bfeaca7901efd9766 | MATCH |
| preflight_v2/batch/batch_manifest.json | ea5cd2c64b6a5f82c45fcfa3488a4f540cec8c2869d3ac5a68986b6ed55b200a | MATCH |

上述预检是 v2 的既有证据，不是 v2.1 新运行。任务明确要求逐一复算 preflight_v2 所有 artifact 的 SHA-256/字节数；本轮没有完成所有 artifact 的逐一复算，因此不将元文件哈希 MATCH 扩大解释为所有附件均已核验。

## 3. MAJOR-3 修复核验

**静态控制流审查：修复成立。**

在 neutral_runner.py 的 run_once 中，先运行 _claude_version 获取版本，再解析版本并构造 cli_version_precheck；若 parsed version 不属于 SUPPORTED_CLI_VERSIONS，则立即写入拒绝 meta 并 return。该分支发生在 subject argv 构造和 subprocess.Popen(subject -p) 之前。

拒绝分支记录 launched=false、exit_code=null、cli_version_precheck.passed=false、isolation_errors=[cli_version_unsupported_before_launch]，仅归档 input.bin、prompt.txt、system_prompt.txt 与 meta.json，不创建 stdout.stream.jsonl 或 transcript.session.jsonl。版本通过后才构造并启动主体进程。

支持版本路径把 cli_version_precheck 写入正常执行记录；运行后另行检查 init claude_code_version 是否在同一 SUPPORTED_CLI_VERSIONS 白名单中。两阶段检查职责分离，符合本轮 MAJOR-3 修复目标。

测试审阅：test_cli_version_unsupported_rejected_before_subject_launch 将 fake CLI 的 --version 响应设为 2.1.999，并断言 launched=false、exit_code=null、拒绝错误码、marker 不存在、无 stdout/transcript、静态产物集合准确；test_cli_init_version_mismatch_flagged_after_run 则让 --version 返回支持版本、init 返回 2.1.999，断言主体已启动但最终失败。两个测试覆盖了启动前拒绝与运行后 init 漂移这两个不同路径。

## 4. 回归静态审查

- MAJOR-1：输入字节、渲染 prompt、system prompt 在主体启动前扫描；身份/来源路径、文件名/stem、仓库路径、API key、arm label、forbidden token 作为硬扫描项；allowlist 不覆盖硬扫描项。保持。
- MAJOR-2：显式 allowed_models/allowed_providers；请求模型与 init/stream/transcript/API request 模型、provider route 和 fallback 检查；批次跨 run 一致性检查。保持。
- MINOR-1：拉丁方 cycle 位置平衡、repeats 为 arm 数整数倍、position_counts 记录。保持。
- MINOR-2：CLI 版本、tools、MCP、slash commands、skills、plugins、agents、additional directories、cwd、apiKeySource、hook events 的上下文断言。保持。
- README 明确声明不是 OS/container 安全沙箱，不证明 I2/E6b、无前史自主或科学结论；提示/安慰剂语义等价仍由未来预注册和独立审查负责。未见过度宣称为科学结论或运行授权。
- 旧 v1/v2 预检作为历史证据保留；本轮未修改它们。N071 原裁定及 N070/N071 暂缓回流边界未被本轮审计改变。

## 5. 动态复跑与未完成项

- 尝试命令：git clone --no-checkout --filter=blob:none https://github.com/www51cy/scientific-evolution.git /tmp/scientific-evolution-audit-2。
- 结果：失败，执行环境无法解析 github.com（Could not resolve host: github.com）。
- 因没有可执行的固定仓库副本，本窗口没有运行任务要求的 python3 -B -m unittest discover -s tools/neutral_experiment_env -p 'test_*.py' -v；16 项测试是否在本窗口通过，不能声称。
- 没有逐一复算 preflight_v2 所有 run artifact 的 SHA-256 与字节数。
- 没有独立执行真实 CLI/模型中性 probe；也没有在本地 fake CLI 环境中动态执行版本拒绝测试。版本控制与测试行为结论仅来自固定源静态代码/测试审阅。
- 因此，构造者声称的 16 项本地测试通过只作为其提交说明，不作为本窗口独立动态证据。

## 6. 裁定

**工程/治理：PARTIAL（限静态审查；不签发完整环境 PASS）。**

| 项目 | 裁定 |
|---|---|
| 固定源 6 个代码/文档文件哈希 | 6/6 MATCH |
| 既有 v2 预检元文件哈希 | 3/3 MATCH |
| MAJOR-3 版本启动前拒绝 | 静态修复成立 |
| MAJOR-1/2、MINOR-1/2 回归 | 静态审查未见回归 |
| 16 项离线测试 | 本窗口未运行 |
| 全部 preflight_v2 artifacts 哈希/字节数 | 未完成逐项复算 |
| 真实 CLI/模型 probe | 未运行 |
| OS/container 级安全隔离 | 不提供；文档已披露 |

本轮没有发现需要新增代码修复的 MAJOR。PARTIAL 的原因是任务要求的独立动态测试与完整 artifact 复算没有完成，而不是静态审查发现 MAJOR-3 仍然存在。

## 7. 范围保护、下一步裁决与距总目标

- 本轮只读审计固定源；没有修改环境代码/文档/预检、N071 记录、节点、规范、网络或 PROJECT_MAP。
- 没有启动 N072，没有执行结果消费实验，没有批准 N070/N071 正式网络或 PROJECT_MAP 回流。
- N071 仍为工程/治理 PARTIAL、科学/经验 INCONCLUSIVE；E6b partial、I2 未执行、MW-001 RECORDED、GAP-01 未开始。

**下一步裁决：**在可访问 GitHub 的干净仓库副本中运行 16 项 unittest，并逐一复算 preflight_v2 每个 run 的全部 artifact 哈希/字节数；保存完整命令输出与复算清单。若通过，再由独立窗口消费这些动态证据；如环境仍无法提供仓库访问，则先解决审计执行环境的可访问性，不得把静态检查升级为 PASS。即使本环境最终 PASS，也必须另行预注册和授权，不能自动启动 N072。

**距总目标：**v2.1 的启动前版本闸门已在静态层面修复 MAJOR-3，且此前四项修复未见回归；但执行环境仍未完成独立动态验收。更重要的是，实验环境可审计不等于科研推演网络已经证明结果驱动后继研究、可重复归因、正式回流与机器能力继承。真实科研演化闭环仍未成立。