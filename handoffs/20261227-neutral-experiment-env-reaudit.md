# 任务：中性隔离可审计实验执行环境 v2 重新独立审计

## 1. 任务身份与角色

- 任务类型：对已修订基础设施的独立只读重新审计；不是 N072 实验，不执行结果消费因果实验，不做正式网络/地图回流。
- 执行角色：独立复核者（独立上下文 AI 审计窗口；未参与 v2 环境设计/修订/预检；非外部人类审计）。不得由构造者自我复核或代签。
- 写回目标：直接 `main`，唯一写回文件 `handoffs/20261227-neutral-experiment-env-reaudit-result.md`；不得修改源任务、环境代码/文档/预检（含旧 `preflight/` 与旧审计记录）、节点、规范、网络、PROJECT_MAP 或其他历史。测试只在 `/tmp` 创建临时目录并自行清理。
- 触发与边界：2026-12-27 独立审计（工程/治理 `PARTIAL`）要求修复 MAJOR-1/MAJOR-2/MINOR-1/MINOR-2 并由独立窗口重新审计；通过前不启动 N072、不批准 N070/N071 回流。审计通过也不自动授权启动 N072。

## 2. 被审计新固定版本与旧对照

- **v2 固定源提交**：`eabf6f6df921648808311ca94cc50d86b20258f0`（full commit）。
- 逐文件完整引用（均按该提交字节核验）：
  - `eabf6f6df921648808311ca94cc50d86b20258f0:tools/neutral_experiment_env/README.md#sha256:d4f818eead52790e59183319d3856c7ba6744fe99f1881290529ce4b4ecb9386`
  - `eabf6f6df921648808311ca94cc50d86b20258f0:tools/neutral_experiment_env/REVISION.md#sha256:12f092fae7d6252196f87d28b0f24f20737f12ee5d856c8acf095b6d8b1f5fe9`
  - `eabf6f6df921648808311ca94cc50d86b20258f0:tools/neutral_experiment_env/neutral_runner.py#sha256:6533e711ee748e90a4511c09bf4aa168e41cb0f8537131eb9273dad13f8e6b17`
  - `eabf6f6df921648808311ca94cc50d86b20258f0:tools/neutral_experiment_env/run_batch.py#sha256:407a95eeca4de9e9b709c12c4429db7f08064137c02a6f2bac595827fb4f4d4b`
  - `eabf6f6df921648808311ca94cc50d86b20258f0:tools/neutral_experiment_env/system_prompt.txt#sha256:c89fc7837365e91a119be006e8a854128e93b81b311ced367094ad283499c1b1`
  - `eabf6f6df921648808311ca94cc50d86b20258f0:tools/neutral_experiment_env/test_neutral_env.py#sha256:79ad6add80e3828d9bf96e0f82898d7dd8f033a2fc1f5991e39029ecbf2d96be`
  - `eabf6f6df921648808311ca94cc50d86b20258f0:tools/neutral_experiment_env/preflight_v2/single/run/meta.json#sha256:d51adab8a3c685142fb7240f88a41217369e459d14905aa31f8d460e42d1e4ff`
  - `eabf6f6df921648808311ca94cc50d86b20258f0:tools/neutral_experiment_env/preflight_v2/rejected/run/meta.json#sha256:6b3ad6255968432b77663738131f51ad2feb0661717dac0bfeaca7901efd9766`
  - `eabf6f6df921648808311ca94cc50d86b20258f0:tools/neutral_experiment_env/preflight_v2/batch/batch_manifest.json#sha256:ea5cd2c64b6a5f82c45fcfa3488a4f540cec8c2869d3ac5a68986b6ed55b200a`
- 上轮审计与旧版本（历史对照，非本任务改写对象）：
  - 上轮审计结果：`46ae329b5f871391d1c3aca35766e961606b3585:handoffs/20261226-neutral-experiment-env-audit-result.md#sha256:55a6a20bdcac6439bf066c1321e5d5fe91269a49cee748dec9b31d23e20ade7d`（`PARTIAL`，2 MAJOR + 2 MINOR）。
  - 上轮被审 v1 源：`8974016f0ba7dfb34013c278111a717caef497ac`；其 `tools/neutral_experiment_env/preflight/` 是 v1 历史证据（保留，不作为 v2 通过证据）。

## 3. 本次重新审计范围（至少覆盖）

1. **固定版本/哈希/不覆盖历史**：核对上列文件 SHA-256 与预检 v2 内各 `meta.json`/`batch_manifest.json` artifact 哈希、字节数；确认旧 `preflight/`（v1）与旧审计记录未被静默改写，N071 `PARTIAL/INCONCLUSIVE` 与 N070/N071 回流暂缓状态未变。
2. **MAJOR-1 修复审计**：
   - 启动前是否对输入字节、渲染 prompt、system prompt 扫描 repo 绝对路径、API key、源输入路径/文件名/stem、arm 标签、`forbidden_tokens`；
   - 命中是否确实拒绝启动（`launched=false`、无 stdout/transcript、CLI 未被调用）并写 `input_scan` 入 meta 与 batch manifest；
   - `allowed_input_tokens` 是否显式、独立、不可覆盖身份/臂/禁止词、不能关闭扫描；
   - 输入字节是否纳入运行后 subject-visible 扫描；
   - 检查 `preflight_v2/rejected/` 原始文件与 meta，并审阅/运行相关负向测试。
3. **MAJOR-2 修复审计**：
   - 单次是否强制 `allowed_models`/`allowed_providers` 且请求模型属于 allowed；
   - 是否校验 init、stream/transcript assistant、`api-request.params.model`、provider 路由唯一/匹配、无 fallback，失败是否 `ok=false`；
   - 批次是否对跨 run 模型/路由一致、匹配请求与允许列表、fallback 为零进行 fail-closed 检查；
   - 核对 `preflight_v2` 的模型三层/路由/fallback 记录；审阅相关负向/跨臂测试。
4. **MINOR-1 修复审计**：拉丁方位置平衡算法是否满足每 block 每臂一次且每 cycle 每臂每位置相等；`repeats % n_arms` 强制；`position_counts`/`position_balance_exact`/run `position` 正确；seed 可复现；检查相关测试/预检（2 臂 × 2 repeats）。
5. **MINOR-2 修复审计**：CLI 版本固定 `2.1.353` 断言；init tools/MCP/slash/terminal slash/skills/plugins/agents/additional_directories/cwd/original_cwd/apiKeySource 检查与内置白名单；stream/transcript 无 hook 事件；文档是否如实说明这些只是可观察元数据/依赖 CLI 行为，而非完整 OS 隔离。
6. **实际测试/安全探针（独立复跑）**：
   - 在固定仓库副本实际运行：`python3 -B -m unittest discover -s tools/neutral_experiment_env -p 'test_*.py' -v`（应有 14 项；记录实际输出与结果，不可用构造者记录代替）；
   - 复算 `preflight_v2/single`、`rejected`、`batch` 归档哈希并检查 subject-visible 文件泄漏扫描；
   - 若环境允许，独立做一次中性 probe 与一次含臂标签输入启动前拒绝探针；若不能访问 CLI/模型或副本，如实记录为未复跑边界，不冒称已复跑。
7. **边界与裁定**：审查是否仍有过度声明（非 OS 沙箱、非 I2/E6b/科学结论、提示语义/安慰剂结构等价仍属未来预注册责任）；给出工程/治理 `PASS | PARTIAL | FAIL`（可限定范围）、分级发现（BLOCKER/MAJOR/MINOR/NOTE）、证据、修复项/重新审计触发。不得批准 N072 或 N070/N071 回流。

## 4. 结果文件要求

`handoffs/20261227-neutral-experiment-env-reaudit-result.md` 须包含：固定源提交、读取文件与 SHA-256、独立性声明；实际运行/未运行事项及命令输出摘要；逐项 MAJOR/MINOR 核验结论；工程/治理裁定；边界声明（未改源/未启动 N072/未批准回流）；任何新发现与复评/重审触发。构造窗口后续读取结果并追加消费记录；结果文件存在不等于验收通过。

## 消费记录（仅构造窗口追加，2026-12-27）

- 读取重新审计结果：`167b611ed8d9473ac22398b40a70627373db96bb:handoffs/20261227-neutral-experiment-env-reaudit-result.md#sha256:a81626ec8a715b741d76ee54fabe961cfe49c766bc8fc40561a3cc8d19efcf3a`（工程/治理 `PARTIAL`；MAJOR-3 新发现；静态确认 v2 四项修复成立；该窗口无本地仓库副本/CLI，未执行 14 项测试及动态探针）。
- 实际读取/核验范围：完整读取该结果与固定源 `eabf6f6df921648808311ca94cc50d86b20258f0`；构造窗口本地运行 16 项单测通过（新增版本前置检查/init 版本偏离两项；不是独立复核）。
- 消费/验收裁定：消费 `PARTIAL`，接受 MAJOR-3 与未动态复跑边界；不将 v2 视为通过验收。
- 处置：修复 MAJOR-3 于 v2.1 提交 `99e78865a72028ee1a9f3cdd8485ad9dd35119b0`：`--version` 白名单不匹配时在 subject `-p` 启动前拒绝（`launched=false`，仅静态归档+meta）；保留运行后 init 版本校验；旧 v1/v2 预检与审计不改写；不启动 N072、不回流 N070/N071。
- 下一步：另立 v2.1 重新审计任务 `handoffs/20261227-neutral-experiment-env-reaudit-2.md`；v2.1 待独立重新审计，通过前不验收。
