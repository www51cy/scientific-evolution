# N067 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N067（科研经理角色级科研继承/增量准入判据）；职责=记录范围、裁定、发现、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N067 起草/实施；只读检查/哈希重算/实际运行校验与测试；未修改/提交/推送仓库文件）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 复核提交（对象）：`4604eacae3011347cc837f0f022b0ec9340717cc`。
- 预注册提交：`267e645d2fb109c24d33dc29f32d3be54efc6e84`；产品提交：`a1c9ae2a1b38f06530b1f21545c83ddad7db547f`；固定源提交：`30594f7371e80eaa3e0fdf15c27410ee776f83b8`。
- 复核轮次：1 / 1（预注册预算上限；预算已用尽）。

## 2. 总体裁定（被复核版本）

- **工程/治理：`PARTIAL`**（4 MINOR、2 NOTE；实质内容满足委方反馈、角色卡只回链不复制规范、保护文件未改、四项检查全部通过；但存在关系类型出处误引、RESULT 过时标题、PREREG 叙述短哈希、CURRENT 状态措辞不一致及重复表述等）。
- **科学/经验：`N/A`**（规范/角色定义节点，不产生新经验主张）。

## 3. 发现

1. **[MINOR] AGENTS.md 关系类型出处误引**：`4604eac...:AGENTS.md#sha256:8c964bf6c0f53d0f557818413a005cc640a3aee0af659aa0a7426aa774d5e07f` 第29行写“按 `GOVERNANCE.md` 关系类型”，但 E/D/I/N 关系定义实际在 `PROJECT_MAP.md` §3（`4604eac...:PROJECT_MAP.md#sha256:9f66d67facb53451226f4351dfcd3fc72fe0a498dc083433192cb6c374b2da4b` 第31–35行）；N067 PREREG 第20行重复同一误引。
2. **[MINOR] RESULT §2 标题残留“（产品提交待固定）”**：`4604eac...:nodes/N067-research-manager-inheritance-criteria/RESULT.md#sha256:b5df59f11b7b1e08189a0663cdcf0323a5be0ceda2a3cc1b1ce46b54d4dd61da` 第12行，第9行已固定产品提交 `a1c9ae2a...`；与 N066 同类。
3. **[MINOR] PREREG 第10行叙述短哈希 `30594f...`**：`4604eac...:nodes/N067-research-manager-inheritance-criteria/PREREGISTRATION.md#sha256:cc2d1bff34e7aee0d2bdb53270e4f984521aa05463703cb6b3d9c59d08de30a5`；正式引用完整匹配但叙述应改完整 commit。
4. **[MINOR] CURRENT 第62行“N067 实施中”与 PENDING 不一致**：`4604eac...:CURRENT.md#sha256:5a4587287ed29277f6d7854ab4d730013f78f7728a422ec9001b9b69421176a4` 第62行 vs 第137行/README 第89行 `PENDING`。
5. **[NOTE] 外部输入未附文件哈希**：N067 PREREG 第7行记录 `/root/chatgpt_asm/AGENTS.md` 与日期，但未附 SHA；实际当前 SHA `6c0ea4e2fd66cf4fb9e22b74c7e586cb5b68340c3069bd60129277259c93f46b`（与 README 上游记录一致），可追溯但建议补哈希。
6. **[NOTE] 方法资产继承条文与既有 AGENTS 重复**：新节第31行与既有 AGENTS 第43行“科研方法继承”实质重复；内容一致无矛盾但有漂移风险；另五问与模板九问关系未显式说明，易被理解成新增平行表格/门禁。

## 4. 已核验命令与结果摘要

- `HEAD=4604eac...`，工作树 clean；提交链 `30594f7→267e645→a1c9ae2→4604eac`，预注册先于产品。
- 变更范围 `30594f7..4604eac` 仅 6 文件：AGENTS.md、bots/research-manager.md、README.md、CURRENT.md、N067 PREREG/RESULT；CHARTER/DEFINITION/GOVERNANCE/HANDOFF/BASELINE/STRUCTURE/network.json/tools/handoffs/历史节点/子项目无差异。
- 哈希核验：6 条正式引用全部匹配（`30594f...:AGENTS.md` `6e77337d...`、`bots/research-manager.md` `ed75192a...`、`bots/README.md` `cabd3035...`；N067 PREREG `cc2d1bff...`；`a1c9ae2...:AGENTS.md` `8c964bf6...`、`bots/research-manager.md` `1ebaa318...`）；无 `PRODUCT_COMMIT_PLACEHOLDER`。
- `python3 -B tools/check_docs.py` OK；`tools.test_check_docs` 5 OK；`query.py validate` OK(85/115/8)；`science.network.test_network` 20 OK。
- 内容：`bots/research-manager.md` 无项目特定 E6b/I2/A-B-C/GAP/MW-001 具体条款，仅回链 AGENTS 新节；AGENTS 新节标明暂定可修订、外部参考非权威、不改裁定/权限/预算、不建平台/表格；五问与外部 §58 对应；CURRENT 范围含 N067；README/CURRENT 无重复 N067 状态行。

## 5. 残余风险与后续

- 修订 Finding 1–4 并处理 NOTE：修正关系类型出处（`PROJECT_MAP.md` §3 + `GOVERNANCE.md` §6.3 证据规则）；RESULT 标题；PREREG 叙述完整 commit 并补外部 `chatgpt_asm/AGENTS.md` SHA；CURRENT 状态最终；将五问与 `templates/NODE.md` 九问关系写明（不另建表/字段/流程；填满模板/流程闭合不得替代五问实质回答）；移除与既有 AGENTS “科研方法继承”重复的条文，改为回链。
- 角色卡/五问实际执行效果待后续节点/审计检验；可在后续工具节点把“产品提交待固定”等加入 `STALE_MARKERS`（本节点不改工具）。

## 6. 复核后修订记录（构造窗口）

- 构造窗口在后续修订提交（`REVISION.md` 记录）修正 Finding 1–4 与 NOTE：AGENTS 新节关系类型改引 `PROJECT_MAP.md` §3；五问段明确对应 `templates/NODE.md` 九问字段（1/2/4/8/9）且不新增平行表格/字段/门槛；方法继承重复段改为回链既有 AGENTS 节；PREREG 补外部参考 SHA 与完整提交号（旧版保留）；更新 RESULT 标题/引用、CURRENT 最终状态/范围、README。按 1/1 复核预算未追加第二轮独立复核，N067 工程/治理维持 `PARTIAL`，不签发 PASS；旧复核对象保留。

## 7. 复核边界声明

本复核为 **I1 级独立上下文只读 AI 复核**：未参与 N067 起草/预注册/实施；未修改、提交或推送任何文件；只读运行校验与测试；未执行 I2/其他研究；不是 I2 验证，也不是外部人类审计。工程/治理裁定仅针对固定提交 `4604eacae3011347cc837f0f022b0ec9340717cc` 范围；科学/经验结论不成立，I2 仍未执行/未满足。
