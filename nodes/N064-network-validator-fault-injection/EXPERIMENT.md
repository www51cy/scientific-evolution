# N064 实验：网络校验器损坏检出边界——N015 故障注入方法跨问题复用（给定条件下）

> **对象契约**：类型=受控经验研究报告；初衷=AI 从网络当前位置/缺口自选问题：用 N015 单一故障注入方法检验科研推演网络校验器 `query.py validate` 对网络数据损坏的检出边界；职责=固定方法迁移/21 类损坏/逐项预测与结果/局限/下一轮判断；边界=固定网络快照/给定条件下、非真实领域；不改 `query.py`/正式网络/规范/历史；不宣称 `MW-001 REUSED`/能力清单扩展/E6b/I2/自主闭环。

## 1. 问题与出处

- 选择依据：当前网络 position/known_gaps 显示网络自称“可查询、可核验”，但 GAP-07 记“能力继承仅工具调用审计，跨问题复用未证明”“N015/N040/N041 工具未入能力清单”；源码检查显示 `validate` 未覆盖多个网络字段。由 AI 从位置自行选择本问题（非外部审计指定）。
- 固定输入：源提交 `504fefa42da4cf475f697a85061a17b52761998e`；`network.json` SHA-256 `7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8`（85 节点/115 边/8 分支/7 能力/8 探针，meta 1.2）；校验器 `query.py` SHA-256 `bca1a33e71bbbcb51de728a40903fb482904c9510000d4a3ffd872cd6ea7405a`。
- 方法来源：N015 `EXPERIMENT.md`/`run_fault_injection.py`（单一缺陷注入、逐例独立副本、预注册预测）；本节点将同一方法迁移到新对象（网络 JSON 副本 + `query.py validate`）。
- 脚本：`run_network_fault_injection.py`；机器结果：`results.json`（SHA-256 `0c5e9a7f5038f90c451fae25f50078c617cf27c394b80609d8409673d804d449`）。

## 2. 方法与结果

在 `/tmp` 对固定 `network.json` 生成 21 个单变量损坏副本（每例只施加一个数据变异；V1–V3 的变异可触发多个级联校验错误），逐个运行 `query.py --network <copy> validate`（全局参数位于子命令前；脚本对 `query.py` SHA-256 `bca1a33e71bbbcb51de728a40903fb482904c9510000d4a3ffd872cd6ea7405a` fail-closed 断言），记录 rc/stderr。

| 假设 | 预测 | 实测 | 裁定 |
|---|---|---|---|
| H1 干净基线 | 未修改副本 rc=0，`OK: network valid (85 nodes, 115 edges, 8 branches)` | rc=0，输出一致 | 支持 |
| H2 检出（V1–V12） | 全部 rc≠0 | V1 重复 id、V2 删 ROOT、V3 悬空边、V4 分支未知引用、V5 孤立非能力节点、V6 坏引用格式、V7 哈希不匹配、V8 非法工程状态、V9 非法科学状态、V10 scope 非字符串、V11 root_intent 不匹配、V12 source_refs 为空——12/12 全部 rc≠0 检出 | 支持 |
| H3 漏检（V13–V21） | 全部 rc=0（校验器接受损坏网络） | V13 current_position.open_questions 未知引用、V14 refuted_paths 未知引用、V15 非法 edge type、V16 缺 edge reason、V17 非法 branch status、V18 非法 node kind、V19 缺 node title、V20 重复边、V21 meta.version 类型错误（999）——9/9 全部 rc=0 漏检 | 支持 |
| H4 方法迁移可用性 | 单变量注入在副本上可执行并产生可判定 rc/stderr；正式工作区不变 | 21/21 完成；正式网络/工作区未改（`git status` clean） | 支持 |

**核心发现（本节点新认识）**：
- 当前 `query.py validate` 的检出范围是：节点 ID 唯一性、ROOT、root_intent 匹配、边端点存在、分支引用存在、非能力节点可达性、节点 source_refs 非空/格式/哈希可解析、节点工程/科学状态枚举、scope 字符串类型、current_position.source_refs 哈希。
- 当前 `validate` **不检查**（其中 V13/V14/V15–V21 为 21 例注入实测；`current_position` 的 `stopped_paths`/`verified_capabilities`/`prototype_capabilities` 引用以及 `current_position.source_refs` 的校验行为来自源码阅读推断，未逐一注入）：`current_position` 的 `open_questions`/`refuted_paths`/`stopped_paths`/`verified_capabilities`/`prototype_capabilities` 引用是否存在、边 `type`/`reason`、分支 `status`（及标题等）、节点 `kind` 枚举/必填 `title`、重复边、`meta.version` 类型/值。因此包含悬空开放问题/失败路径引用、非法边类型/分支状态/节点类型、重复边或坏 meta.version 的网络仍会返回 `OK: network valid`——网络“可核验”声明的范围需限定为上述结构子集，不能覆盖全部语义/引用完整性。
- N015 方法可迁移到网络 JSON 校验器测试：单变量、逐例隔离、预注册预测结构在新对象上可直接判定；这是 I1 给定条件下方法复用证据，不等于 `MW-001 REUSED`、能力清单扩展、一般验证器安全性或科学演化能力。

## 3. 下一轮判断与建议（结果回流）

- 立即可行动建议：另立预注册节点修复 `query.py validate`（至少校验 current_position 引用存在性、edge type/reason 必填与枚举、branch status 枚举、node kind 枚举与 title、重复边、meta.version 类型；并补充测试），或明确把 validate 的保证范围写清并在 README/磁盘说明中限定；**本节点未改 `query.py`、未改正式网络**。
- 方法复用记录：`CAP_N015`（N042 审计记为 executable_not_registered）方法首次跨问题用于网络校验器研究；是否登记 N015 工具进能力清单/更新 GAP-07 仍由后继有据节点决定，不自动登记。
- 限制：仅固定网络快照/21 类单变量损坏/当前 validate 实现；未评估误报、组合损坏、其他网络版本/仓库；不证明校验器安全性或真实领域发现；不证明自主连续科学演化。
- 边界：I1 给定条件下内部方法学研究；不构成 I2/E6b/科学能力。

## 4. 固定引用

- 预注册：`e92718081acb9d211d0383eae368ab75808e5326:nodes/N064-network-validator-fault-injection/PREREGISTRATION.md#sha256:324968280669f1b1f7b9dff3fab5b3bc004e58d4fcd9f9456a7865afd682aebd`。
- 源网络与查询器见 §1；方法来源见 `504fefa42da4cf475f697a85061a17b52761998e:nodes/N015-first-empirical-cycle/EXPERIMENT.md#sha256:8bb8d8a5d24bed953bf1f27ae31b09ebeb68f43186de8b2f8f4fe7fd6a07ae0b` 与 `504fefa42da4cf475f697a85061a17b52761998e:nodes/N015-first-empirical-cycle/run_fault_injection.py#sha256:f2cda692c5299f56d3723c1950dd4178566608a4804c6353c44a66c2674be21b`。
