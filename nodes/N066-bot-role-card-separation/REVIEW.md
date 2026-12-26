# N066 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N066（`bots/` 角色卡与项目规范分离）；职责=记录范围、裁定、发现、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N066 起草/实施；只读检查/哈希重算/实际运行校验与测试；未修改/提交/推送仓库文件）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 复核提交（对象）：`fd4933bcd05c1141554776ae9e6ec49e92083eec`。
- 预注册提交：`2d8651102c7792c645b521933d6f8126cbb73dc5`；产品提交：`3309e200827ed7f11b2f61e2d4547e4318bb0ce5`；固定源提交：`a92ecce34298e3945b7969b16019fb5208e58216`。
- 复核轮次：1 / 1（预注册预算上限；预算已用尽）。

## 2. 总体裁定（被复核版本）

- **工程/治理：`PARTIAL`**（2 MAJOR、4 MINOR、1 NOTE；角色职责主体完整、保护文件未变、主要项目规范已剥离，但仍有规范/术语残留及 STRUCTURE 与实际不符，不满足 N066 预注册成功标准）。
- **科学/经验：`N/A`**（结构/文档节点）。

## 3. 发现

1. **[MAJOR] 角色卡仍残留项目规范/术语，且 RESULT 已删除陈述与实际不符**
   - `fd4933b...:bots/constructor.md#sha256:e8bdc6ee7e6f30bbb02016b8a8bc04474e75b2186119a1a85364bef65a390638` 第13/23行仍写“保留失败、阴性、不确定与非预期结果”“不删除失败/阴性/不确定结果”；`bots/reviewer.md#sha256:ea1c29d07a10fe72ea8cfc5a677dda575c2764bf269c919a6a9191512cd469d1` 第15行仍含“不掩盖失败/阴性/不确定”；`bots/README.md#sha256:32bcedcf6637ada41f5d21edd94efd8c65a3dfe6de3c967797c00bb58bac4620` 第3/14行仍出现 `E6b`、`I2` 术语；`...:nodes/N066-bot-role-card-separation/RESULT.md#sha256:a14bce6468f38ccdf5af5bbccf0448716a6d06b2978dde9fc799ad5109e43d25` 第21行声称已删除这些，与实际不符。
2. **[MAJOR] STRUCTURE §2.5 仍保留旧规范清单且与第96行自相矛盾**
   - `fd4933b...:STRUCTURE.md#sha256:60b2d82066477c3f5107a2f68dd9dfc41367f87f6976093a947bd2f5f30d0ffb` 第87–88行仍写“固定……审计严重度与质量门槛”“明确科学有效性审查优先、纯文档格式 MINOR 不单独阻断/不自动派生节点、候选后继≥3 与决策 trace、I2/独立性边界”，与修订后角色卡及第96行“角色卡只定义角色职责……”矛盾。
3. **[MINOR] 预注册第9行叙述缩写 `a92ecce...`**：`fd4933b...:nodes/N066-bot-role-card-separation/PREREGISTRATION.md#sha256:c746465dda5ce47d35fc2e7d02caa5c8b7bd621d6b7887baa5c216cce09607f2` 第9行；正式引用完整匹配，但叙述应改完整 commit。
4. **[MINOR] RESULT §2 标题残留“（产品提交待固定）”**：`fd4933b...:.../RESULT.md#sha256:a14bce64...` 第12行；第9行已固定产品提交 `3309e200827ed7f11b2f61e2d4547e4318bb0ce5`。
5. **[MINOR] CURRENT 第22行节点范围未含 N066**：`fd4933b...:CURRENT.md#sha256:77a862434d854be2aa944a700790c511b57a478e4d5261489b4670a01045f310` 第22行仍写 N029–N065，第136行已新增 N066。
6. **[MINOR] CURRENT 第62行“N066 实施中”与 PENDING 不一致**：同文件第62行 vs 第136行与 README 第88行 `PENDING`。
7. **[NOTE] 科研经理卡仍复述一条 AGENTS 式规范原则**：`fd4933b...:bots/research-manager.md#sha256:ed75192adbe75dd4b6dc92ce99293c5f4bc779b94f6f80498f5fc69e58f18b8d` 第27行“不凭‘现行规则如此/已有通过结论/当前无证据’阻止按规范提出修订”实质复述 AGENTS 原则；可改一般化“按项目治理提出修订”并回链。

## 4. 已核验命令与结果摘要

- `HEAD=fd4933b...`，工作树 clean；提交链 `2d86511→3309e20→fd4933b`，预注册先于产品。
- 变更范围 `a92ecce..fd4933b` 仅 9 个允许文件（CURRENT、README、STRUCTURE、bots/4、N066 PREREG/RESULT）；CHARTER/DEFINITION/GOVERNANCE/AGENTS/HANDOFF/BASELINE、N001–N065、network.json、tools/、handoffs/、子项目无差异；旧角色卡在 `a92ecce` 可读。
- 哈希：预注册源卡/规范 sha 匹配；预注册 `c746465d...`、产品五文件哈希均匹配 RESULT 引用；RESULT `a14bce64...` 匹配；无 `PRODUCT_COMMIT_PLACEHOLDER`。
- `tools/check_docs.py` OK；`tools.test_check_docs` 5 OK；`query.py validate` OK(85/115/8)；`science.network.test_network` 20 OK。
- 角色卡可用性：三张卡保留输入/输出、核心职责、一般约束与指向权威文档/冲突以规范为准；无自动派发/平台/隐藏优先级/角色卡证明 E6b 的宣称。

## 5. 残余风险与后续

- 修订 Finding 1–7：constructor/reviewer 去除阴性/失败/不确定具体规范表述（改按 `GOVERNANCE/DEFINITION` 执行）；bots/README 去除 `E6b/I2` 字面术语，改一般化“本项目定义的能力/验证等级以权威文档为准”；STRUCTURE §2.5 第87–88行仅描述角色职责；PREREG 缩写改完整 commit；RESULT 标题；CURRENT 范围/状态；REM 卡第27行改一般化回链。保留旧版与修订记录，不追加第二轮复核。
- 角色卡实际能否减少文档 MINOR 循环、改善科学审查/候选选择，仍待后续节点/审计检验。

## 6. 复核后修订记录（构造窗口）

- 构造窗口在后续修订提交（`REVISION.md` 记录）逐项处理 Finding 1–7：三张卡去除遗留具体规范术语并改按权威文档执行；bots/README 去除字面 `E6b/I2`；STRUCTURE §2.5 改写为角色卡职责说明；PREREG 叙述缩写改完整 commit（旧版保留）；更新 RESULT 标题/引用、CURRENT 范围/状态、README 状态。按 1/1 复核预算未追加第二轮独立复核，N066 工程/治理维持 `PARTIAL`，不签发 PASS；旧复核对象保留。

## 7. 复核边界声明

本复核为 **I1 级独立上下文只读 AI 复核**：未参与 N066 起草/预注册/实施；未修改、提交或推送任何文件；只读运行校验与测试；未执行 I2/其他研究；不是 I2 验证，也不是外部人类审计。工程/治理裁定仅针对固定提交 `fd4933bcd05c1141554776ae9e6ec49e92083eec` 范围；科学/经验结论不成立，I2 仍未执行/未满足。
