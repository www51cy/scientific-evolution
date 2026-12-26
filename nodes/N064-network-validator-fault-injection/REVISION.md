# N064 复核后修订记录

> **对象契约**：类型=复核后修订记录；初衷=记录 N064 独立复核（1/1 轮 I1，`PARTIAL`）发现的逐项修订；职责=保留旧/新状态、依据与可比状态；边界=不改正式 `query.py`/网络/规范/历史/旧复核对象；复核预算 1/1 已用尽，修订后未追加第二轮独立复核，N064 工程/治理维持 `PARTIAL`，科学/经验 `SUPPORTED_LIMITED`（限定）不变。

## 1. 复核对象与依据

- 复核记录：`nodes/N064-network-validator-fault-injection/REVIEW.md#sha256:5bee8c22561c4ab961166ba503af1529016567a32c641c4637b0d51f0ba13269`（对象提交 `fb5faab3c51d7756ef0a2eb5e2609c725c605b80`）。
- 复核裁定：`PARTIAL`（无 BLOCKER/MAJOR；4 MINOR、3 NOTE；核心实验/预测/21 例结果/独立复现/保护文件/19+5 测试通过）。
- 复核预算：1/1 已用尽；修订后未再复核。

## 2. 逐项修订

1. **MINOR-1 叙述缩写哈希** → 更新后的 `RESULT.md`/`EXPERIMENT.md` 将 `7183b73a...`/`bca1a33e...`/`504fefa...` 统一为完整 40 位提交与 SHA；`PREREGISTRATION.md` 仅将叙述 `504fefa...` 改为完整 `504fefa42da4cf475f697a85061a17b52761998e`（旧 sha `324968280669f1b1f7b9dff3fab5b3bc004e58d4fcd9f9456a7865afd682aebd` → 新 sha `2f3ca49e024f06e9b1e6a64c7cc9d166b2411bea96994112cb6555502b34736a`；规则/预测/引用未变，旧版保留于 `e927180...` 与 git 历史）。
2. **MINOR-2 校验器未 fail-closed** → `run_network_fault_injection.py`（旧 sha `e278d39c9c9f58d2d334dd46ba1e8d943f25c5ff624704aedd63cff29364c3d3` → 新 sha `c435f95807499fae43bca854ec635114e044e80ca4549ddbeb427cf45df8b289`）新增 `EXPECTED_QUERY_SHA=bca1a33e71bbbcb51de728a40903fb482904c9510000d4a3ffd872cd6ea7405a` 并在运行前校验，工作树 `query.py` 不匹配即 `FAIL-CLOSED` 返回 2；`results.json` 新增 `validator_sha256`（新结果 sha `4ad5ce6a97df7a364e417976ab57779f90c77f751ba86b0e143263d4949c8b4c`，旧 `0c5e9a7f...` 保留）；21 例结果与干净基线逐例一致（重跑确认）。
3. **MINOR-3 V1–V3 级联口径** → `EXPERIMENT.md`/`RESULT.md` 明确：每例仅施加一个数据变异，但校验器错误可级联（V1 重复 id 同时悬空边/分支未知；V2 删 ROOT 同时 root_intent 不匹配/悬空端点；V3 悬空边同时 Q_DEF 不可达）；21/21 预测匹配结论不变。
4. **MINOR-4 CURRENT 范围/状态滞后** → 更新后的 `CURRENT.md` 第22行范围写为 N029–N064，科学节点状态行与状态表 N064 更新为最终 `PARTIAL`；README 同步 N064 `PARTIAL`。
5. **NOTE-5 V7 死代码** → 删除脚本未使用的 `h2` 行（实际翻转逻辑保留）；属实现清理，不改规则/结果。
6. **NOTE-6 源码推断 vs 注入实测** → `EXPERIMENT.md` 明确区分：V13/V14/V15–V21 为 21 例注入实测；`stopped_paths`/`verified_capabilities`/`prototype_capabilities` 引用及 `current_position.source_refs` 校验行为来自源码阅读推断，未逐一注入；结论仍限固定快照/21 类注入/当前 validate。
7. **NOTE-7 方法迁移/拒绝边界** → 保留现有定义（I1 给定条件下方法复用；不宣称 `MW-001 REUSED`/能力清单扩展/E6b/I2/自主闭环）；更新后的 `RESULT.md` 同步。
8. **旧/新 RESULT、EXPERIMENT 哈希**：旧 RESULT `fb5faab...:nodes/N064-network-validator-fault-injection/RESULT.md#sha256:e6ef540397ac15b9b7a68622506f46059a3bff5499cf22bacea1fc164bf79cce`；旧 EXPERIMENT `fb5faab...:.../EXPERIMENT.md#sha256:9e7d85c8ab5181b3a78dd0ca1f78937eef82208ae473266b0cb8252e3dc1c89f` → 新 `91e17fa79920243a6ff186679777e5c821ac02e357f3edc00238a8c07d6d2bdc`；旧/新结果见上。

## 3. 保留与复评

- 旧提交 `fb5faab...` 与旧文件保留于 git 历史；正式 `science/network/query.py` 未改（仍 `bca1a33e...`）、正式 `network.json` 未改（`7183b73a...`）、保护文件/网络/历史/子项目未改。
- 按 1/1 复核预算未追加第二轮独立复核；N064 工程/治理 `PARTIAL`，科学/经验 `SUPPORTED_LIMITED`（固定快照 `504fefa`/21 类单变量损坏/当前 validate；方法迁移为 I1 给定条件复用证据；非真实领域；不证明一般验证器安全性/`MW-001 REUSED`/能力清单扩展/E6b/I2/自主闭环）。
- 复评触发：后继新工作包（新预注册+新复核预算）可复核修订后文档或按 N064 结果执行 N065（修复 `validate` 漏检 9 类并做当前/历史快照回归；或明确限定校验范围）；本次修订不影响 N065 由 N064 阴性结果自然导出。
