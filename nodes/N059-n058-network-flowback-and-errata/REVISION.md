# N059 复核后修订记录

> **对象契约**：类型=复核后修订记录；初衷=记录 N059 独立复核（1/1 轮 I1，`PARTIAL`）发现的逐项文档/口径修订；职责=保留旧/新状态、依据与可比状态；边界=不改网络/地图/ERRATA/预注册规则/旧复核对象；复核预算 1/1 已用尽，修订后未追加第二轮独立复核，N059 工程/治理维持 `PARTIAL`，科学/经验 `N/A`。

## 1. 复核对象与依据

- 复核记录：`nodes/N059-n058-network-flowback-and-errata/REVIEW.md#sha256:43700ab1641704f138aebae0a7c9272bb90b823623697ab91a9906bdf8efc774`（对象提交 `00a8e90f88550d9ccdc34642a0c20c1626097579`）。
- 复核裁定：`PARTIAL`（无 BLOCKER/MAJOR；2 MINOR、4 NOTE；核心回流/哈希/测试/ERRATA 通过且实际复跑：validate 83/111/8、verify-capabilities 7/8 PASS、18 网络测试 OK、check_docs OK、5 工具测试 OK）。
- 复核预算：1/1 已用尽；本修订后未再复核。

## 2. 逐项修订（旧 `00a8e90f88550d9ccdc34642a0c20c1626097579` → 更新后的 `RESULT.md` 在收尾提交中固定）

1. **MINOR-1 RESULT §7 修订记录矛盾** → 更新后的 `RESULT.md` §7 改为如实记录：预注册哈希引用订正（`49576ff...`→`76853d7...`，仅改 PROJECT_MAP 引用，旧版保留）、N058 勘误新增、复核后文档/口径修订见本记录；不再写“修订记录：无/预注册未改”。
2. **MINOR-2 RESULT §2 陈旧标题** → 更新后的 `RESULT.md` §2 标题改为“实施摘要与固定引用”，删除“（产品提交待固定）”。
3. **NOTE-3 §3 “待复跑”注记** → 更新后的 `RESULT.md` §3 注明独立复核已实际复跑全部校验/测试通过（见 REVIEW §4），保留原待办记录作为历史说明，不静默覆盖。
4. **NOTE-4 笔误“出处处”** → 更正为“出处”。
5. **NOTE-5 叙述缩写** → 更新后的 `RESULT.md` 将叙述中的 `b2c851e...` 等缩写统一为完整 40 位提交 `b2c851e00fd0350134be59523d099274d7043f26`（正式证据引用保持完整 commit+path+SHA）；预注册旧文本保留于 git 历史（未再改预注册，避免新增修订）。
6. **NOTE-6 Q_GAP04 `open_partial` 语义** → 不改网络字段（与文档无冲突、下一轮未执行已注明）；在更新后的 `RESULT.md`/当前入口保留“下一轮未执行”限定；不采纳 R9、不关闭 GAP-04。
7. **旧/新哈希**：旧 RESULT `00a8e90f88550d9ccdc34642a0c20c1626097579:nodes/N059-n058-network-flowback-and-errata/RESULT.md#sha256:f79ac660e3cc8709c85ebb99daac304d2f7735d8bcbfed5c52867f6214aa2356`；旧版保留于提交 `00a8e90...` 与 git 历史；新 RESULT 在收尾提交中固定由 README/CURRENT/RESULT 自身及后续引用核验。

## 3. 保留与复评

- 旧提交 `00a8e90...`、旧 RESULT、旧复核对象保留；network.json（`ad3434b...` 中的 `d745687b...`）、PROJECT_MAP、ERRATA、预注册文件均未改；保护文件/历史/子项目未改。
- 按 1/1 复核预算未追加第二轮独立复核；N059 工程/治理 `PARTIAL`，科学/经验 `N/A`；不改变 N058 `PARTIAL/REFUTED`、E6b `partial`、I2 `NOT EXECUTED/NOT SATISFIED`、MW-001 `RECORDED`、GAP-04 开放、GAP-01 未开始。
- 复评触发：后继新工作包（新预注册+新复核预算）可复核修订后的 N059 文档或进入 Q_GAP04 下一轮 C 线研究/B 线复核；发现新事实错误按 `GOVERNANCE.md` §6.2 再修订保留旧版。
- 远端推进说明：复核对象为 `00a8e90...`；远端审计归档提交 `291656e`/`f26e30c`/`2984dac`（仅新增 `handoffs/20261226-n058-n059-audit-and-next-step.md` 与导航）晚于对象，不改变本节点工程产物；本记录与收尾提交引用固定提交号。
