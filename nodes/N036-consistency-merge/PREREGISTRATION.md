# N036 预注册：合并修复地图/入口一致性、N033 修订裁决与当前版本复跑

> **对象契约**：类型=治理/一致性合并节点；初衷=执行远端审计 `handoffs/AUDIT-20261225-a21c2f1.md` 的下一步裁决：以一个合并工作包修复 PROJECT_MAP 的 N030–N035 登记/v6 归因、同步 CURRENT/science/README 覆盖说明、逐项裁决 N033 DESIGN 九项修订、并在当前版本复跑检查器/单测/N034/N035 脚本；职责=最小一致性修复、基线 v7 升级与证据记录；边界=不新增目录/平台/CI/实验，不改历史节点结果/证据/子项目，不把 N033 提案升级为权威。

## 1. 起因与固定证据

- 直接出处：远端审计 `bc2d6aa1b3429f882d25bf4d1c13c3e16da614b0:handoffs/AUDIT-20261225-a21c2f1.md#sha256:7e47bf464bcabfa2ee68d615ba0984fffaca10ad45652b38037de2cd8ddc62a6` §4/§6：
  - D1：`PROJECT_MAP.md` 只登记至 N029，仍写“v6 由 N030 建立”（实际 N031 建立）；N030–N035 缺地图登记；
  - D2：`CURRENT.md` 地图覆盖摘要过期；
  - D3：`science/README.md` 地图摘要陈旧；
  - D4：N033 REVIEW 的 9 项修订未闭合；
  - D5：无 CI/本轮未复跑；
  - §6 建议一个合并工作包，不拆多个治理节点，之后停止纯治理扩张。
- 固定输入 `bc2d6aa1b3429f882d25bf4d1c13c3e16da614b0`：
  - `PROJECT_MAP.md` SHA-256 `d54b4de17168628a582798d94bb4fd460c1c2dbaf6215125c323103324a60c1c`
  - `CURRENT.md` `ffd8b5c70fdf37efd196935afeeab0f7d68b642e5ed90f589fd2353cd3673dc5`
  - `science/README.md` `0592f5cfebb048ebe9e104c7fb1c54c9877735ecda48676e8ca050208429637c`
  - `BASELINE.md` `9ff4622e30327e4ed468dac26c67ceae97e7e0491e1c76f9e82ba9fdf67a0b64`
  - N033 `DESIGN.md` `ed5e496ecd777b8b2bf85116a1af38711dad088361b88b858df9ca6e88bda9e7`；`REVIEW.md` `e2dd5c605f08254f9aa86c42990f78e5db0eb35e05b98e5e2f538e144f8502bb`。
- 本轮已在本工作区（固定输入 bc2d6aa）实际复跑：N034 脚本输出与提交 results 字节一致；N035 脚本 results/trace 与提交字节一致；`check_docs.py` 与 5 项单测通过（将记录于 RESULT）。

## 2. 目标与范围

1. `PROJECT_MAP.md`（N036 产品 P）：
   - §2 线表 L001 节点列表加入 N030–N035；L001 当前状态/transition_ref 增补；
   - §3 关系表追加有固定证据的 D/I 关系：N030→N031（N030 PARTIAL 阻断→N031 修正并建 v6）、N030/N031→N032（审计针对地图/归因缺口）、N032→N033（审计下一步→N033 设计）、N033→N034（设计核验→受控因果闭环）、N034→N035（对照实验→思维/自修订原型）；不虚构 N035 后续边；
   - §3.1 节点表新增 N030–N035 行（预注册/结果链接、裁定摘要、line=L001）；
   - 修正 §3.2 “v6 由 N030 依规则建立”为“v6 由 N031 承接 N030 PARTIAL 依规则建立”；
   - 不删除旧节点/关系/GAP；GAP-02 可注明 N034/N035 为合成/玩具机制证据，E6b 仍 partial。
2. 同步派生入口：
   - `CURRENT.md` 关系图覆盖说明改为反映当前地图实际范围（N001–N018 + N020–N035；N027/N028 为 handoff 任务非节点），不把节点状态表等同地图登记；
   - `science/README.md` 地图摘要改为指向 `PROJECT_MAP` 当前范围/历史覆盖说明，不再误写 N001–N018 为完整现状；
   - `README.md` 节点表登记 N036 阶段状态，不改阅读顺序；
   - 其他规范/历史/子项目不改。
3. **N033 九项修订逐项裁决**：新增 `nodes/N036-consistency-merge/N033-DESIGN-REVISION.md`，逐项列旧问题、裁决、v0.2 修正文本或拒绝理由；保持 N033 DESIGN v0.1 原文件固定不改，仍为 `PROPOSAL/RECORDED`、非权威；不创建 `SYSTEM_MODEL.md`。
4. **当前版本复跑**：记录 N034/N035 脚本字节一致、`check_docs.py`、5 项单测的实际结果；不新增 CI（记录决定：当前不新增，复评触发为明确需要自动门禁且资源/权限具备）。
5. **基线 v7**：因 `PROJECT_MAP.md` 属 v6 清单文件，复核 PASS 后由 closure 以 N036 产物 P 的 8 文件哈希建立 v7 ACTIVE，v6 SUPERSEDED 完整保留，升级记录写明旧/新、事实/反事实、验证、复核、提交；closure 不改 8 文件。

## 3. 核心判断

N030–N035 均已自述 `line_role=mainline; line_id=L001` 且有固定结果；地图缺项/v6 归因是可由固定证据直接修正的一致性错误。以一个合并节点修复地图/派生入口、对 N033 九项修订做明确裁决并建立 v7，比拆成多个治理节点更符合审计和“停止扩张纯治理”要求；这是工程/治理维护，不产生科学能力。

## 4. 预注册与验收标准

- **分析单元与边界**：`PROJECT_MAP.md`、`CURRENT.md`、`science/README.md`、`README.md`、`BASELINE.md`（仅 closure）、`nodes/N036-consistency-merge/`。不改 CHARTER/DEFINITION/GOVERNANCE/STRUCTURE/AGENTS/HANDOFF/templates/NODE、历史节点结果/证据、N033 DESIGN v0.1、子项目；不新增目录/平台/CI。
- **继承假设及状态**：审计 D1–D4 固定存在（`DOCUMENTED`）；N030–N035 线归属来自各自固定结果（`DOCUMENTED`）；关系 E/D/I 为有引用的追溯派生（`INFERRED` 但有据）；N033 仍提案（`DOCUMENTED`）。
- **反证/停止**：若 N030–N035 节点行/线归属与固定 RESULT 冲突、补造关系、改历史或 N033 被升级为权威，停止；复核未 PASS 不建 v7。
- **预期结果**：地图完整登记 N030–N035、v6 归因正确；入口覆盖说明一致；N033 九项裁决可追溯且提案不变；当前复跑证据记录；基线 v7 与 HEAD 8 文件哈希一致。
- **成功标准**：
  1. 预注册先于产品；保护文件/历史/子项目未改；
  2. PROJECT_MAP 节点表含 N030–N035 行，L001 node_refs 含 N030–N035；关系行有证据引用；v6 归因已改；无虚构边/旧记录删除；
  3. CURRENT/science/README 覆盖说明同步，不再把旧摘要当现状；
  4. N033-DESIGN-REVISION.md 覆盖 REVIEW 的 9 项，每项有裁决/修正或拒绝理由；N033 仍提案非权威；
  5. 当前复跑记录：N034/N035 输出字节一致、检查器/单测通过（closure 前/后各记录）；
  6. 1 轮独立上下文 AI 复核 PASS；closure 建基线 v7（固定 P 的 8 文件哈希），v6 SUPERSEDED 保留，closure 后 8 文件哈希与 v7 一致；`check_docs`/5 项测试通过。
- **失败/停止标准**：虚构关系/改历史/改 N033 权威/无复核建 v7/哈希不符/复核未 PASS；超预算（1 轮）停止记录。
- **验证方法**：独立复核 diff/保护文件/地图证据/覆盖说明/N033 修订表/复跑输出/v7 哈希/检查器/单测。
- **证据要求**：完整 40 位 commit + 路径 + 64 位 SHA-256；关键结论标证据状态。
- **复核预算、轮次与独立性**：1 轮独立上下文 AI 复核；非外部人类/无前史窗口；超预算停止。
- **预算**：1 份合并一致性修订 + N033 修订裁决 + 当前复跑 + 1 轮复核 + v7 closure；无网络/实验/平台。
- **禁止事项**：不预装权重/关系表/隐藏优先级/完整因果图；不改历史/规范/子项目；不建 CI/目录/平台；不把 N033 升级权威或把 v7 当科学能力。
- **修订规则**：可修订并保留旧记录；N033 v0.1/旧地图/旧基线保留。

## 5. 预期与不预填结论

实施、复核与 closure 见 [RESULT.md](RESULT.md)；本预注册不预填结论。
