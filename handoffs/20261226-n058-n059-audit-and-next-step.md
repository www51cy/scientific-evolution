# 2026-12-26 N058–N059 远端核验审计与下一步裁决

> 审计类型：构造窗口对最新 main 的只读静态核验、证据链审计与后继裁决；本报告随后写入 main 并回读。
> 范围：固定源 HEAD `00a8e90f88550d9ccdc34642a0c20c1626097579`。本轮未取得完整本地工作树，未本地重跑 N059 的网络校验/单测/文档检查器；不得把静态核验写成复算或完整独立复核。

## 1. 远端状态与提交链

- 仓库：`www51cy/scientific-evolution`；默认分支：`main`；连接权限包含 push。
- 上次审计归档 HEAD：`1fb7b07772a83bf75941da5215cd6aa5f60dae0f`。
- 本轮审计源 HEAD：`00a8e90f88550d9ccdc34642a0c20c1626097579`。
- compare：`ahead 6 / behind 0`；merge-base 等于上次归档 HEAD；6 个提交线性前进，无分叉。
- 提交链：
  1. `38cdd19c147acd650acacd35dc8580a78549a4e7` — Revise N058 docs and record review PARTIAL；
  2. `b2c851e00fd0350134be59523d099274d7043f26` — Record N058 review PARTIAL, revision refs and entry status；
  3. `49576ff041441157847fdd9013de0799579c78fb` — Pre-register N059 N058 network flowback and errata；
  4. `76853d7297b45ceaf6ef8e392d3cc57c1c60267f` — Fix N059 prereg PROJECT_MAP hash citation；
  5. `ad3434b3bea286c836f368092ff2df6a1a0b436c` — Flow back N058 and Q_GAP04 into network/map and add N058 errata；
  6. `00a8e90f88550d9ccdc34642a0c20c1626097579` — Record N059 result pending independent review。
- 顺序核验：N059 原预注册先于工程实施；固定引用修订在实施前；实施提交先于结果记录。N059 预注册修订声明只修正 PROJECT_MAP 固定引用，不改变问题、判据或实施边界。
- 当前 HEAD combined status 无状态项；push workflow runs 为空。不能据此声称 CI 通过或失败，只能说当前没有可用 CI 结果。

## 2. 本轮读取范围

按项目固定顺序读取当前 HEAD 的根入口/规范/结构/模板/地图/科研入口/状态/交接/基线，并读取 N058、N059 当前节点记录及网络数据：
`README.md`、`CHARTER.md`、`DEFINITION.md`、`GOVERNANCE.md`、`STRUCTURE.md`、`AGENTS.md`、`templates/NODE.md`、`PROJECT_MAP.md`、`science/README.md`、`CURRENT.md`、`HANDOFF.md`、`handoffs/README.md`、`BASELINE.md`、N058 的 RESULT/REVIEW/REVISION/ERRATA，以及 N059 的 PREREGISTRATION/RESULT；另读取 `science/network/network.json`、网络 README 与测试源码。

项目元目标仍是：从空白开始，建设一个能够自主、持续实现科学演化的系统；每一个新开始有可核验出处，且系统必须能依据自身裁定结果/约束/证据/缺口生成并选择至少部分后继。网络和记录本身不是自主科学演化能力的证明。

## 3. N058 复核状态与结果裁定

### 3.1 独立复核已形成，但结论为 PARTIAL

- N058 独立复核记录：`b2c851e00fd0350134be59523d099274d7043f26:nodes/N058-c-line-checker-detection-study/REVIEW.md#sha256:2667304141ea5f6c8c4850261f745336a526d578ee866bf2e251d45f6ebf8aa1`。
- 复核者声明：独立上下文只读 AI，未参与 N058 起草/实施；在临时 `/tmp/n058-review` worktree 复现；独立性级别 I1，不是 I2 无前史窗口，也不是外部人类审计。
- 复核对象是 `e185e24f38c9d608559842a94f2c1dc52817e6d4`；预注册预算 1/1 已用尽。
- 复核裁定：工程/治理 `PARTIAL`，无 BLOCKER/MAJOR，但有 5 项 MINOR、3 项 NOTE；科学/经验 `REFUTED`（复合预注册假设被否证，H2/R9 局部支持保留）。
- 核心实验复现：脚本在独立 worktree 运行后，`results.json` SHA-256 与提交版一致：`ed9337bf80eac668b38ba7d108d77a412ed221f89c45bd0c84424cb37a390483`。这是复核报告记录的复现事实；本轮没有再次本地运行。
- 复核发现包括 BASELINE 行号、RESULT 内部修订记录矛盾、陈旧标题、R6/R8 实现细节与预注册文字差异、`extended_detected` 字段语义、预注册格式修订时序及快照范围措辞等。
- 后续 `REVISION.md` 逐项记录修订，但明确没有第二轮独立复核，预算仍为 1/1；所以不得把修订后的 N058 升级为 PASS。当前 N058 工程/治理仍为 `PARTIAL`。

### 3.2 科学结果保持原裁定

- H1/R8：否证；D8 注入未命中，根因是注入改变 S0 `BASELINE.md` 的独立固定提交行，而 R8 规则匹配的是完整 `commit:path#sha256:` 引用形态。
- H2/R9：局部支持；D9 注入命中，4 个干净快照 S0–S3 未命中。但 R9 仅检查 README 的 `## 上游来源` 标题存在，不检查来源内容是否正确、完整或可核验。
- H3/R6：否证/版本依赖；干净旧快照 S0 也触发错误，无法区分 D6 注入与旧版本差异。
- H4/H5：在固定 S0–S3 和既定操作范围内支持；D7 语义措辞问题仍未解决。
- 复合假设被否证；候选规则未采纳，未修改 checker/BASELINE；GAP-04 仍开放。
- 研究仅是固定快照、给定条件下的内部受控经验研究，不是真实领域科学发现，不证明 E6b、自主选题或持续闭环。

### 3.3 N058 勘误

当前新增 `ERRATA.md` 对此前审计发现作出澄清：临时 worktree/注入数据位于 `/tmp`，最终 `results.json` 写入节点目录；`extended_detected` 表示“至少一个规则产生信号”，不是缺陷特异检出；R6/R8/R9 的实际覆盖范围及四快照限制均有说明。原始脚本、机器结果和旧复核记录保留，没有用勘误覆盖历史。该勘误作为 N059 新增记录，不能反向改变 N058 原始预注册或复核评级。

## 4. N059 网络/地图回流核验

### 4.1 静态结构核对

- N059 预注册固定源为 `b2c851e00fd0350134be59523d099274d7043f26`；预注册提交 `49576ff...`，引用订正 `76853d7...`，实施提交 `ad3434b...`，结果提交 `00a8e90...`，顺序符合预注册先于实施。
- `network.json` 当前 SHA：`75c44d1bf0ebe2d7c954ddc8c59789ec1fe5b7bd`；meta.version 为 1.0；节点 83、边 111、分支 8、能力节点 7、探针 8。
- 新增节点：
  - `N058`：experiment；旧 status=completed，同时 engineering_status=PARTIAL、scientific_status=REFUTED；scope 和 summary 保留固定快照、给定条件、R9 局部支持、复核 PARTIAL 修订未再复核及非真实领域边界。
  - `Q_GAP04`：question，status=open_partial，描述下一轮 R9 扩展/D8 形态区分/R6 版本感知/D7 语义问题；未标记为已执行。
- 新增关系仅两条：
  - `N015 --informs--> N058`：N015 固定快照 D6–D9 漏检/未测误报率与 N058 研究缺口、审计触发之间的有限信息关系；边理由明确说明 N015 不是唯一充分原因。
  - `N058 --informs--> Q_GAP04`：N058 的复合假设否证与 R9 局部支持引出下一轮问题；未宣称已执行。
- 未新增能力节点或探针；旧 81 节点/109 边拓扑之外只追加上述两节点/两边；B_MAIN 与 current_position 的引用同步。
- PROJECT_MAP 已登记 N058 节点和两条关系；GAP-04 仍开放；GAP-07 仍披露 N057 未入图/网、工具清单/lifecycle/分支归属/跨问题能力继承等缺口。CURRENT、README、science/README、network README 的 N058/N059 状态口径总体一致。
- 静态内容与 N059 预注册所列字段、两条边、地图/文档回流目标相符；没有发现凭空增加科学因果边或把 N058 写成 E6b 证据。

### 4.2 未完成的验收与本轮发现

1. `nodes/N059-n058-network-flowback-and-errata/REVIEW.md` 在当前 HEAD 不存在（GitHub contents API 返回 404）。N059 预注册要求 1 轮 I1 独立复核 PASS；因此 N059 当前只能保持 `PENDING`，不能判 PASS。
2. N059 RESULT §2 标题仍写“实施摘要与固定引用（产品提交待固定）”，但 §1 已给出产品/工程提交 `ad3434b3bea286c836f368092ff2df6a1a0b436c`，§2 多处也引用该提交。这是陈旧文字/内部不一致，应修正并在复核时确认。
3. N059 RESULT §3 列出的 `query.py validate`、`verify-capabilities`、18 项网络测试、`check_docs.py`、5 项工具单测均标为实施者执行且“待最终复跑”。本轮仅读取源码/JSON/结果文档，未在本地执行这些命令；不得把报告中的实施者记录当成本轮独立复算。
4. 当前 HEAD combined status 为空，push workflow runs 为空；无可用 CI 结果。
5. N059 结果记录仍保留 `PENDING`，CURRENT/README 亦保持“实施完成待独立复核”，状态表达正确。没有因提交或网络计数增加而升级科学能力。

## 5. 总体审计裁定

| 对象 | 工程/治理 | 科学/经验 | 本轮判断 |
|---|---|---|---|
| N058 | `PARTIAL` | `REFUTED`（R9 局部支持） | 独立复核已完成 1/1；修订未再复核，不升级 |
| N059 | `PENDING` | `N/A` | 回流实现静态结构相符；缺 REVIEW 和独立复算，不验收 PASS |
| GAP-04 | 开放 | 候选复合规则未通过 | R9 局部支持不足以关闭缺口或采纳规则 |
| E6b / I2 | `partial` / NOT EXECUTED | 未证明 | 本轮不改变 |
| MW-001 | `RECORDED` | 未证明 REUSED | 无跨问题实际复用证据 |
| 总体 | `PARTIAL` | 未证明自主、持续科学演化 | 网络回流是上下文可查询性推进，不是自主科学闭环 |

## 6. 科研经理裁决与下一步

### 当前裁决

1. 接受 N058 的 I1 独立复核存在及其 `PARTIAL/REFUTED` 双重裁定；不把复核后修订误记为已复核。
2. 接受 N059 的网络/地图回流作为已实施的候选产物；N059 仍 `PENDING`，不签发 PASS。
3. 接受 N058 与 Q_GAP04 的两条 `informs` 边作为有限出处/信息关系；不把它们解释为强因果或自主选择证据。
4. 不关闭 GAP-04，不采纳 R9，不改变 E6b/I2/MW-001 状态。

### 下一步执行裁决

1. 为 N059 安排独立 I1 复核，固定对象为实施提交 `ad3434b3bea286c836f368092ff2df6a1a0b436c` 与结果提交 `00a8e90f88550d9ccdc34642a0c20c1626097579`；检查预注册顺序、N058 固定源引用、N058/Q_GAP04 字段、两条边、B_MAIN/current_position、PROJECT_MAP/README/CURRENT 同步、ERRATA 内容、旧节点/能力/探针保护范围，并实际运行预注册列出的全部校验和测试。N059 预算为 1 轮；若不能 PASS，按预注册停止并保留 PARTIAL/FAIL，不擅自追加轮次。
2. 将 N059 RESULT §2 陈旧标题作为独立文档修正项；若在独立复核前修订，保留旧版和明确修订提交，复核者必须检查修订后的固定 HEAD，不能复核旧对象后给新对象签 PASS。
3. N059 通过或按预算形成终止裁定后，构造窗口更新 CURRENT/README 与本 handoff 消费记录（若治理要求），并重新检查回流是否保持可查询。
4. C 线后继研究另立新预注册：围绕 Q_GAP04 检验 R9 标题存在与来源内容有效性的区别、D8 独立固定 commit 行与 hash-ref 形态、R6 版本感知和 D7 语义；扩大快照/注入与干净对照。不得直接改 checker 或沿用事后规则。
5. B 线继续独立处理 N056 修订版复核与 I2 前置阻塞；不得让 C 线回流替代 I2。A 线只按证据补工具清单/lifecycle/分支/跨问题实际能力复用，不以增加节点数为目标。

## 7. 距总目标

本轮比上轮有实质推进：N058 的独立复核已补齐，阴性结果与局部支持经独立 worktree 复现；N058 已从摘要进入机器可读网络和 PROJECT_MAP，且其结果引出的 Q_GAP04 已成为可查询开放问题。系统能够保留一次给定条件下研究的失败结果，并把结果接入后继问题入口。

但距离总目标仍有关键缺口：N059 回流尚未独立验收；Q_GAP04 尚未执行；后继研究仍由外部审计裁决触发和定义；尚未证明系统自行生成并选择非平凡后继，更未证明阴性/阳性/不确定结果驱动多轮持续研究。真实领域 GAP-01 未开始，E6b 仍 partial，I2 未执行，MW-001 未跨问题复用。

**当前科学位置：C 线首轮给定条件下研究已完成并获 I1 限域复核（工程 PARTIAL、科学 REFUTED）；结果已进入网络并提出下一轮问题；N059 工程回流待独立复核；自主、持续科学演化尚未证明。总体 PARTIAL。**

## 8. 本轮审计边界

- 本轮实际完成：远端 main/提交链/固定文件/网络 JSON/地图/入口/复核记录静态读取与交叉核对。
- 本轮未完成：本地 clone/worktree、网络校验命令、18 项网络单测、文档检查器、5 项工具单测的实际重跑；未替代 N059 独立复核。
- 不得把本报告写成 N059 PASS、CI PASS、完整本地复算或外部人类审计。


## 9. 构造窗口消费记录（N059）

- 消费方：构造窗口（本地仓库 `/root/scientific-evolution`，main）。
- 消费时间：2026-12-26。
- 消费内容：
  - §3/§4/§6 审计裁定已核对；N058 保持 `PARTIAL/REFUTED`、N059 按 §7.1 完成 1/1 轮独立 I1 复核（对象 `00a8e90f88550d9ccdc34642a0c20c1626097579`，复核记录 `0d377a9105c247b81744a8775c64e250faecd196:nodes/N059-n058-network-flowback-and-errata/REVIEW.md#sha256:43700ab1641704f138aebae0a7c9272bb90b823623697ab91a9906bdf8efc774`），结论 `PARTIAL`（无 BLOCKER/MAJOR；复核实际复跑全部校验/测试通过）。
  - §7.2 陈旧标题与 §7.1 文档口径发现已在 `0d377a9105c247b81744a8775c64e250faecd196` 记录修订（`REVISION.md`），旧版保留；预算 1/1 用尽，未追加第二轮，N059 维持 `PARTIAL`，不签发 PASS。
  - §7.3 已更新 `README.md`/`CURRENT.md` 为 `PARTIAL` 并保留 N058/Q_GAP04 可查询回流入口；§7.4（Q_GAP04 下一轮 C 线新预注册）、§7.5（B 线 N056 修订复核、A 线有据推进）未在本记录中执行，另立节点。
- 固定提交：`0d377a9105c247b81744a8775c64e250faecd196`（复核/修订记录）、产品 `ad3434b3bea286c836f368092ff2df6a1a0b436c`；后续收尾提交以 git 历史为准。
