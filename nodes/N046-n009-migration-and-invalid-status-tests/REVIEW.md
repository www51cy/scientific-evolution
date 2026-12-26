# N046 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N046 N009 迁移与非法状态字段测试；职责=记录范围、裁定、非阻塞注记、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N046 起草/实施，未写入仓库文件；仅只读 git/文件查询、哈希重算与指定验证命令，测试/探针仅使用临时/`/tmp`）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 源提交：`f0b7d18fdb3346f31ca0f289b96ea087098b4212`。
- 预注册提交：`27b2017a73029532e20a1e875c9867c2e1b2cd41`。
- 产品/工程提交：`56b5e1a74a1b2a7eae7b5b8422ca256fa71ee806`。
- 结果/待复核提交：`79c8d20a32c1f0b24f656dbd5dbf65192b58da6b`。
- 复核轮次：1 / 1（预注册预算上限）。

## 2. 总体裁定

- **工程/治理：`PASS`**（限定范围：仅 N009 单节点最小迁移、N044 历史残留核验记录、非法状态字段自动化测试；无阻塞）。
- **科学/经验：`N/A`**（迁移/测试/治理补强节点，未产生新经验主张）。

## 3. 阻塞问题

无。

## 4. 非阻塞注记

1. **叙述性短哈希**：N046 `RESULT.md` 有 `（f7a1fa1...）`、`（89dbbc7...）`，`PREREGISTRATION.md` 引用 N045 REVIEW 未附完整 `commit:path#sha256`；正式产物引用均为完整 40 位 + 64 位 SHA-256 且重算匹配，属叙述性短写，非最终证据引用；建议后续补全 N044 RESULT/PROPOSAL 的完整引用。
2. **N044 残留表述略压缩**：RESULT 与 PREREG“摘要仍写缺 N009/仅结果节点”实际为 N044 RESULT 第 23 行缺口清单未列 N009 且仍写“N034/N035 仅有结果节点”；N044 STATUS 第 19/29/42 行仍使用 `N026` 简称；实质结论正确，建议措辞更精确。
3. **README 版本措辞**：`science/network/README.md` 第 24 行仍写“状态语义（N045 最小实施，meta.version=0.3）”，当前 `meta.version=0.4`；可理解为 N045 引入版本，但建议注明当前版本或改为历史说明。
4. **入口状态措辞**：预复核 `CURRENT.md`/`README.md` 仍写 N046“实施中”，状态表为 `PENDING`；closure 更新。
5. **模板字段**：PREREG 缺显式“核心判断”小节；RESULT §11“维持暂定”未完整写出“会改变判断的观察/反例与复评触发”（部分覆盖于 §8/§5）；方法继承、线继承、复核预算齐全。
6. **REPORTED 因果措辞**：`C_GOV --informs--> N009` reason 写“由会话执行错误/委方指出触发（REPORTED）”，已明确标 `REPORTED`、RESULT §5 说明未作固定外部原件；不构成把外部观察写成确认因果，可考虑与 N032 边一致补“候选，非单一因果”。

## 5. 已核验命令与结果摘要

- 固定引用重算匹配：N009 在 `f7a1fa1...` 的 PREREG/RESULT/REVIEW hash 与 `network.json` `source_refs` 一致；N046 PREREG `d3da01b4...`、network `fd27d1f2...`、test_network `3488bb25...`、两份 README 哈希均匹配；PREREG 引用的 N045 RESULT `2af2fa4f...`、N044 GAP_AUDIT `e2d7eedf...` 匹配。
- **N009 迁移**：`kind=conclusion`、旧 `status=completed`、`engineering_status=PASS`、`scientific_status=N/A`、`scope` 与固定 N009 RESULT §7 一致；`C_GOV --informs--> N009`、`N009 --returns_to--> C_GOV` 有固定依据；`B_OPEN`（`returned`、origin `C_GOV`、node `N009`）结构合理。
- **计数与不变性**：旧 48 节点/63 边/7 分支/30 有状态字段节点/7 能力/8 探针 → 新 49/65/8/31/7/8；仅新增 N009/2 边/1 分支；其余 48 节点（含旧 status）、63 边、7 分支、能力节点/探针逐项一致；仅允许的 `meta.version` 0.3→0.4、`meta.note`、`known_gaps`（移除 N009）与 `current_position.summary` 变化。
- **保护范围**：`git diff --name-status f0b7d18..79c8d20` 仅 8 个文件（CURRENT、README、science/README、science/network/{README,network.json,test_network.py}、N046 两文档）；CHARTER/DEFINITION/GOVERNANCE/STRUCTURE/AGENTS/BASELINE/PROJECT_MAP/HANDOFF、历史节点、N044/N045 产物、子项目均未改；`query.py` 未改。
- **非法状态字段测试**：`test_invalid_status_fields_rejected` 使用临时副本注入 `engineering_status=BOGUS`、`scientific_status=BOGUS`、`scope=123`，分别断言非零退出与对应 stderr；复核复现 rc=1 与错误文本；测试后工作区干净，未改正式文件。
- **N044 历史残留**：仅记录、未改 N044 文件；残留内容确在。
- **裁定与边界**：复核前状态 `PENDING`；E6b `partial`、GAP-01 未开始、N041 `INCONCLUSIVE`、MW-001 `RECORDED` 未升级；RESULT/README 明确迁移/测试不构成科学能力或完整历史。
- 命令：`check_docs` OK（rc=0）；`tools.test_check_docs` 5 tests OK；`query.py validate` OK（49 节点/65 边/8 分支）；`verify-capabilities` 7 能力/8 探针全 PASS；`test_network` 12 tests OK；`path --to N009`、`branches`、`node --id N009`、`position`、`path --to N042` 均正常。

## 6. 复核边界声明

本次复核为 **I1 级独立上下文只读 AI 复核**：未参与 N046 起草/实施，未写入仓库文件；仅执行只读 git/文件查询、哈希重算与指定验证命令。不是 I2 级无前史远端窗口审计，也不是外部人类/第三方审计；哈希与测试通过仅证明内容/版本一致与工程检查通过，不证明历史完整性、真实科学结论或科学演化能力。
