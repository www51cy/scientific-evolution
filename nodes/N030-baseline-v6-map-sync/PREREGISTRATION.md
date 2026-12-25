# N030 预注册：修复基线 v5 漂移并补登记 PROJECT_MAP N020–N026/N029

> **对象契约**：类型=治理/基线节点；初衷=修复已发现且反复保留的两项一致性缺口：`BASELINE.md` 仍把 v5 标为 ACTIVE 而 `STRUCTURE.md`/`HANDOFF.md` 已变；`PROJECT_MAP.md` 未登记 N020–N026 等后续节点及关系；职责=按现有基线升级规则建立 v6（保留 v5）、以固定节点证据补全地图、澄清 HANDOFF §3 与 N029 写入规则的张力、同步入口；边界=不改历史节点结果/固定证据/子项目，不新增目录/平台/实验，不重写 v1–v5 历史。

## 1. 起因、出处与继承

- 直接问题（固定证据）：
  - `handoffs/N024-N026-independent-consumption-result.md`（提交 `8913087299d8a797c385121bffca4623ac47ee9e`，SHA-256 `a6ff245326e82ae8b6b0051a72ead6904eb018f77d1121560272beeb6dfffdab`）§6 记录：`BASELINE.md` 仍把 v5 标为 ACTIVE，而 `STRUCTURE.md`（N025 改）与 `HANDOFF.md`（N024/N029 改）哈希与 v5 清单不同；`PROJECT_MAP.md` 未登记 N020–N026。
  - N029 结果（`4add4e2d273b8a51464d3ada47e1632bd4d0327e:nodes/N029-handoff-state-protocol/RESULT.md#sha256:bb7cf104b87a90799f431e6962e331b4afad44c08eed54819a8dbfabb858444f`）§4/§8 明确基线 v5 漂移、`PROJECT_MAP` 缺项、HANDOFF §3 与 §4 张力为后续未决项。
  - `BASELINE.md` §基线的性质/升级规则要求：基线内规则修订必须产出新版本、列旧/新差异与固定哈希、给出事实/反事实依据、独立复核与显式裁定，旧版保留。
- 当前固定状态（`4add4e2d273b8a51464d3ada47e1632bd4d0327e`）：
  - `BASELINE.md` 顶部仍为 `当前基线：v5`、`状态：ACTIVE`、固定提交 `7c3554bea4ad2a5bc8c748e6afdc56a108c0ba6c`；
  - `HANDOFF.md` 仍写“当前基线 v5”“基线 v5”，§3 写写入者按独立分支/明确文件职责后由科研经理合并 main，§4 已改为按任务文件直接 main 或指定分支/PR；
  - `PROJECT_MAP.md` §3.1 节点表只到 N019；§2 线表仍以 N001–N018/N019/N020 状态描述；N020–N026、N029 未登记；`CURRENT.md` 仍写“N001–N024 为科学演化系统自身演化历史”。
- 委方指令“远端更新了。执行下一步裁决”作为外部触发；本节点由上述真实缺口与 N029 结果引出，不是无出处启动。

## 2. 目标与范围

1. **建立基线 v6**（closure 阶段，复核 PASS 后）：
   - 固定 N030 产物提交 P，计算 v6 清单 8 个规范/执行/结构/地图文件完整 commit+path+SHA-256（`CHARTER.md`、`DEFINITION.md`、`GOVERNANCE.md`、`STRUCTURE.md`、`AGENTS.md`、`HANDOFF.md`、`templates/NODE.md`、`PROJECT_MAP.md`）；
   - 在 `BASELINE.md` 增加 v6 ACTIVE 节（固定 P、建立节点 N030、与 v5 差异、验证/独立复核/裁定）；将 v5 改标 `SUPERSEDED` 并完整保留其清单/历史；v1–v4 保持历史；升级记录追加一行。
2. **补全 `PROJECT_MAP.md` 最小登记**：
   - §3.1 节点表加入 N020–N026、N029（含其线归属、预注册/结果链接、裁定摘要）；保留 N019 之后原有历史行；
   - §2 线表：把 N020–N022 归入 L007（与既有 L007 范围一致），N023 归 L001（science 资产/方法继承机制）；N024、N025、N029 归 L006（远端多窗口协作/握手闭环延续），N026 归 L001（真实经验周期/E6b 检验）；更新 L001/L006/L007 的 node 列表与状态/说明，保留旧线与失败记录；不新增未经证据的线；
   - §3 关系表追加有固定证据的 D/I/E 关系：N019→N020→N021→N022（N020/N021 PARTIAL、N022 PASS）、N024→N025（N024 复核/结果→`STRUCTURE` 缺口）、N024/N027handoff→N029（N029 预注册引索引闭合问题；N027 为 handoff 任务而非节点，如实注明）、N025→N026（下一步方向/方法继承；N026 主证据为 PR001 固定结果，如实写弱/部分）；N023 关系只写有证据者，不补造；
   - 更新 GAP-02 行，说明 N026 提供受控 PR001 上的初始后继选择/经验周期但 E6b 仍未达 `met`（依据 N026 RESULT 与消费复核）；其他 GAP 不改或保留；
   - 不修改历史节点固定文件/结果，不伪造因果边/权重。
3. **协调 `HANDOFF.md` 规则文字**：
   - §0 中“当前基线 v5/基线 v5”改为以 `BASELINE.md` 为准（历史版本保留）；
   - §3 写入规则澄清：节点/规范修改仍先预注册、按复核/裁定合并 main；任务文件明确授权直接写 main 的结果按任务 §4 边界提交，结果存在不等于验收；不改变其他规则。
4. **同步入口派生状态**：`CURRENT.md` 更新过期的 N001–N024 行、关系图覆盖说明、节点状态、N030 阶段行；`README.md` 加 N030 行和目录项。Closure 更新 N030 状态为 PASS，不修改 v6 清单文件。
5. **不在本节点范围**：执行 N028（其要求无前史独立窗口，本窗口有前史不能承担）；不改 `STRUCTURE.md` 本身（N025 已完成）；不改 `GOVERNANCE.md`/`AGENTS.md`/`CHARTER.md`/`DEFINITION.md`/`science/`/子项目；不建自动触发、检查器平台或新目录；不运行新科学实验。

## 3. 核心判断

当前 v5 的 ACTIVE 状态与 HEAD 规范文件不一致，已经使“当前基线”不可信；`PROJECT_MAP` 缺失 N020–N026/N029 使演化链不可恢复；HANDOFF §3 还保留与现行任务写回约定的冲突。通过一次固定产物快照建立 v6、以节点固定证据补全地图并澄清规则，可修复治理一致性而不改写旧历史；这是必要的工程/治理维护，不产生科学能力或 E6b 进展。

## 4. 预注册与验收标准

- **分析单元与系统边界**：`PROJECT_MAP.md`、`HANDOFF.md`、`CURRENT.md`、`README.md`、`BASELINE.md`（仅 closure）、`nodes/N030-baseline-v6-map-sync/`。不改历史节点/任务/结果、CHARTER/DEFINITION/GOVERNANCE/AGENTS/STRUCTURE/`science/`/子项目；不复写 v5 旧清单内容（仅加 SUPERSEDED 标记与保留）。
- **继承假设及状态**：v5 仍引用旧 `STRUCTURE`/`HANDOFF` 哈希（`DOCUMENTED`）；补登记关系可从固定节点记录核验（`DOCUMENTED` 对节点存在/裁定，因果/线归属为 `INFERRED` 追溯派生）；v6 可恢复当前规范快照一致性（`假设`，验收检验）。
- **对问题/框架本身的反证**：若 v5 与当前文件其实无差异、或地图已有登记、或现有基线规则允许 ACTIVE 指向历史快照而无需新版本，则本节点前提不成立；若补登记需要补造关系/改历史，则停止不补造。若新基线未被独立复核或哈希不匹配，不得判 PASS。
- **预期结果**：`BASELINE.md` 当前 ACTIVE 为 v6，v6 清单 8 文件哈希与 fixed P 一致，v5 变 SUPERSEDED 且完整保留；`PROJECT_MAP` 节点/关系/线表登记 N020–N026/N029 且每项有固定证据；`HANDOFF` 不再写 v5/不再与 §4 冲突；入口状态一致。
- **成功标准**：
  1. 预注册先于产品提交；
  2. `PROJECT_MAP.md` 新增 N020–N026、N029 节点行；每条线归属、关系表明与节点结果一致，无虚构边；`PROJECT_MAP` 的既有节点/旧记录保留；
  3. `HANDOFF.md` 当前基线引用改为 `BASELINE.md`（不硬写 v5），§3 与 §4 写回规则一致且不改变 §4 单一写入/追加消费协议；
  4. Product commit P 包含最终 `PROJECT_MAP`/`HANDOFF`（及可选 CURRENT/README），closure `BASELINE.md` v6 清单完整 8 个 `P:path#sha256` 且重算一致；v5 完整保留并标历史；
  5. v5→v6 差异事实/反事实依据、验证方法、独立复核/裁定、升级记录齐全；
  6. closure 后 current baseline 文件（8 个）与 v6 清单一致（closure 不改这 8 个）；`check_docs.py` 与 5 项单测通过；未改保护文件/历史/子项目；1 轮独立上下文 AI 复核 PASS。
- **失败或停止标准**：touch 保护文件/历史/旧 v5 清单；哈希不一致；地图补造边/改旧记录；HANDOFF §3/§4 矛盾未解；独立复核未 PASS；超预算。
- **验证方法**：独立复核核对 prereg 先于产品、diff 范围、地图证据链接/结论、HANDOFF 文本、重算 v6 清单哈希、检查 v5 保留与基线升级记录、运行检查器/单测。
- **证据要求**：完整 40 位 commit + 路径 + 64 位小写 SHA-256；不短哈希/分支作为最终证据。
- **复核预算、轮次与独立性**：1 轮独立上下文 AI 只读复核；声明非外部人类/非无前史独立窗口；超预算停止。
- **预算**：1 次地图/规则/基线文档修订 + 1 轮复核；无网络/实验/新平台。
- **禁止事项**：不预装权重/语义映射/目标关系表/隐藏优先级/完整因果图；不修改历史节点/子项目/旧 v5 清单；不建自动调度/检查器平台；不把基线上线当作科学能力或 E6b 达成。
- **修订规则**：可修订，须记录旧/新状态、因果/事实依据、可比状态、显式裁定并保留旧记录。

## 5. 预期与不预填结论

实施、复核与裁定见 [RESULT.md](RESULT.md)；本预注册不预填结论。
