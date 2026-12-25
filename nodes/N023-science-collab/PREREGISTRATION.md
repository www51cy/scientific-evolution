# N023：按多窗口协作经验文档建立 science 资产层、科研 CURRENT/HANDOFF 与方法跨轮继承规则

> **对象契约**：类型=治理/建设节点；初衷=委方指出给了多窗口协作文档但仓库未真正落位：缺 `science/`、`CURRENT` 偏状态表、`HANDOFF` 偏通用协议、`PROJECT_MAP` 偏过程节点，且科研方法跨轮继承未建立；职责=建立 `science/` 资产层（含 `MULTI_WINDOW_COLLABORATION.md` 经验资产）、把 `CURRENT`/`HANDOFF` 改写为科研事实/最小交接入口、把 `science/` 角色与方法继承写入 `STRUCTURE`/`GOVERNANCE`/`AGENTS`/模板、在 `PROJECT_MAP` 增加科研成果/方法资产关系、更新入口与基线 v5；边界=不复制 ASM 具体研究内容/机器能力/角色编号，不宣称经验已 `REUSED`，不新建平台/调度器/旧状态机/许可/账本，不修改历史 N001–N022 记录/子项目/CHARTER/DEFINITION/BASELINE 旧版本；复核 PASS 后按 BASELINE 规则建 v5。

## 1. 起因与出处

- 直接出处：委方指出“我没给你有如何交互的文档吗”“是不是少这个目录 science”“感觉你没理顺这些”；并提供上游经验资产 `/root/chatgpt_asm/science/MULTI_WINDOW_COLLABORATION.md`（SHA-256 `3f5a327c...04295c`）。其要求：
  - 多窗口通过共同历史/提交/原始证据/源码/数学/方法资产继承，不依赖用户搬运；
  - 角色独立（A 构造/综合，D 独立审计复算/反例），成果实际继承，连续推演；
  - 方法资产跨轮继承：`CURRENT` 中方法资产是下一轮实际输入，实际复用有结果才 `REUSED`，仅写入为 `RECORDED`；失败转化为拒绝条件；不复制宣言、不新增管理轮次；
  - 建议落点：`AGENTS`（协作原则）、`GOVERNANCE`（角色独立/共同事实/成果继承/授权）、`PROJECT_MAP`（科研推演关系）、`CURRENT`（当前科研事实/未解问题/执行入口）、`HANDOFF`（最小充分交接）、`science/MULTI_WINDOW_COLLABORATION.md`（经验资产）。
- 当前事实：无 `science/`；`CURRENT` 以节点状态表为主；`HANDOFF` 以通用协议为主；`PROJECT_MAP` 有 L001–L007 与 N001–N018 关系但缺科研成果/方法资产；`GOVERNANCE/AGENTS` 无方法跨轮继承条款；模板无方法继承字段。
- 本节点新开始由上述文档与现状缺口引出；不修改上游文件。

## 2. 目标

1. 建立 `science/`：
   - `science/README.md`：科研资产/方法经验/审计索引与入口，声明非权威、不替代证据/裁定/分工；
   - `science/MULTI_WINDOW_COLLABORATION.md`：本仓库科研方法经验资产 `MW-001`，记录上游来源路径/哈希、核心协作条件、失败识别、科研认识与机器能力分账、继承维护规则；**状态 `RECORDED`（未在本仓库实际跨问题复用，不宣称 `REUSED`）**；明确不新增角色/平台/授权，上游 U1-R 案例仅作来源经验引用、非本仓库成果。
2. `CURRENT.md` 改写：前半为**当前科研事实、未解问题、方法资产与执行入口**（含当前主线 L001/分支 L002–L007、已确立定义/判据/哈希/自主+出处双维、N015 检查器边界、基线 v4；GAP-01–06；方法资产 MW-001 `RECORDED`；下一步）；保留节点状态表以满足检查器和索引。
3. `HANDOFF.md` 改写：增加“当前最小充分交接”块（远端/固定版本、当前科学主线/分支、当前事实与未决问题入口、方法资产、角色与默认只读、当前无待复核节点、下一输入与委托触发），保留必要恢复/角色/写入/授权规则；避免变成空泛流程文本。
4. `STRUCTURE.md` 增加顶层 `science/` 职责（科研内容/方法资产/审计报告索引；原始证据仍在子项目；节点过程在 `nodes/`；`science/` 非权威）；`README.md` 目录/阅读顺序加入 `science/`。
5. `GOVERNANCE.md` 增加“科研方法资产与跨轮继承（N023 实现选择）”：方法资产状态 `RECORDED`/`REUSED`，实际复用且对另一问题有结果才 `REUSED`；每个节点声明继承方法/消费证据或代码及因此改变的决定；失败转拒绝条件；原位更新仅在真实变化；不增加平台/管理轮次。`AGENTS.md` 增加对应执行约束；`templates/NODE.md` 新增“科研方法与继承”必答（方法编号/状态/消费证据或代码/改变的决定/失败拒绝条件/无则 N/A）。
6. `PROJECT_MAP.md` 增加“科研成果与方法资产”节：链接 `science/README.md`、`science/MULTI_WINDOW_COLLABORATION.md`（MW-001 RECORDED）、N015 实验结果（D1–D5 检出/D6–D9 未检出）、N016/N017 E6a/E6b 盲评、基线 v1–v4；说明资产/成果与 L001–L007 的关系，不虚构新边或把方法经验称为已复用。
7. 复核 PASS 后按 `BASELINE.md` 升级规则建立 v5（N023 产物提交下规范/执行/地图/结构文件完整 commit+path+SHA-256；v1–v4 保留并标历史；升级记录齐全）；产品提交不改旧基线。
8. 不修改 CHARTER/DEFINITION/历史 N001–N022/子项目/BASELINE；未恢复旧 ledger/ROOT/许可状态机；未复制 ASM 具体节点/角色/机器能力；不新建平台/调度器；不宣称多窗口跨机器复用已证明。

## 3. 核心判断

多窗口协作文档的核心是“共同历史 + 角色独立 + 成果实际继承 + 方法跨轮继承”，不是只在前言里引用上游文档。缺 `science/`、把 CURRENT/HANDOFF 写成状态/流程表、没有方法资产与节点继承字段，导致文档要求无法实际执行。补上 `science/MW-001`、科研 CURRENT/HANDOFF、方法继承条款和模板字段，并在 PROJECT_MAP 挂接科研成果/资产，才算把交互文档落位；但该经验仍为 `RECORDED`，需真正双窗口跨问题复用后才可标 `REUSED`。

## 4. 预注册与验收标准

- **分析单元与系统边界**：新增 `science/README.md`、`science/MULTI_WINDOW_COLLABORATION.md`；修改 `CURRENT.md`、`HANDOFF.md`、`STRUCTURE.md`、`GOVERNANCE.md`、`AGENTS.md`、`templates/NODE.md`、`PROJECT_MAP.md`、`README.md`、N023 记录；复核后 `BASELINE.md` v5；不改 CHARTER/DEFINITION/历史节点/子项目/旧基线。
- **预期结果**：`science/` 资产层、科研入口/交接、方法继承规则与模板、地图科研成果节点、baseline v5。
- **成功标准**：
  1. `science/README.md` 存在，对象契约明晰，索引 `science/MULTI_WINDOW_COLLABORATION.md`、N015 实验、项目成果入口/证据链接；声明非权威/不替代裁定/分工；
  2. `science/MULTI_WINDOW_COLLABORATION.md` 含 `MW-001` 标识、上游来源路径/SHA-256（`REPORTED`）、核心条件（共同事实/自主恢复/角色独立/生产性验证/成果继承/连续推演）、失败识别表、科研认识 vs 机器能力分账、继承维护规则；状态 `RECORDED`、明确未在本仓 `REUSED`、上游 U1-R 案例仅为来源经验非本仓成果；不授权运行/不新增角色平台；
  3. `CURRENT.md` 含当前科研事实（定义/判据、自主+出处双维、哈希规则、N015 边界、基线 v4、方法资产 MW-001 RECORDED）、当前主线 L001/分支 L002–L007、GAP-01–06、下一步/执行入口；保留 N001–N022 节点状态表且与 RESULT 一致；无旧 pending/升级矛盾；
  4. `HANDOFF.md` 含“当前最小充分交接”：固定入口/主线/分支/当前事实/未决问题/方法资产/角色默认只读/当前无待复核节点/下一输入与触发；保留角色独立/写入/推送/授权规则；
  5. `STRUCTURE.md` 定义 `science/` 顶层职责与证据边界；`README.md` 目录/阅读顺序含 `science/`；`GOVERNANCE.md` 含方法资产与跨轮继承条款（来源 N023/上游文档，RECORDED/REUSED、节点继承方法/消费证据或代码/改变决定、失败拒绝条件、原位更新、无平台/管理轮次）；`AGENTS.md` 对应执行约束；`templates/NODE.md` 含科研方法继承必答字段；
  6. `PROJECT_MAP.md` 新增科研成果与方法资产节，链接 `science/README.md`、`MULTI_WINDOW_COLLABORATION.md`（MW-001 RECORDED）、N015 边界、N016/N017 盲评、基线 v1–v4，并与 L001–L007/现有关系一致；不虚构新边/权重；
  7. 复核 PASS 后 closure 写 baseline v5（N023 产物提交下至少 CHARTER/DEFINITION/GOVERNANCE/STRUCTURE/AGENTS/HANDOFF/templates/PROJECT_MAP 完整 commit+path+SHA-256，v1–v4 保留并标历史，升级记录齐全）；产品提交不改旧基线；
  8. `python3 -B tools/check_docs.py` 与单测通过；未修改 CHARTER/DEFINITION/历史 N001–N022/子项目/旧基线；未恢复旧状态机；未复制 ASM 具体节点/角色/机器能力；预注册先于产物；独立复核 1 轮 `PASS`（非 PASS 停止记录不追加）。
- **失败或停止标准**：`science/` 或 `MULTI_WINDOW_COLLABORATION.md` 缺失/宣称 REUSED/复制 ASM 具体研究；CURRENT/HANDOFF 仍只是状态/流程无科研事实/最小交接；缺方法继承条款/模板字段/结构职责/地图成果节；虚构关系或恢复旧状态机；修改历史/保护文件/旧基线；检查器失败；1 轮未通过。
- **验证方法**：独立上下文 AI 复核者逐条检查文件存在/内容/链接、方法状态、CURRENT/HANDOFF 事实与最小交接、STRUCTURE/GOVERNANCE/AGENTS/模板一致、PROJECT_MAP 成果链接、保护文件 diff，运行检查器/单测。
- **证据要求**：预注册先提交；产物后提交；复核/结果与 baseline v5 绑定固定提交；引用按完整 commit+路径+SHA-256；上游来源 `REPORTED`。
- **预算**：1 份 `science/` 与入口/规则修订、1 轮独立复核、无网络、无实验运行；超出停止记录。
- **禁止事项**：不预装权重/语义映射/目标关系表/隐藏优先级/完整因果图；不恢复旧账本/事件/ROOT/PROMOTE 许可状态机；不新建平台/调度器；不复制 ASM 具体节点/角色/机器能力；不宣称经验已 REUSED/多窗口跨机器已证明；不改历史/保护文件/子项目/旧基线；不超预算追加复核。
- **修订规则**：本预注册与产物可修订，记录旧/新/可比状态、依据、显式裁定；不得静默覆盖。

## 5–9. 实施、证据、裁定与下一步

记录于 [RESULT.md](RESULT.md)；本预注册不预填结论。
