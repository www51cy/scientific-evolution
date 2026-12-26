# N066 复核后修订记录

> **对象契约**：类型=复核后修订记录；初衷=记录 N066 独立复核（1/1 轮 I1，`PARTIAL`）发现的 2 MAJOR/4 MINOR/1 NOTE 修订；职责=保留旧/新状态、依据与可比状态；边界=不改规范/历史/旧复核对象；复核预算 1/1 已用尽，修订后未追加第二轮独立复核，N066 工程/治理维持 `PARTIAL`，科学/经验 `N/A`。

## 1. 复核对象与依据

- 复核记录：`nodes/N066-bot-role-card-separation/REVIEW.md#sha256:dd0a52d092958ca56a797c1d203863b77414a6cacf9eb8ab569328f7c83ea2e9`（对象提交 `fd4933bcd05c1141554776ae9e6ec49e92083eec`）。
- 复核裁定：`PARTIAL`（2 MAJOR、4 MINOR、1 NOTE；角色职责主体完整、保护文件未变、主要规范已剥离；仍有残留规范/术语与 STRUCTURE 矛盾）。
- 复核预算：1/1 已用尽；本修订后未再复核。

## 2. 逐项修订（旧 `fd4933b...` → 本修订）

1. **MAJOR-1 角色卡残留项目规范/术语**：
   - `bots/constructor.md`（旧 `e8bdc6ee...` → 新 `58927790c6a060df23562f1329c7d16879af87a72551dc70352d7d6e2eece1f0`）：删除“保留失败、阴性、不确定与非预期结果”“不删除失败/阴性/不确定结果”，改为“按项目规范原样记录并保存应保留的结果与证据”“不删除按项目规范应保留的记录”；
   - `bots/reviewer.md`（旧 `ea1c29d0...` → 新 `dba96b87f23b06b567f174f1e2df1655e3370a41382e160b9384ab0de6d26959`）：删除“不掩盖失败/阴性/不确定”，改“如实报告，按项目规范处理应保留的记录”；
   - `bots/README.md`（旧 `32bcedcf...` → 新 `cabd30357f4a5a7d51ec8c14dddddb37cc2d8fc3ea27cc0a314fde6e4b185e8a`）：删除字面 `E6b`/`I2` 术语，改“项目目标/判据/术语/预算/裁定规则”与“本项目权威文档所定义的科学能力、自主性或验证等级”；
   - `bots/research-manager.md` 本项未改（`ed75192a...`），其 NOTE-7 见下。
2. **MAJOR-2 STRUCTURE §2.5 旧规范清单** → `STRUCTURE.md`（旧 `60b2d820...` → 新 `3e21b3d958f3518a76a15c468f29d89cc414865110af5ae24351f46f26502a76`）§2.5“承担”改为仅描述三张角色卡职责与指向权威文档，删除严重度/MINOR/候选数/I2 等旧清单，与“角色卡只定义角色职责”一致。
3. **MINOR-3 PREREG 缩写** → `PREREGISTRATION.md` 仅将叙述 `a92ecce...` 改为完整 `a92ecce34298e3945b7969b16019fb5208e58216`（旧 sha `c746465dda5ce47d35fc2e7d02caa5c8b7bd621d6b7887baa5c216cce09607f2` → 新 sha `6663fe961ee24b8247856c4b2dabd509d47e77d6c58ef4af18ec4984af020144`，内容/判据未变，旧版保留 git 历史）。
4. **MINOR-4 RESULT 标题残留“产品提交待固定”** → 更新后的 `RESULT.md` §2 标题删“待固定”。
5. **MINOR-5 CURRENT 范围未含 N066** → 更新后的 `CURRENT.md` 第22行写 N029–N066。
6. **MINOR-6 CURRENT 状态不一致** → 更新后的 `CURRENT.md` 第62/136行与 README N066 行统一为最终 `PARTIAL`（1/1 复核 PARTIAL，2 MAJOR/4 MINOR 修订、1 NOTE，未再复核，不签发 PASS；科学/经验 `N/A`）。
7. **NOTE-7 科研经理卡复述规范原则** → 保留 `bots/research-manager.md` 现有一般化表述但后续如再审可改回链；本次不修改以免扩张范围；其第27行为一般原则非具体阈值，记录为 NOTE 保留。
8. 旧/新哈希汇总：`bots/README.md` `32bcedcf...`→`cabd3035...`；`bots/reviewer.md` `ea1c29d0...`→`dba96b87...`；`bots/constructor.md` `e8bdc6ee...`→`58927790...`；`STRUCTURE.md` `60b2d820...`→`3e21b3d9...`；PREREG `c746465d...`→`6663fe96...`；旧 RESULT `fd4933b...:.../RESULT.md#sha256:a14bce6468f38ccdf5af5bbccf0448716a6d06b2978dde9fc799ad5109e43d25`。

## 3. 保留与复评

- 旧提交 `fd4933b...` 与旧文件保留于 git 历史；角色卡职责主体/旧复核对象保留；CHARTER/DEFINITION/GOVERNANCE/AGENTS/HANDOFF/BASELINE/历史/网络/子项目未改。
- 按 1/1 复核预算未追加第二轮独立复核；N066 工程/治理 `PARTIAL`，科学/经验 `N/A`；角色卡实际效果待后续节点/审计检验；不改变 N064/N065 裁定、E6b/E2 等既有状态。
- 复评触发：后继新工作包（新预注册+新复核预算）可复核修订后角色卡与 STRUCTURE；后续按委方反馈补充科研经理角色级“科研方向责任与主线/支线/分叉判据”（另立 N067，从 chatgpt_asm/AGENTS.md 作为外部参考适配，不复制其规范）。
