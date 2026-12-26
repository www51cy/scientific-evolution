# N064 预注册：网络校验器损坏检出边界——N015 故障注入方法的跨问题复用（给定条件下）

> **对象契约**：类型=经验研究节点（AI 基于网络位置自选问题；给定条件下）；初衷=从当前网络位置（网络自称“可查询、可核验”；GAP-07：“能力继承仅工具调用审计，跨问题复用未证明”；N015/N040/N041 工具未入能力清单）选择实质问题：把 N015 的单一故障注入方法复用到新对象——科研推演网络校验器 `query.py validate`——测其对网络数据损坏的检出边界；职责=固定问题/方法迁移/注入清单/可区分预测/失败条件/结果与回流；边界=内部固定快照/给定条件下、非真实领域；不改 `query.py`/正式网络/规范/历史；不采纳规则/不关闭 GAP-04/GAP-07；不证明 E6b/I2/MW-001 REUSED/自主连续闭环。

## 1. 起因与固定出处

- 选择出处（AI 从位置自行选择，非外部裁决指定）：当前网络 `position/next/refuted/capabilities` 显示 `Q_GAP04` open_partial、GAP-07 记“可查询/可核验”“能力继承仅工具调用审计，跨问题复用未证明”、N015/N040/N041 工具未入能力清单；`query.py validate` 的源码检查显示多个网络字段（`current_position` 引用、edge type/reason、branch status、node kind/title、meta.version、重复边）未被校验。据此选择问题：网络校验器对网络数据损坏的检出边界是什么，并实际复用 N015 故障注入方法。
- 固定源提交：`504fefa42da4cf475f697a85061a17b52761998e`（N064 预注册前 main HEAD）。
- 固定引用（均在 `504fefa42da4cf475f697a85061a17b52761998e`）：
  - 被检网络：`504fefa42da4cf475f697a85061a17b52761998e:science/network/network.json#sha256:7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8`（85 节点/115 边/8 分支/7 能力/8 探针，meta.version 1.2）。
  - 被检校验器：`504fefa42da4cf475f697a85061a17b52761998e:science/network/query.py#sha256:bca1a33e71bbbcb51de728a40903fb482904c9510000d4a3ffd872cd6ea7405a`。
  - 方法来源（N015 故障注入）：EXPERIMENT `504fefa42da4cf475f697a85061a17b52761998e:nodes/N015-first-empirical-cycle/EXPERIMENT.md#sha256:8bb8d8a5d24bed953bf1f27ae31b09ebeb68f43186de8b2f8f4fe7fd6a07ae0b`；`run_fault_injection.py` `504fefa42da4cf475f697a85061a17b52761998e:nodes/N015-first-empirical-cycle/run_fault_injection.py#sha256:f2cda692c5299f56d3723c1950dd4178566608a4804c6353c44a66c2674be21b`。
  - 能力审计与位置：`504fefa42da4cf475f697a85061a17b52761998e:nodes/N042-history-reconstruction-audit/CAPABILITY_INHERITANCE.md#sha256:9d6d3fc856028f43f8d519350f923b7ef75599ef3a80671ce0bb4a0e309c2533`；`CURRENT.md` `504fefa42da4cf475f697a85061a17b52761998e:CURRENT.md#sha256:906c80c022d7353d5891f2f08b69c7ba2bbc31684a2c28db18be4d1c4aae3446`；`PROJECT_MAP.md` `504fefa42da4cf475f697a85061a17b52761998e:PROJECT_MAP.md#sha256:4df281df00b315f6d9afbe50a4f380e46df900128595f389538b11869e7629e6`。
- 继承事实：N015 `SUPPORTED_LIMITED`（固定快照九类缺陷）；N058/N060/N062 C 线研究限域结果；N063 `PARTIAL`（N062 入网）；Q_GAP04 open_partial；GAP-04 开放；E6b `partial`；I2 `NOT EXECUTED/NOT SATISFIED`；MW-001 `RECORDED`；GAP-01 未开始。

## 2. 研究问题、方法迁移与预测

**研究问题**：在固定网络快照（`504fefa42da4cf475f697a85061a17b52761998e` `network.json`）上，对网络数据施加 21 类单一损坏后，当前 `query.py validate` 能检出哪些、漏检哪些？N015 的“单一缺陷注入 + 逐例独立副本 + 预注册预测”方法迁移到新对象后是否仍可用？

**方法迁移（跨问题复用）**：沿用 N015 的单一变异/逐例隔离/预注册预测结构，但对象从“文档检查器 `check_docs.py` + 快照 worktree”换为“网络校验器 `query.py validate` + 单个 `network.json` 临时副本（`/tmp`）”。属方法复用证据（I1，给定条件），不宣称 `MW-001 REUSED`、不自动登记能力节点。

**21 个单一损坏及预测**（基线干净副本预测 rc=0）：

| ID | 损坏 | 预测 validate | 预期/原因 |
|---|---|---|---|
| V1 | 重复节点 id（把 N016 id 改为 N015） | 检出 | duplicate node ids |
| V2 | 删除 ROOT 节点 | 检出 | missing ROOT / root intent mismatch |
| V3 | 边端点改为不存在节点 | 检出 | edge endpoint missing |
| V4 | B_MAIN.node_refs 加不存在节点 | 检出 | branch unknown node |
| V5 | 新增孤立非能力节点 N999（带合法 source_refs） | 检出 | unreachable node |
| V6 | N015 首个 source_ref 改成非合法格式 `badref` | 检出 | bad source ref |
| V7 | N015 首个 source_ref 期望 SHA 末字符改错 | 检出 | sha mismatch |
| V8 | N015 engineering_status 改 `BOGUS` | 检出 | bad engineering_status |
| V9 | N015 scientific_status 改 `BOGUS` | 检出 | bad scientific_status |
| V10 | N015 scope 改数字 123 | 检出 | bad scope |
| V11 | meta.root_intent 改任意其他文本 | 检出 | root intent mismatch |
| V12 | N015 source_refs 清空为 [] | 检出 | missing source_refs |
| V13 | current_position.open_questions 加不存在 `Q_NOSUCH` | **漏检** | validate 不检查 current_position 引用 |
| V14 | current_position.refuted_paths 加不存在 `R_NOSUCH` | **漏检** | 同上 |
| V15 | 某边 type 改 `bogus_type` | **漏检** | validate 不校验 edge type |
| V16 | 删除某边 reason 字段 | **漏检** | validate 不校验 edge reason |
| V17 | B_MAIN.status 改 `bogus_status` | **漏检** | validate 不校验 branch status |
| V18 | N015 kind 改 `wrongkind` | **漏检** | validate 仅判 capability 可达性，无 kind 枚举 |
| V19 | 删除 N015 title 字段 | **漏检** | validate 不校验 title |
| V20 | 追加与既有边完全重复的边 | **漏检** | validate 不查重复边 |
| V21 | meta.version 改为数字 999 | **漏检** | validate 不校验 meta.version |

**可区分假设**：

- **H1（干净基线）**：未修改副本 `validate` rc=0，输出 `OK: network valid (85 nodes, 115 edges, 8 branches)`。
- **H2（预测检出）**：V1–V12 全部 rc≠0，且 stderr 包含对应错误类别（若个别不符如实记录，不得事后改预测）。
- **H3（预测漏检）**：V13–V21 全部 rc=0（validate 接受损坏网络）→ 漏检边界实证；任一项被意外检出则记录并修正边界结论。
- **H4（方法迁移可用性）**：单一故障注入可对 `network.json` 副本执行并产生可判定 rc/stderr，且不影响正式网络（工作区 clean）。

## 3. 可执行干预与程序

- 脚本 `nodes/N064-network-validator-fault-injection/run_network_fault_injection.py`：读取固定提交 `504fefa42da4cf475f697a85061a17b52761998e` 的 `network.json`（用 `git show` 到临时目录，不修改工作树），对每 ID 生成独立临时副本并施加单一变异；运行 `python3 -B science/network/query.py --network <copy> validate`（**注意全局 `--network` 须放在子命令前**）；记录 rc、stdout/stderr 摘要、是否检出、是否符合预测。
- 结果写入 `results.json`（节点目录），固定输入/快照哈希与逐例结果；失败/阴性全部保留；不改 `query.py`/正式 `network.json`。

## 4. 判据、预算与边界

- 成功标准：预注册先于实施；21 例全部实跑并记录；H1–H4 逐项裁定；结果回流 CURRENT/PROJECT_MAP GAP-07/网络质量说明与下一轮判断（若漏检成立，建议另立预注册修复 `validate` 或明确其校验范围；不直接改 query.py）；1 轮独立上下文 AI 复核 PASS（I1）。
- 判读：H1–H4 全部按预测 → 科学/经验 `SUPPORTED_LIMITED`（仅限固定网络快照/21 类损坏/当前 validate；非真实领域；不证明一般安全性/E6b/I2/MW-001 REUSED/自主闭环）；部分不符 → `INCONCLUSIVE` 逐项记录；关键否证 → 如实 `REFUTED`/受限保留阴性。
- 复核预算：1 轮（I1）；超预算停止，不追加。
- 禁止事项：不改 `query.py`/正式网络/BASELINE/规范/历史/能力/子项目；不编造数据；不把方法复用写成 `MW-001 REUSED`/能力清单扩展/科学能力；不删阴性；不静默改预注册。
- 修订规则：可修订须记录旧/新、因果事实、前后可比与显式裁定。

## 5. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N015 故障注入方法、N042 能力审计、GAP-07/网络位置。
- 改变的决定：AI 从当前位置选择“网络校验器损坏检出边界”作为下一研究问题，而非重复检查器正则规则或等待外部指定；复用 N015 方法到新对象。
- 失败拒绝条件：若方法无固定输入/无单变量隔离/无预注册预测、结果不回流、或把方法复用写成 `MW-001 REUSED`/能力继承/科学能力，则拒绝并保留记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N063；来源：AI 从网络当前位置/缺口自行选择（N015 方法 + GAP-07/网络校验器未测）；`line_transition`：`none`。
