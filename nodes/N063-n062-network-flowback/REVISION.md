# N063 复核后修订记录

> **对象契约**：类型=复核后修订记录；初衷=记录 N063 独立复核（1/1 轮 I1，`PARTIAL`）发现的逐项文档/入口修订；职责=保留旧/新状态、依据与可比状态；边界=不改网络/地图/测试/旧复核对象；复核预算 1/1 已用尽，修订后未追加第二轮独立复核，N063 工程/治理维持 `PARTIAL`，科学/经验 `N/A`。

## 1. 复核对象与依据

- 复核记录：`nodes/N063-n062-network-flowback/REVIEW.md#sha256:9576a3c46370b82a24812e6e3aeac258d1fe322328a3b4fd2d46017a2970f424`（对象提交 `49a67003d5e5099d5777d869aefdd494f2317497`）。
- 复核裁定：`PARTIAL`（无 BLOCKER/MAJOR；3 MINOR、1 NOTE；核心回流/哈希/旧记录/测试通过且实际复跑：validate 85/115/8、verify-capabilities 7/8 PASS、20 网络测试 OK、check_docs OK、5 工具测试 OK）。
- 复核预算：1/1 已用尽；本修订后未再复核。

## 2. 逐项修订（旧 `49a67003d5e5099d5777d869aefdd494f2317497` → 更新后的文档在收尾提交固定）

1. **MINOR-1 CURRENT 覆盖摘要滞后** → 更新后的 `CURRENT.md` 第22行地图范围含 N062 及 N063 回流；第48行 GAP-07 改 N001–N056 历史 + N058/N060/N062 研究节点覆盖、N062 由 N063 迁入；与 PROJECT_MAP 一致；旧版 `CURRENT.md#sha256:6fd16fa0...` 保留于 `49a6700`。
2. **MINOR-2 RESULT 陈旧标题** → 更新后的 `RESULT.md` §2 标题改为“实施摘要与固定引用”，删除“（产品提交待固定）”；旧 `RESULT.md#sha256:95c98609...` 保留。
3. **MINOR-3 叙述缩写** → `PREREGISTRATION.md`（旧 sha `5ed0d893df9886284e3634956248ad12cc8e1ee9c60c31530ad444e3d92d89b5` → 新 sha `2e5ac81c8ab83c53d478713ec9c173d03a250c119a457cb38800b6fc0136801a`）仅将叙述 `edc7f5a...` 改为完整 `edc7f5a0c2c8f85c9945e621199b270090e2ec4e`，规则/判据/引用未变；更新后的 `RESULT.md` 同步完整提交；旧版本保留于 git 历史（`eee4c20...`/`49a6700...`）。
4. **NOTE-4 CURRENT 状态措辞** → 更新后的 `CURRENT.md` 第61/132行与 README 统一为 N063 最终 `PARTIAL`（1/1 复核 PARTIAL，3 MINOR 修订未再复核，不签发 PASS；科学/经验 `N/A`）。
5. **旧/新 RESULT 哈希**：旧 `49a67003d5e5099d5777d869aefdd494f2317497:nodes/N063-n062-network-flowback/RESULT.md#sha256:95c98609653e962a676d36346bf042f26f7c54faf47d806221b154935b8bca8f`；新版在收尾提交固定。

## 3. 保留与复评

- 旧提交 `49a6700...`、旧 RESULT/CURRENT/README/PREREG 保留于 git 历史；network.json（`7183b73a...`）、PROJECT_MAP（`4df281df...`）、test_network（`20b55746...`）均未改；保护文件/历史/子项目未改。
- 按 1/1 复核预算未追加第二轮独立复核；N063 工程/治理 `PARTIAL`，科学/经验 `N/A`；N062 `PARTIAL/SUPPORTED_LIMITED`（限固定 8 快照/16 注入/候选规则；R7 仅窄；R9_STRONG 启发式；D7 一般语义未解决；规则未采纳；GAP-04 未关闭）；N058/N060/N061 不变；E6b `partial`；I2 `NOT EXECUTED/NOT SATISFIED`；MW-001 `RECORDED`；GAP-01 未开始。
- 复评触发：后继新工作包（新预注册+新复核预算）可复核修订后文档或按审计 §6 执行 C 线下一轮（R9_STRONG 伪造绕过、R7 误报、D7 一般语义、真实子模块扫描、跨仓库）、B 线 N056 复核、A 线缺口；发现新事实错误按 `GOVERNANCE.md` §6.2 再修订保留旧版。
