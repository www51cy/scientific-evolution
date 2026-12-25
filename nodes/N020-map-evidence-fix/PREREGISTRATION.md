# N020：补全主线/支线 origin_ref、transition_ref 与节点证据并修复入口状态

> **对象契约**：类型=治理/修订节点；初衷=N019 独立复核 `PARTIAL` 指出 PROJECT_MAP 线表缺 `origin_ref`/`transition_ref`、未逐节点绑定证据路径，HANDOFF/CURRENT/README 状态仍有旧基线与 N019 PENDING 矛盾；职责=最小补齐地图证据字段与节点证据表，修复入口状态，保留 N019 真实演化主线和 N001–N018 归属；边界=不改 CHARTER/DEFINITION/STRUCTURE/AGENTS/历史节点/子项目/旧基线，不改地图主线/分支判断，不超预算；复核 PASS 后按 BASELINE 规则建 v4。

## 1. 起因与出处

- 直接出处：[N019 REVIEW](../N019-map-actual-evolution/REVIEW.md)、[N019 RESULT](../N019-map-actual-evolution/RESULT.md)（提交 `17c6966`）。
- N019 已通过：根/主线 L001/分支 L002–L007 覆盖 N001–N018、E/D/I/N 关系、GAP-01–06、GOVERNANCE/template 去除 `non_science_history`、保护文件未改、检查器/测试通过。
- 未通过：线表缺 `origin_ref`/`transition_ref`，节点列仅 ID 无路径/结果；HANDOFF 未纳入待复核状态；CURRENT 第 15 行仍基线 v2 与第 23 行 v3 矛盾、旧 baseline v2 措辞；README BASELINE 描述旧。
- 本节点新开始由上述复核项引出；只补证据字段/入口状态，不改变主线/分支判断。

## 2. 目标

1. `PROJECT_MAP.md`：
   - 线表每行补齐明确的 `origin_ref`（来源节点/问题/证据/外部输入）与 `transition_ref`（转换依据/结果/旧线保留/复核裁定/当前状态来源）；
   - 新增节点证据表：N001–N018 每行绑定线归属、节点目录、`PREREGISTRATION.md`/`RESULT.md` 相对链接与结果/裁定（PASS/PARTIAL/INCONCLUSIVE 等）；
   - 保留根科学问题、L001–L007 归属、E/D/I/N 关系表、GAP-01–06、派生非权威/非许可/非状态机声明。
2. `HANDOFF.md`：在开工恢复处增加“当前待复核节点与状态以 CURRENT/README 状态表为准（本轮 N020 PENDING；N019 PARTIAL 停止；旧记录保留）”。
3. `CURRENT.md`：删除第 15 行过期的基线 v2 句子（基线版本统一引用 `BASELINE.md` 当前状态）；将 N019 状态置 `PARTIAL`，加入 N020 `PENDING`；修复“后续如建立 baseline v2”旧措辞为通用“后续新基线按 BASELINE 升级规则”；状态行明确 N001–N019 已裁定/停止，N020 待复核。
4. `README.md`：更新 `BASELINE.md` 说明为“周期参照基线与升级/回退规则”；加入 N020 `PENDING` 行与目录；状态文字一致。
5. 复核 PASS 后按 `BASELINE.md` 升级规则建立 baseline v4（N020 产物提交下规范/执行/地图文件完整 commit+路径+SHA-256；v1/v2/v3 保留并标历史；升级记录含旧/新差异、事实与反事实、验证、复核/裁定、提交）；产品提交不改旧基线。
6. 不修改 CHARTER/DEFINITION/STRUCTURE/AGENTS/历史 N001–N019/子项目；不改变 L001–L007 归属/关系；不恢复旧状态机；不引入外部概念。

## 3. 核心判断

N019 地图方向与归属成立；剩余问题是证据字段和入口状态不一致。为每线补 origin_ref/transition_ref、逐节点补路径/结果并同步入口后，地图即可作为可追溯的 N001–N018 科学演化历史使用。若仍缺字段或保留旧基线矛盾，则不可视为完成。

## 4. 预注册与验收标准

- **分析单元与系统边界**：`PROJECT_MAP.md`、`HANDOFF.md`、`CURRENT.md`、`README.md`、N020 记录；复核后 `BASELINE.md` v4；不改 L001–L007 判断、历史节点/子项目/受保护正文/旧基线。
- **预期结果**：可追溯地图证据字段/节点证据表与一致入口状态。
- **成功标准**：
  1. PROJECT_MAP 线表每条 L001–L007 均含明确 `origin_ref` 与 `transition_ref` 列/内容；`origin_ref` 指向节点/根问题/外部输入，`transition_ref` 指向结果/返回/停止/旧线保留/复核裁定；
  2. 新增节点证据表覆盖 N001–N018 每节点恰好一次，列为 node_id/line/PREREGISTRATION/RESULT 链接/裁定或结果（与各 RESULT 一致）；N019 记录为 PARTIAL；
  3. 保留根科学问题、L001 active、L002–L007 覆盖（无遗漏/重复冲突）、E/D/I/N 关系表、GAP-01–06、派生非权威声明；无 `non_science_history` 于活跃地图/治理/模板；
  4. HANDOFF 含当前待复核状态说明（N020 PENDING、N019 PARTIAL、以 CURRENT/README 为准）；
  5. CURRENT 无基线 v2/v3 矛盾（只引用 BASELINE 当前状态或 v3）；无旧 baseline v2 短语；N019 PARTIAL、N020 PENDING、主线 L001/分支/历史状态一致；README 行/目录/描述同步；
  6. 复核 PASS 后 closure 建 baseline v4（8 个文件完整 commit+path+SHA-256，v1/v2/v3 保留，升级记录齐全）；产品提交不改旧基线；
  7. `python3 -B tools/check_docs.py` 与单测通过；CHARTER/DEFINITION/STRUCTURE/AGENTS/N001–N019/子项目未改；预注册先于产物；1 轮复核 `PASS`（非 PASS 停止记录不追加）。
- **失败或停止标准**：线缺 origin_ref/transition_ref；节点证据表遗漏/结果不一致；入口仍矛盾；改变 L 归属/关系；修改历史/受保护文件/子项目/旧基线；检查器失败；1 轮未通过。
- **验证方法**：独立上下文 AI 复核者逐行检查地图字段与节点表对 RESULT 一致性、抽查 origin/transition 证据链接、核对入口文本/状态、diff 受保护文件、运行检查器/单测。
- **证据要求**：预注册先提交；产物后提交；复核/结果与 baseline v4 绑定固定提交；引用按完整 commit+路径+SHA-256。
- **预算**：1 份最小补齐与入口修复、1 轮独立复核、无网络、无实验运行；超出停止记录。
- **禁止事项**：不预装权重/语义映射/目标关系表/隐藏优先级/完整因果图；不恢复旧状态机/许可/账本；不伪造历史关系；不把 N001–N019 排除为非科学；不改历史/受保护正文/子项目/旧基线；不超预算追加复核。
- **修订规则**：本预注册与产物可修订，记录旧/新/可比状态、依据、显式裁定；不得静默覆盖。

## 5–9. 实施、证据、裁定与下一步

记录于 [RESULT.md](RESULT.md)；本预注册不预填结论。
