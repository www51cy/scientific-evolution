# 中性隔离实验执行环境 v2.1 动态证据独立消费审计结果

## 1. 固定对象与审计身份

- 仓库：`www51cy/scientific-evolution`，分支：`main`。
- 本轮审计读取的 main HEAD：`e029a736bc2035d46ab5955ef3f3ff8a345635ac`。
- 被验证环境固定源：`99e78865a72028ee1a9f3cdd8485ad9dd35119b0`。
- 动态证据提交：`514c5948b813f4203710994d17e62bd84e038e49`。
- 本审计任务：`handoffs/20261227-neutral-experiment-env-dynamic-evidence-audit.md`，blob `68a98ed030fb1d02a6a047ea4508575a077dd8d8`。
- 前置静态审计：`cbeaa1921f36b373f9254692bc7730bbe2341abe`，结果 `PARTIAL`。
- 本窗口未参与 v2.1 环境实现、修订、预检或动态证据生成；本轮属于独立上下文 AI 对固定远端证据的消费审计，不是外部人类安全审计，也不是本窗口独立重跑。

## 2. 提交链与固定性核验

GitHub 远端 main 当前 HEAD 为 `e029a736bc2035d46ab5955ef3f3ff8a345635ac`。

- `99e78865... ` → `514c5948...`：祖先关系成立，ahead 3 / behind 0。该三提交差异涉及 CURRENT/HANDOFF、动态证据文件、任务/结果归档及 handoffs 导航；`tools/neutral_experiment_env/` 源文件无变化，`preflight_v2/` 无变化。
- `514c5948...` → `e029a736...`：祖先关系成立，ahead 1 / behind 0。新增本次独立消费任务，并更新 CURRENT/HANDOFF/导航；环境源和 preflight 均无变化。
- 三份动态证据文件在固定提交读取到的 Git blob：
  - 说明：`ec48d02c5bdb9a28d0552b46e699cfc9664ec057`
  - unittest 原始输出：`bc29b6a164e42f38dd5d73bafc5d2225176b9031`
  - 哈希清单 JSON：`2cfbd5d503c035497802a895e08b15a0d769d8ee`
- 上述 Git blob 身份、固定提交和祖先关系已通过 GitHub Git Data/Compare 读取核对。任务文件中登记的是 SHA-256，不应与 Git blob SHA-1 混为一谈；本窗口没有对这三份文件重新计算 SHA-256。

## 3. 16 项 unittest 证据消费

已读取完整原始输出 `handoffs/20261227-neutral-experiment-env-dynamic-verification-unittest.txt`：

- 16 个测试名称均逐项列出，16 项均为 `... ok`。
- 汇总为 `Ran 16 tests in 3.697s`，末行为 `OK`。
- 未见 `FAIL`、`ERROR`、跳测或输出截断。
- 记录的命令为：
  `python3 -B -m unittest discover -s tools/neutral_experiment_env -p 'test_*.py' -v`
- 证据说明记录：固定 checkout `99e78865...`、clean clone、`git status --porcelain` 为空、Python 3.13.5、git 2.47.3、Linux x86_64、UTC 执行区间 `2026-12-27T10:10:46Z` 至 `10:10:50Z`、退出码 0。

**证据边界：**这些是构造窗口在其干净克隆中执行的完整记录。本窗口独立读取并消费了输出，但没有在本地再次运行 unittest；不能把构造窗口的动态执行描述成“本审计窗口亲自复跑”。

## 4. preflight_v2 全量 inventory 与 artifact 清单核验

读取固定提交 `99e78865...` 的递归 Git tree，并与动态证据 JSON 对照：

- Git tree 中 `tools/neutral_experiment_env/preflight_v2/` 文件数：48。
- JSON inventory 文件数：48；路径唯一。
- 48/48 路径完全一致；48/48 文件字节数与 Git tree 的 size 一致；无清单外路径、无遗漏路径、无 size 差异。
- JSON 结构摘要：6 个 meta；33 个 artifact 条目；33 个标记 match；0 mismatch；`all_artifacts_match=true`。
- 六个 run 记录的 artifact 数分别为 6、6、6、6、3、6；每个 run 的 `actual_artifact_file_count` 与 `expected_artifact_count` 相同；所有 `missing_files` 与 `unlisted_files` 均为空。
- 33 条记录中 `actual_bytes=expected_bytes`、`actual_sha256=expected_sha256`、`match=true` 全部自洽；JSON 没有空记录或重复 inventory path。

**独立复算边界：**本窗口独立核对了固定 Git tree 的 48 个路径和字节数，并核对 JSON 的 33 条 SHA-256/字节数字段自洽；没有下载 48 个 artifact 的原始字节并在本窗口重新计算 33 个 SHA-256。因此，33/33 是构造窗口复算结果经独立结构/固定性核对后的消费，不是本窗口独立重算的密码学结果。

## 5. 范围与环境宣称审计

- 动态证据文件明确标注为“构造窗口执行，待独立窗口消费”，没有自称独立审计结论。
- 证据说明仍明确未启动 N072、未执行结果消费实验、未批准 N070/N071 正式网络/PROJECT_MAP 回流。
- v2.1 的既有边界没有被动态测试结果扩大：它不是 OS/container 安全沙箱；不证明 I2/E6b、无前史自主或科学结论；模型/路由等仅限可观察字段；提示/安慰剂语义等价仍须由未来预注册和独立审查承担。
- 本轮没有重新运行真实 CLI/模型 probe，也没有独立执行 fake CLI 动态探针；16 项单测中包含相应 fake CLI 版本启动前拒绝测试，但本窗口只消费其测试输出。
- CURRENT/HANDOFF 继续保留 N071 工程/治理 PARTIAL、科学/经验 INCONCLUSIVE，N070/N071 正式回流暂缓；E6b partial、I2 未执行、MW-001 RECORDED、GAP-01 未开始。

## 6. 工程/治理裁定

**工程/治理：PARTIAL（动态证据已独立消费；非独立动态重跑/全量 SHA-256 复算）。**

理由：
1. 证据提交固定，提交链完整；环境源与 48 项 preflight 文件未在后续证据/任务提交中被改写。
2. unittest 原始输出完整，16/16 通过；执行命令、固定 checkout、环境、退出码和时间记录齐全。
3. 48 项 inventory 的路径与字节数与固定 Git tree 完全吻合；33 项 artifact 记录和 6 个 meta 记录内部一致，无缺失或未登记文件。
4. 但动态执行者是构造窗口，本窗口没有独立重跑测试；33 个 artifact 的 SHA-256 也没有在本窗口重新计算。因此不把构造者证据提升为独立动态复验，也不签发完整环境 PASS。

## 7. 下一步裁决与距总目标

- **是否可进入另行预注册/授权 N072 的准备阶段：可以，限于“环境证据可供预注册评估”的资格；不是 N072 运行授权。**本轮证据消费没有发现阻止开展独立预注册设计的新增环境缺陷。
- **是否批准启动 N072：否。**必须另行完成 N072 预注册、独立审查与明确运行授权；不得从本次环境证据消费自动推导。
- **N070/N071 回流：不批准。**本任务不审查其科学结果因果归因，也不替代其既定复核门槛。
- 本窗口只读取远端文件与 Git 元数据；未修改环境代码、preflight、历史审计/任务、节点、规范、网络或 PROJECT_MAP；未启动 N072。
- 如要将环境本身升级为完整工程/治理 PASS，需新的独立执行窗口在固定提交 `99e78865...` 的干净副本中复跑 16 项 unittest，并实际读取 48 项 artifact、重新计算 33 项 SHA-256/字节数，保存逐项原始输出后再复核。

**距总目标：**中性实验环境的可审计性已从“仅静态审查”推进到“有完整动态运行记录且被独立消费”，可支持下一阶段另行预注册；但环境验收不等于科学演化闭环成立。系统仍未证明在无前史条件下自主生成并选择后继、连续多轮推进、反证/结果回流与机器能力继承；E6b/I2、GAP-01 与 N070/N071 回流门槛仍未解决。