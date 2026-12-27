# 中性隔离实验执行环境动态验证证据（构造窗口执行，待独立窗口消费）

> **对象契约**：类型=动态执行证据；初衷=回应 2026-12-27 v2.1 独立重新审计 `PARTIAL` 的未完成动态复跑项（在可访问 GitHub 的干净仓库副本中运行 16 项 unittest，并逐一复算 preflight_v2 全部 run artifact 哈希/字节数）；职责=保存实际命令、环境、完整输出、逐项复算清单与边界；边界=本证据由构造窗口在干净克隆中执行，**不是独立审计结论**；不把本证据自动升级为环境 `PASS`，不启动 N072，不回流 N070/N071。

## 1. 来源与固定对象

- 触发依据：`cbeaa1921f36b373f9254692bc7730bbe2341abe:handoffs/20261227-neutral-experiment-env-reaudit-2-result.md#sha256:343207d4d721e557b9719c734dc323303be84054169c9d0c9f92f6374ee73120`（工程/治理 `PARTIAL`，无新代码修复要求；要求完成 16 项 unittest 实际运行与 preflight_v2 每个 run 全部 artifact 的逐一 SHA-256/字节数复算后，再由独立窗口消费动态证据）。
- 固定被验证环境源提交：`99e78865a72028ee1a9f3cdd8485ad9dd35119b0`（v2.1）。
- 执行者：构造窗口（非独立复核者）；执行环境具备 GitHub 访问、Python 与 git；**本证据的独立消费仍须由未参与构造/修订/执行的独立窗口完成**。

## 2. 干净仓库副本与命令

实际执行：

```bash
T=$(mktemp -d /tmp/verify-XXXXXXXXXXXX)
rmdir "$T"
git clone --quiet --no-checkout git@github.com:www51cy/scientific-evolution.git "$T"
git -C "$T" checkout --quiet --detach 99e78865a72028ee1a9f3cdd8485ad9dd35119b0
# 核对：HEAD=99e78865a72028ee1a9f3cdd8485ad9dd35119b0；git status --porcelain 输出 0 行
cd "$T"
python3 -B -m unittest discover -s tools/neutral_experiment_env -p 'test_*.py' -v
```

- 干净克隆实际路径：`/tmp/verify-jDjw9SdFuyBs`；`HEAD=99e78865a72028ee1a9f3cdd8485ad9dd35119b0`；`git status --porcelain` 为空（0 dirty files）。
- 测试开始/结束（UTC）：`2026-12-27T10:10:46Z` / `2026-12-27T10:10:50Z`；退出码：`0`。
- 环境：Python `3.13.5`；git `2.47.3`；Linux `7.0.14-24-pve` x86_64。
- 完整测试输出：`handoffs/20261227-neutral-experiment-env-dynamic-verification-unittest.txt#sha256:75f0ff1f9baff3b362de4ac84862b8712e92b99ae8596c16d10510a58425a5d2`；结果 **Ran 16 tests in 3.697s / OK**，16/16 项逐项列出。

## 3. preflight_v2 逐 artifact 哈希/字节数复算

在同一个干净克隆（`99e78865...`）中读取 `tools/neutral_experiment_env/preflight_v2` 下所有 `meta.json`（6 个：single、rejected、batch 的 4 个 run），对每个 `meta["artifacts"]` 条目逐一计算实际文件字节数与 SHA-256，并检查缺失/未登记文件。完整逐项清单（48 个 preflight_v2 树内文件 inventory + 33 个 artifact 记录）位于：

`handoffs/20261227-neutral-experiment-env-dynamic-verification-hashes.json#sha256:0a9cfb60e2160c6803f72e8b2e9fdfefdc71c20a05b3cf029e698f28b5a2f46a`

摘要（从该文件读取）：

- meta 文件：6
- artifact 条目：33
- artifact 匹配：33
- artifact 不匹配：0
- `all_artifacts_match=true`
- preflight_v2 树内文件清单：48 个，均列出相对路径、字节数、SHA-256
- 6 个 meta 自身 SHA-256/字节数及每个 run 的 `unlisted_files`/`missing_files` 均记录（均为空）

说明：这些 preflight_v2 文件是 v2 固定提交 `eabf6f6...` 产生并原样保留到 `99e7886...` 的既有证据；本次只复算其哈希/字节数，不把它声称为 v2.1 新产生的运行；v2.1 新增的版本启动前闸门由 16 项单测中的两项覆盖。

## 4. 结论与边界

- 在固定提交 `99e78865a72028ee1a9f3cdd8485ad9dd35119b0` 的干净 GitHub 克隆上，构造窗口实际运行 16 项 unittest，退出码 0，完整输出已保存。
- 对 preflight_v2 的 6 个 meta、33 个 artifact 逐一复算，33/33 SHA-256 与字节数匹配；无缺失/未登记 artifact；完整清单已固定。
- **仍非独立审计**：执行者与构造/修订者为同一角色；此前独立审计窗口无法访问 GitHub/无 CLI，本证据供新的独立窗口独立读取/复算/核验并形成裁定。若独立窗口仍无法访问固定仓库或不能核验实际执行，应如实标未复核，不得把本构造窗口记录当作独立动态复跑。
- **不改变边界**：未启动 N072，未执行结果消费实验，未做 N070/N071 正式网络/PROJECT_MAP 回流；N071 仍 `PARTIAL/INCONCLUSIVE`；E6b `partial`、I2 未执行、MW-001 `RECORDED`、GAP-01 未开始；环境仍待独立消费，不因本证据自动 `PASS`。
