# N056 复核后修订记录

> **对象契约**：类型=复核后修订记录；初衷=记录 N056 独立复核（1/1 轮 I1，`PARTIAL`）发现的逐项修复；职责=保留旧/新状态、依据与可比状态；边界=不改旧提交/旧复核记录/旧包版本（git 历史保留）；复核预算 1/1 已用尽，修订后未追加第二轮独立复核，N056 工程/治理维持 `PARTIAL`。

## 1. 复核对象与依据

- 复核记录：`nodes/N056-i2-package-revision/REVIEW.md#sha256:e5c9e66523510bb35f75ee85c5dafd5d119f41e4d755ee2131324765fd156259`（对象提交 `aaa4708d6f04b699bec3dae0e2b6fde75f6eaddb`）。
- 复核裁定：`PARTIAL`（3 MAJOR、3 MINOR、1 NOTE；核心实现与验证链通过）。
- 复核预算：1/1 已用尽；本修订后未再复核。

## 2. 逐项修订（旧 `9414aacdbaa4af8156ccc9c7f99b1b65257dd761` → 新本提交）

1. **MAJOR-1 RESULT view 证据引用不完整** → 更新后的 `RESULT.md` 使用完整 40 位 commit + `nodes/N056-i2-package-revision/` 路径 + 64 位 SHA-256；不再省略 commit/路径。
2. **MAJOR-2 路径/文档名 token 声明与实现不符** →
   - `build_package.py`：`PATH_TOKEN_PAT` 增加 `network/`；新增 `DOC_TOKEN_PAT`（`PROJECT_MAP|README|CURRENT|HANDOFF|GOVERNANCE|STRUCTURE|CHARTER|RUBRIC|PROTOCOL` → `[DOC]`），在 `strip_path_tokens` 应用于全部 view 字符串；
   - `validate_view`：新增 `network/` 与 9 个文档名 token 检查；
   - manifest 新增 `view_path_token_scan`（四 view 的 `nodes/`,`handoffs/`,`science/`,`tools/`,`network/`,`.py` 均 0；`[PATH]` 6、`[DOC]` baseline/v1/v3 13、v2 11）。
   - 新 view SHA：baseline `b9a5660983ff540e0b992ee1360f0be05ee9e1d073fd35d050ec0fe9b326dafa`、v1 `05f024fb55ed92b7a190d474555cfe895efcbd54b57c3b1d45a287b5ea798d33`、v2 `5b94d0f8b0811d4eb9a3c7d57a2ec59fcf1cb3a511b9f86242cd3ce6c5724104`、v3 `77893b8022067ee60ed13933dc5412cffe993aa13594067834fca656d070edac`；full 不变（baseline `c0ce622c...ce3a`、v1 `f0346d28...1456`、v2 `57cf64e2...1c2`、v3 `bda10bca...2873`）。
3. **MAJOR-3 V2 逐字段边界缺状态/结果字段与分支元数据** →
   - manifest 新增 `v2_residual_field_scan`：75/75 节点有 `status`，57 节点有非空 `scientific_status`/`engineering_status`（`SUPPORTED_LIMITED` 14、`N/A` 36、`INCONCLUSIVE` 4、`REFUTED` 2、`SUPPORTED` 1；`PASS` 44、`PARTIAL` 13；`status` 值分布全表）、8/8 分支保留 `title`/`status`/`origin_refs`/`node_refs`、`root_intent`/`root_statement` 实际值；
   - `SEMANTIC_BOUNDARY.md` 逐字段列出 §1.2 状态/结果字段、§1.3 分支元数据（含 `B_PROTO` 标题/`returned_limited`/`origin_refs:["Q_MASKED_A"]`）、§1.4 根目标差异，并在 §4 要求独立复核直接核对实际 JSON；`PROTOCOL.md` 同步残余清单。
4. **MINOR-4 `v2_residual_scan` 覆盖不足** → manifest 新增 `能力` 22、`拓扑` 0、`根目标` 2（并保留全部原 13 项：原型 25、自修订 8、思维 10、方法/问题选择 8、CAP_N034/N035/N037/N038 各 3、N034 20/N035 17/N037 17/N038 18、持续实现科学演化 1）；`SEMANTIC_BOUNDARY.md` 说明“拓扑”文本 0 命中的同时图拓扑/ID/边仍保留。
5. **MINOR-5 RESULT “fail-open” 笔误** → 更新后的 `RESULT.md` 更正为 fail-closed。
6. **MINOR-6 构建脚本注释与实现不符** → docstring 改为 N056 目录并注明源 SHA fail-closed；`scrub_v2_text` 注释改为如实描述 `root_intent` 仅遮罩 token `自主`、`ROOT.statement` 整句 `[MASKED]`。
7. **NOTE-7 stale provenance** → manifest `source_commit_hint` 改为 `6cc060cd0ec0fb8da8c6558c6b772610971d3273`（与 N056 固定源提交一致；源网络 SHA 仍 `c0ce622c...ce3a`）；RUBRIC 头部改为 N056 修订包。

## 3. 复算与验证

- 重建命令 `python3 -B nodes/N056-i2-package-revision/build_package.py` → 4 full validate 0、4 view 0 errors、failures []、manifest SHA `463c051f7632a2aea9c48b0c7bb5c17956f333cc898ee425331dac7b189b9a2b`；新共享文件 SHA：build_package.py `ef59e54fe5be3cf44d610c4448d4193237fd737b4b23ada6e4c386bed53abbae`、SEMANTIC_BOUNDARY `d1daa8b2a21e0d835fa813b0ef15ca2604dcd2aa70d8a084dc462a263ed94005`、RUBRIC `6a8234855cc0a84151f3db0a7cc86eae51f36ba47daee469db34cbf1f9481979`、PROTOCOL `e280af580981cdaed6d27f23c6616278c1cf14a472e8b9c3ef6f756f0d9d14c5`、TASK `ed095fdd4158647013cbf96dd022b87f2ac78920f8db9663e55784926f768a80`。
- 临时 `/tmp` 漂移测试 → `rc=2`、`FAIL-CLOSED`、`NO_PACKAGE_WRITTEN`。
- `tools/check_docs.py` OK；`tools.test_check_docs` 5 OK；`query.py validate` OK（75/103/8）；`science.network.test_network` 16 OK。
- 旧 `aaa4708d...`/`9414aac...` 版本保留于 git 历史；N055 旧包、正式网络/地图/规范/历史/子项目/handoff 未改；I2 未执行。

## 4. 保留与复评

- 按预注册 1/1 复核预算未追加第二轮独立复核；N056 工程/治理维持 `PARTIAL`，不签发 PASS；科学/经验 `N/A`；I2 仍 `NOT EXECUTED/NOT SATISFIED`；E6b `partial`。
- 复评触发：后继工作包（新预注册+新复核预算）可对修订后 `463c051f...` manifest 及 `5b94d0f8...` V2 view 做独立字段级复核；或发现新残余线索/规则矛盾时按 `GOVERNANCE.md` §6.2 再次修订并保留旧版；不得把本修订当作已复核通过。
