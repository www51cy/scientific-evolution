# N022：统一入口中的待复核节点与升级表述并完成地图修订收尾

> **对象契约**：类型=治理/修订节点；初衷=N021 复核 `PARTIAL` 指出 PROJECT_MAP 第 25/78 行仍指 N020 待复核/建 v4、HANDOFF 仍指 N020 PENDING/N019 PARTIAL，且 N021 预注册“线表不变”与“全文表述统一”冲突；职责=显式允许修订 L007 状态/当前节点说明（不改线归属/问题/证据/关系），统一所有入口为通用“待复核见 CURRENT/README；后续复核 PASS 后建 v4”的表述；边界=不改地图实质内容/历史/受保护文件，不超预算；复核 PASS 后按 BASELINE 规则建 v4。

## 1. 起因与出处

- 直接出处：[N021 REVIEW](../N021-entry-fix/REVIEW.md)、[N021 RESULT](../N021-entry-fix/RESULT.md)（提交 `12fab7c`）。
- N021 通过：CURRENT 主状态/升级句修复、地图内容未动、README N021 PENDING、保护文件/检查器/预注册顺序。
- 未通过：PROJECT_MAP 第 25/78 行仍指 N020 待复核/建 v4；HANDOFF 第 18 行仍指 N020 PENDING/N019 PARTIAL；预注册“线表不变”与“全文表述统一”内部冲突。
- 本节点明确修订范围包含 PROJECT_MAP L007 的 transition_ref 措辞与当前修正节点说明（不改变 L001–L007 归属、问题、节点、证据、E/D/I/N 关系、GAP），并清理 HANDOFF/CURRENT/README 的节点/升级表述。

## 2. 目标

1. `PROJECT_MAP.md`：
   - 第 11 行基线行改为“当前 v3；后续复核 PASS 后按 `BASELINE.md` 升级规则建 v4”，不绑定具体待复核节点；
   - L007 `transition_ref` 中 N019/N020 为 PARTIAL 记录；待复核状态以 `CURRENT.md`/`README.md` 为准；后续复核 PASS 后按 BASELINE 规则建 v4 并归入 L007；
   - 节点证据表下方 N020 修正说明改为通用：N019/N020 为 PARTIAL 停止记录；当前待复核节点/状态以 CURRENT/README 为准；复核 PASS 后归入 L007 并更新本表；
   - 不改线归属/问题/节点/证据链接/关系表/GAP。
2. `HANDOFF.md` 第 18 行改为通用：当前待复核节点与状态以 `CURRENT.md`/`README.md` 状态表为准，旧记录保留（去除具体 N020/N019 待复核字样）。
3. `CURRENT.md`：
   - 所有升级/基线句统一为“当前 v3；后续复核 PASS 后按 `BASELINE.md` 升级规则建立 v4”，不再绑定旧节点；
   - 历史基线 v2 标注改为“已由 v3 取代”；
   - 状态行 N001–N021 已裁定/停止；N022 PENDING；加入 N022 行。
4. `README.md`：加入 N022 PENDING 行/目录，状态文字同步。
5. 复核 PASS 后按 `BASELINE.md` 升级规则建立 v4（N022 产物提交下规范/执行/地图文件完整 commit+路径+SHA-256；v1/v2/v3 保留并标历史；升级记录含差异、事实/反事实、验证、复核/裁定、提交）；产品提交不改旧基线。
6. 不改 CHARTER/DEFINITION/STRUCTURE/AGENTS/历史 N001–N021/子项目/旧基线；不改 L001–L006 内容；L007 仅上述措辞允许改，不改归属/问题/节点/证据/关系。

## 3. 核心判断

N019/N020 地图证据已满足；剩余是旧节点名在这些入口里反复出现导致每次修复带入新矛盾。将待复核/升级表述改为通用引用（指向 CURRENT/README/BASELINE）即可消除循环 stale 问题，并完成 v4 收尾。

## 4. 预注册与验收标准

- **分析单元与系统边界**：`PROJECT_MAP.md`、`HANDOFF.md`、`CURRENT.md`、`README.md`、N022 记录；复核后 `BASELINE.md` v4；不改其他文件。
- **预期结果**：入口无旧节点待复核/升级矛盾，地图修订生效，baseline v4。
- **成功标准**：
  1. 活跃文档（PROJECT_MAP/HANDOFF/CURRENT/README）不再出现“N020 待复核”“N021 待复核”“N019 复核 PASS 后…升级 v4”“N020 复核后按规则建 v4”“本轮 N020 PENDING”“本轮待复核”等旧专属句；待复核状态统一指向 `CURRENT.md`/`README.md`，升级统一指向“后续复核 PASS 后按 `BASELINE.md` 升级规则建 v4”；
  2. `CURRENT.md` 当前 v3/历史 v2 已由 v3 取代；N001–N021 已裁定/停止、N022 PENDING；README/CURRENT 状态与行一致；
  3. `PROJECT_MAP.md` 线归属/问题/节点/证据链接/E-D-I-N 关系/GAP 与 N020 产物 `5aa8959` 相比除 L007 transition_ref 与当前修正说明、基线行外完全相同（diff 审查）；无 `non_science_history` 活跃出现；
  4. HANDOFF 第 18 行为通用待复核状态说明；
  5. 复核 PASS 后 closure 写 baseline v4（至少 8 文件在 N022 产物提交的完整 commit+path+SHA-256；v1/v2/v3 保留并标历史；升级记录含差异/事实反事实/验证/复核裁定/提交）；产品提交不改旧基线；
  6. `python3 -B tools/check_docs.py` 与单测通过；CHARTER/DEFINITION/STRUCTURE/AGENTS/历史 N001–N021/子项目/BASELINE 未改；未恢复旧状态机；
  7. 预注册先于产物固定提交；产物与复核绑定固定提交；独立上下文复核 1 轮内 `PASS`；非 PASS 停止记录不追加。
- **失败或停止标准**：旧专属待复核/升级句仍在；地图实质内容/关系/证据被改；受保护文件/历史/旧基线被改；检查器失败；1 轮未通过。
- **验证方法**：独立上下文 AI 复核者全文 grep 旧专属句、逐项核对入口状态/基线、diff 地图 L001–L007 内容（允许项外不变）、运行检查器/单测。
- **证据要求**：预注册先提交；产物后提交；复核/结果与 baseline v4 绑定固定提交；引用按完整 commit+路径+SHA-256。
- **预算**：1 份最小入口统一、1 轮独立复核、无网络、无实验运行；超出停止记录。
- **禁止事项**：不预装权重/语义映射/目标关系表/隐藏优先级/完整因果图；不恢复旧状态机/许可/账本；不改历史/保护文件/子项目/旧基线；不超预算追加复核。
- **修订规则**：本预注册与产物可修订，记录旧/新/可比状态、依据、显式裁定；不得静默覆盖。

## 5–9. 实施、证据、裁定与下一步

记录于 [RESULT.md](RESULT.md)；本预注册不预填结论。
