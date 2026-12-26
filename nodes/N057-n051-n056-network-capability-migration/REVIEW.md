# N057 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N057（A 线 N051–N056 网络/地图迁移与能力继承审计）；职责=记录范围、裁定、发现、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N057 起草/实施，未写入仓库文件；只读检查/哈希重算/运行只读检查命令）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 复核提交（对象）：`b078ba0cd8859f4d97e2da747dc7f92a9d511960`。
- 预注册提交：`c693c43d8f4bb02e65cd2b6eab8667a690c4f98e`。
- 产品提交：`795c38f336a2336a869a4dedaee7cdb19895b8b8`。
- 源提交：`76096c1b08003c6023470e047267de593b94e7ef`。
- 复核轮次：1 / 1（预注册预算上限；预算已用尽）。

## 2. 总体裁定（被复核版本）

- **工程/治理：`PARTIAL`**（核心迁移工程结果通过：81 节点/109 边/8 分支/7 能力/8 探针、旧 75 节点/103 边/旧 status/能力节点不变、18 条节点 source_refs 哈希与 `76096c1...` 一致、20 条 current_position refs 有效、地图/测试/校验/保护文件均通过、外部裁决已归档并逐条评估、未冒充 I2/E6b/科学能力；但存在 2 项 MAJOR 与 3 项 MINOR/NOTE 需修订）。
- **科学/经验：`N/A`**（迁移/审计节点，不产生新经验主张；I2 未执行、E6b 仍 `partial`）。

## 3. 发现

1. **[MAJOR] 能力继承审计/RESULT 关于“是否调用实验脚本”的绝对否定与固定记录矛盾**
   - `795c38f336a2336a869a4dedaee7cdb19895b8b8:nodes/N057-n051-n056-network-capability-migration/CAPABILITY_INHERITANCE_N051_N056.md#sha256:a14340bae1c549724fd6346b523a95be3a5415b25441f2bda750b3bab9c264ec` 第16行（N051“无实验脚本调用”）、第29行（“N051–N056 未调用 `CAP_N026`/`CAP_N039`/`CAP_N034`/`CAP_N035`/`CAP_N037`/`CAP_N038` 任何实验脚本”）；`b078ba0cd8859f4d97e2da747dc7f92a9d511960:nodes/N057-n051-n056-network-capability-migration/RESULT.md#sha256:33adf7a5364033d3de3617569b6aa7f30a9676a258eda74546710ee7cbcdd428` 第21行（“未调用 CAP_N026/N039/N034/N035/N037/N038 或模型”）。
   - 反证：N051 RESULT 第27行、N052 RESULT 第30行记录 `query.py verify-capabilities → 7 能力/8 探针全 PASS`（`76096c1b08003c6023470e047267de593b94e7ef:nodes/N051-recent-n048-n050-network-map-migration/RESULT.md#sha256:2d8475df1a4d2cd0029b3fda1f1e179c696275b7373fe2b81a972f6ccabe8036`、`...:nodes/N052-return-flow-data-quality-and-i2-handoff/RESULT.md#sha256:9664341a05984ad9344dd318da12ca03b2d9801ad2827f71182ad78f137e43e8`）；`76096c1b08003c6023470e047267de593b94e7ef:science/network/query.py#sha256:bca1a33e71bbbcb51de728a40903fb482904c9510000d4a3ffd872cd6ea7405a` 第217–240行显示 `verify-capabilities` 对每个能力节点 `probe_commands` 执行 subprocess，实际执行了 6 个实验/原型脚本及 `CAP_CHECKER`。属反向少记；应改为“仅 N051/N052 经 verify-capabilities 执行探针校验可用性（输出 /tmp，未用于科学/实验结论）；未发生能力继承/跨问题复用”。
2. **[MAJOR] 预注册 18 条节点证据引用未用完整 commit+路径**
   - `c693c43d8f4bb02e65cd2b6eab8667a690c4f98e:nodes/N057-n051-n056-network-capability-migration/PREREGISTRATION.md#sha256:1741cd9eb6fb771b54b8ef99769facb22a3b003b88992655addd3962d28ae327` 第12–17行使用 `...:nodes/...`、`.../RESULT.md#sha256:...` 等省略形式；18 个 SHA 均与 `76096c1...` 实际文件匹配，但不符合 `AGENTS.md` §5、`GOVERNANCE.md` §4.1/§4.1.1（与 N056 REVIEW MAJOR-1 同类）。修订须保留旧记录并记录修订依据。
3. **[MINOR] 网络已知缺口笔误与摘要弱化限域事实**
   - `b078ba0cd8859f4d97e2da747dc7f92a9d511960:science/network/network.json#sha256:2809e3d3a1629dc7a62e9008093d3ba7a1a8c512c305b1d5256b84a71200b3bf` 第9行“无无前史窗口/目标敏感验证”笔误；`current_position.summary` 未再显式保留 N049 `INCONCLUSIVE`/N050 限 I1 `SUPPORTED`（虽 known_gaps/节点/refs 仍保留）。
4. **[MINOR] PROJECT_MAP 关系引用章节错误与多出未在预注册列明的审计关系行**
   - `795c38f336a2336a869a4dedaee7cdb19895b8b8:PROJECT_MAP.md#sha256:3dc7ff866035626e8fcabd4c678712c1b195db87b0f1e053233b5a241f1fd051` 第77行 `N050 → N051` 引 `N050 RESULT.md §8`，实际下一步在 §9（`76096c1...:nodes/N050-e6b-strict-open-generation-replication/RESULT.md#sha256:d1a01269decbd2ebbe123d8348fc8d7ed7e2885bffc30a5d9e67bb863323146c` 第71–75行）；第83行多出 `N051–N056` 能力继承审计关系行（预注册 §2.5 仅列 6 条边，该行非网络边）。
5. **[MINOR/NOTE] RESULT/审计文档残留措辞**
   - `b078ba0...:nodes/N057-.../RESULT.md#sha256:33adf7...` 第13行“固定引用（产品提交待固定）”未改；第23行 README/CURRENT 无固定 commit/path/SHA；第16行、预注册第34行、能力审计第38行仍含缩写或间接引用；第28–30行“待最终复跑”措辞滞后。

## 4. 已核验命令与结果摘要

- 工作区 `HEAD=b078ba0cd8859f4d97e2da747dc7f92a9d511960`，`git status` clean。
- `git diff --name-status 76096c1b08003c6023470e047267de593b94e7ef..b078ba0cd8859f4d97e2da747dc7f92a9d511960` 恰为 11 个允许文件；CHARTER/DEFINITION/GOVERNANCE/BASELINE/STRUCTURE/AGENTS/HANDOFF、N055/N056 包、handoffs、子项目 diff 为空。
- `b078ba0...:science/network/network.json`（sha256 `2809e3d3...`）：81 节点/109 边/8 分支/7 能力/8 探针；旧 75 节点/103 边、非 B_MAIN 分支、能力节点/探针不变；B_MAIN 追加 N051–N056；新增 6 条 `derives` 链；`meta.version=0.9`；无重复 ID/边。
- 18 条节点 source_refs 全部按 `76096c1...` 实际文件匹配；current_position.source_refs 20 条均为完整 `40hex:path#sha256:64hex` 且哈希匹配。
- RESULT/审计哈希均核对通过：network `2809e3...`、PROJECT_MAP `3dc7ff...`、test_network `710a7b...`、README `e662e7...`/`8cd4f8...`、capability `a14340...`、prereg `1741cd...`、input `35e3b6...`。
- `python3 -B science/network/query.py validate` → `OK: network valid (81 nodes, 109 edges, 8 branches)`；`verify-capabilities` → 7 能力/8 探针全 PASS；`science.network.test_network` 17 tests OK；`tools/check_docs.py` OK；`tools.test_check_docs` 5 tests OK。
- CLI 抽查：`path --to N056` 全链；`node --id N053/N055/N056` 字段/状态正确；`branches` B_MAIN refs 正确；`position` 摘要正确（含笔误）。

## 5. 残余风险与后续

- 修订 Finding 1/2 须保留旧记录并按 `GOVERNANCE.md` §6.2 记录修订前后状态（预注册不宜静默重写，应提供修订记录）。
- N055 `build_package.py` 无源 SHA fail-closed，若在 N057 后 HEAD 重跑会用 81 节点网络覆盖 N055 固定包；N056 build 硬编码旧源 SHA 在 HEAD 会 fail-closed（符合设计）；复现须固定到旧提交，后续文档应提醒。
- 外部裁决原文仅能核对仓库归档内容与结构，无法与用户原始粘贴逐字外部比对。
- Finding 3–5 修后可显著改善严谨性；核心拓扑/哈希/测试/状态边界均成立。

## 6. 复核后修订记录（构造窗口）

- 构造窗口已在后续修订提交中逐项修复：能力继承审计/RESULT 更正为“仅 N051/N052 经 verify-capabilities 实际执行探针校验可用性（输出 /tmp，未用于科学/实验结论），无能力继承/跨问题复用”；预注册 18 条引用扩展为完整 commit+path+SHA（旧提交保留）；网络 known_gaps 笔误与摘要限域事实修正；PROJECT_MAP 引用 §9 并移除多出关系行（审计信息保留于 §3.2）；RESULT/文档措辞与固定引用补齐（见 `REVISION.md`）。按预注册 1/1 预算未追加第二轮独立复核，N057 工程/治理维持 `PARTIAL`，不签发 PASS；旧提交/旧复核对象保留。

## 7. 复核边界声明

本复核为 **I1 级独立上下文只读 AI 复核**：未参与 N057 起草/预注册/实施；未写入或修改仓库文件；未执行 I2/模型会话/C 线；不是 I2 验证，也不是外部人类审计。工程/治理裁定仅针对固定提交 `b078ba0cd8859f4d97e2da747dc7f92a9d511960` 范围；科学/经验结论不成立，I2 仍未执行/未满足。
