# N062 复核后修订记录

> **对象契约**：类型=复核后修订记录；初衷=记录 N062 独立复核（1/1 轮 I1，`PARTIAL`）发现的逐项文档/入口修订；职责=保留旧/新状态、依据与可比状态；边界=不改脚本/`results.json`/预注册/旧复核对象；复核预算 1/1 已用尽，修订后未追加第二轮独立复核，N062 工程/治理维持 `PARTIAL`，科学/经验 `SUPPORTED_LIMITED`（限定）不变。

## 1. 复核对象与依据

- 复核记录：`nodes/N062-q-gap04-boundaries-study/REVIEW.md#sha256:86c4bc5d5e2bd5a61c7bced552e05835e58985b4929c91a0b506d6a46dcadfbd`（对象提交 `2f2d356f8c86762169050f3c46057be01a2c80eb`）。
- 复核裁定：`PARTIAL`（无 BLOCKER/MAJOR；3 MINOR、2 NOTE；核心实验独立复现 `results.json` `600acea6...` 逐字节一致、H1–H6 与预注册一致、保护文件未改、19+5 测试通过）。
- 复核预算：1/1 已用尽；本修订后未再复核。

## 2. 逐项修订（旧 `2f2d356f8c86762169050f3c46057be01a2c80eb` → 更新后的 `RESULT.md`/`CURRENT.md` 在收尾提交固定）

1. **MINOR-1 RESULT §2 陈旧标题** → 更新后的 `RESULT.md` §2 标题改为“实验与结果”，删除“（产品提交待固定）”；旧版 `RESULT.md#sha256:625c6052...` 保留于 `2f2d356...`。
2. **MINOR-2 CURRENT GAP-07 漏记 N062** → 更新后的 `CURRENT.md` GAP-07 改为 C 线完成 N058/N060/N062 三轮给定条件下研究并回流（N062 `SUPPORTED_LIMITED` 限固定 8 快照/16 注入/候选规则；R7 仅窄矛盾；R9_STRONG 仍启发式；D7 一般语义未解决；规则未采纳；GAP-04 未关闭），与事实表/GAP-04 一致。
3. **MINOR-3 CURRENT 节点范围/状态滞后** → 更新后的 `CURRENT.md` 第22行节点范围写为 N001–N026、N029–N062；科学节点状态行与状态表 N062 更新为最终 `PARTIAL`（1/1 复核 PARTIAL，3 MINOR 修订未再复核，不签发 PASS；科学 `SUPPORTED_LIMITED` 限域）；README N062 行同步 `PARTIAL`。
4. **NOTE-4 R7_CLAIM 泛化风险 / NOTE-5 R6_PARSE 过滤/子模块版本** → 不改脚本/结果/规则（保持 `results.json` 哈希与预注册一致性）；在更新后的 `EXPERIMENT.md`/`RESULT.md` 记录限制：R7 仅窄“全 PASS 声明 vs 非 PASS 状态行”启发式（要求集合语义、避免 PASS 行含说明词误命中、需更大语料误报评估）；R6_PARSE 含 README/CHARTER token 过滤仅为实现细化；独立复现依赖 `scientific_evolution_pilot` 子模块 git 历史，结果未记录子模块提交号，后续可补。
5. **旧/新 RESULT 哈希**：旧 `2f2d356f8c86762169050f3c46057be01a2c80eb:nodes/N062-q-gap04-boundaries-study/RESULT.md#sha256:625c60521873492eb28113f91e8498b88361be8cb5137829d4a71dee3b24866a`；新版在收尾提交固定。

## 3. 保留与复评

- 旧提交 `2f2d356...`、旧 RESULT/CURRENT/README 保留于 git 历史；`run_boundaries_study.py`（`60700e2b...`）、`results.json`（`600acea6...`）、`EXPERIMENT.md` 原内容（除补记限制说明）、预注册均未改；保护文件/网络/历史/子项目未改。
- 按 1/1 复核预算未追加第二轮独立复核；N062 工程/治理 `PARTIAL`，科学/经验 `SUPPORTED_LIMITED`（仅固定 8 快照/16 注入/候选原型规则；R7 仅窄矛盾；R9_STRONG 仍启发式；一般 D7 未解决；非真实领域、不证明 E6b/I2/自主闭环）；候选规则未采纳、不改 `tools/check_docs.py`/BASELINE、GAP-04 未关闭；N058 `PARTIAL/REFUTED`、N059 `PARTIAL`、N060 `PARTIAL/SUPPORTED_LIMITED`、N061 `PARTIAL` 不变。
- 复评触发：后继新工作包（新预注册+新复核预算）可复核修订后文档或按审计 §6 执行 N062 网络回流（N063）、C 线下一轮（R9_STRONG 伪造 64hex/链接绕过、R7 误报/覆盖、D7 一般语义、真实子模块扫描、更大样本/跨仓库）、B 线 N056 复核、A 线缺口；发现新事实错误按 `GOVERNANCE.md` §6.2 再修订保留旧版。
