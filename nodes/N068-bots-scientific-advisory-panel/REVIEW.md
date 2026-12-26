# N068 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N068（`bots/` 长期独立科学顾问组合角色卡）；职责=记录范围、裁定、发现、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N068 起草/实施；只读检查/哈希重算/实际运行校验与测试；未修改/提交/推送仓库文件）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 复核提交（对象）：`4def297d2167f2609d90ff00bdc1c5de2967617e`。
- 预注册提交：`056b751ac37e6f98966d2e3b50de43828e451a77`；产品提交：`0088aa3212396315416cb91a8df5d12c6bc93482`；固定源提交：`c066de03ee2b442d78af73af0f0016281f170ec5`。
- 复核轮次：1 / 1（预注册预算上限；预算已用尽）。

## 2. 总体裁定（被复核版本）

- **工程/治理：`PARTIAL`**（核心目标已满足：G 组合放入 `bots/`、五角色/6 步顺序/四条权限边界/第6步授权限制均在；预注册先于实施、证据哈希匹配、保护文件未改、四项检查通过；但存在 6 MINOR 与 3 NOTE）。
- **科学/经验：`N/A`**（角色组合/结构节点）。

## 3. 发现

1. **[MINOR] 角色卡字面出现 `E6b`/`I2` 术语**：`4def297...:bots/scientific-advisory-panel.md#sha256:e760822222ff1cc497eb1cbd54e44948063ee9847c1fa09e0689bfe20b4109b18` 第3行与自身“不定义/不复制项目特有规范、术语”边界及 N066 角色卡去术语原则不一致；建议改“本项目权威文档所定义的科学能力、自主性或验证等级”。
2. **[MINOR] STRUCTURE §2.5 与 bots/README 清单未同步复合卡**：`4def297...:STRUCTURE.md#sha256:3e21b3d958f3518a76a15c468f29d89cc414865110af5ae24351f46f26502a76` 第87/96行只写“三个角色”；`bots/README.md#sha256:f0792a7cafa776675887a7f655f558d36c328691967df806b14a9401670bac6e` 第3行“三张角色卡”但第11行新增组合卡。
3. **[MINOR] “默认科研/审查工作模式固定”与角色须指派规则张力**：面板卡第3行 vs 第34行“可由委方/科研经理指派”、AGENTS 第38行未指派默认只读；应明确“默认”仅指获指派/选用后的工作模式，不构成指派或写入授权。
4. **[MINOR] 机制适配与冲突清单不完整**：面板卡第21行第5步仍写“机器状态”未注明本仓库适配；第3/30行冲突清单缺 `STRUCTURE.md`。
5. **[MINOR] RESULT §2 标题残留“（产品提交待固定）”**：`4def297...:nodes/N068-bots-scientific-advisory-panel/RESULT.md#sha256:2ee8b715...` 第12行；第9行已固定产品提交 `0088aa32...`。
6. **[MINOR] CURRENT 第62行“N068 实施中”与 PENDING 不一致**：`4def297...:CURRENT.md#sha256:fc8910d0...` 第62行 vs 第138行/README 第90行/RESULT `PENDING`。
7. **[NOTE] 预注册对 bots/README 变更描述略强于实际文本**（实质由既有冲突规则覆盖）。
8. **[NOTE] 第6步可再显式排除替代独立复核/经验裁定**（建议补一句科学/经验裁定仍按治理独立复核程序）。
9. **[NOTE] 用户 G 原文未归档哈希**（预注册转述一致但无法独立核验原文字面；建议后续外部输入记录完整文本哈希）。

## 4. 已核验命令与结果摘要

- `HEAD=4def297...`，工作树 clean；提交链 `056b751→0088aa3→4def297`，预注册先于产品。
- 变更范围 `c066de0..4def297` 仅 6 文件：`CURRENT.md`、`README.md`、`bots/README.md`、`bots/scientific-advisory-panel.md`、N068 PREREG/RESULT；CHARTER/DEFINITION/GOVERNANCE/AGENTS/HANDOFF/BASELINE/STRUCTURE/PROJECT_MAP/tools/science/handoffs/历史节点/既有 bots 卡无差异。
- 哈希：预注册 `605ff427...`、面板 `e7608222...`、bots/README `f0792a7c...`；源引用 `bots/README` `cabd3035...`、`bots/research-manager` `1ebaa318...`、`AGENTS` `852c07c2...` 均匹配；无 `PRODUCT_COMMIT_PLACEHOLDER`、无 `...:`/短哈希正式引用。
- `tools/check_docs.py` OK；`tools.test_check_docs` 5 OK；`query.py validate` OK(85/115/8)；`science.network.test_network` 20 OK。
- CURRENT 第22行范围 N029–N068；README/CURRENT 各一条 N068 行无重复。
- 内容：五角色/1–6 顺序/四条权限边界/第6步授权限制/机制适配说明存在；预注册/结果与用户 G 组合一致。

## 5. 残余风险与后续

- 单次修订修正 Finding 1–6 并处理 NOTE 7–9：去除 `E6b/I2` 字面；更新 STRUCTURE §2.5 与 bots/README 为“单角色卡 + 复合组合卡”；明确“默认”仅指获指派/选用后的工作模式；补机制适配/冲突清单/独立复核边界；RESULT 标题；CURRENT 最终状态；可补用户 G 文本哈希记录。保留旧版与修订记录，不追加第二轮复核。
- 组合角色实际效果待后续窗口/审计检验。

## 6. 复核后修订记录（构造窗口）

- 构造窗口在后续修订提交（`REVISION.md` 记录）：面板卡去 E6b/I2 字面、默认模式限定、第5步本仓库适配、冲突清单加 STRUCTURE、补“不替代独立复核/经验裁定”；STRUCTURE §2.5/bots/README 同步复合卡；RESULT 标题、CURRENT 状态与 README 更新。按 1/1 复核预算未追加第二轮独立复核，N068 工程/治理维持 `PARTIAL`，不签发 PASS；旧复核对象保留。

## 7. 复核边界声明

本复核为 **I1 级独立上下文只读 AI 复核**：未参与 N068 起草/预注册/实施；未修改、提交或推送任何文件；只读运行校验与测试；未执行 I2/其他研究；不是 I2 验证，也不是外部人类审计。工程/治理裁定仅针对固定提交 `4def297d2167f2609d90ff00bdc1c5de2967617e` 范围；科学/经验结论不成立，I2 仍未执行/未满足。
