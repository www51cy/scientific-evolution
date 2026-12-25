# N021：修复 N020 残留入口矛盾并完成关系图修订

> **对象契约**：类型=治理/修订节点；初衷=N020 独立复核 `PARTIAL` 只指出 `CURRENT.md` 第 24 行仍写“N019 复核 PASS 后升级 v4”、与 N019 PARTIAL/N020 PENDING 矛盾，及少量含混基线措辞；职责=最小修复入口措辞并保留 N020 地图字段/节点证据表与 N019 科学演化主线内容；边界=不改地图主线/分支/关系和历史，不改受保护文件，不超预算；复核 PASS 后按 BASELINE 规则建 v4。

## 1. 起因与出处

- 直接出处：[N020 REVIEW](../N020-map-evidence-fix/REVIEW.md)、[N020 RESULT](../N020-map-evidence-fix/RESULT.md)（提交 `ba6803c`）。
- N020 已通过：PROJECT_MAP 线 origin_ref/transition_ref、N001–N019 节点证据表、HANDOFF 待复核说明、检查器/测试、保护文件、预注册顺序。
- 未通过：`CURRENT.md` 第 24 行旧升级句；非阻断的 CURRENT 第 21 行历史基线 v2、PROJECT_MAP 第 11 行含混升级表述。
- 本节点新开始由上述复核项引出；不改变地图内容判断。

## 2. 目标

1. `CURRENT.md`：第 24 行改为与当前状态一致（N021 复核 PASS 后按 BASELINE 升级 v4；不再出现“N019 PASS 后升级 v4”）；可澄清第 21 行“历史基线 v2”字样；
2. `PROJECT_MAP.md` 第 11 行改为准确当前/待升级表述，不改线表/关系/节点证据表/GAP；
3. `README.md` 加入 N021 PENDING 行与目录，状态文字一致；`CURRENT.md` 加入 N021 PENDING 行；
4. 复核 PASS 后按 `BASELINE.md` 升级规则建立 v4（N021 产物提交下规范/执行/地图文件完整 commit+路径+SHA-256，v1/v2/v3 保留，升级记录齐全）；产品提交不改旧基线；
5. 不改 CHARTER/DEFINITION/STRUCTURE/AGENTS/历史节点 N001–N020/子项目/旧基线；不改变 L001–L007 判断/关系。

## 3. 核心判断

N020 地图证据已满足；唯一阻断是入口旧句，最小措辞修复即可生效。若仍有旧升级句或新矛盾则不可 PASS。

## 4. 预注册与验收标准

- **分析单元与系统边界**：`CURRENT.md`、`PROJECT_MAP.md`、`README.md`、N021 记录；复核后 `BASELINE.md` v4；不改其他文件。
- **预期结果**：入口一致，N020 地图修订生效，baseline v4。
- **成功标准**：
  1. `CURRENT.md` 不再出现“N019 复核 PASS 后…升级 v4”；当前待复核为 N021 PENDING，N019/N020 为 PARTIAL 停止；升级表述统一指向 N021 PASS 后 v4；
  2. `PROJECT_MAP.md` 第 11 行及全文升级表述与当前 v3→N021 后 v4 一致；线表/关系/节点证据表/GAP 内容不变；
  3. `README.md`/`CURRENT.md` 加入 N021 PENDING 行/目录，状态文字一致；
  4. 复核 PASS 后 closure 写 baseline v4（至少 8 文件在 N021 产物提交的完整 commit+path+SHA-256；v1/v2/v3 保留并标历史；升级记录含差异/事实反事实/验证/复核/裁定/提交）；产品提交不改旧基线；
  5. `python3 -B tools/check_docs.py` 与单测通过；CHARTER/DEFINITION/STRUCTURE/AGENTS/N001–N020/子项目/BASELINE 未改；未恢复旧状态机；
  6. 预注册先于产物固定提交；产品与复核绑定固定提交；独立上下文复核 1 轮内 `PASS`；非 PASS 停止记录不追加。
- **失败或停止标准**：旧升级句/矛盾仍在；地图内容被改动；受保护文件/历史/旧基线被改；检查器失败；1 轮未通过。
- **验证方法**：独立上下文 AI 复核者逐句检查 CURRENT/PROJECT_MAP/README 与状态，diff 确认地图线表/证据表未变、保护文件未改，运行检查器/单测。
- **证据要求**：预注册先提交；产物后提交；复核/结果与 baseline v4 绑定固定提交；引用按完整 commit+路径+SHA-256。
- **预算**：1 份最小措辞修复、1 轮独立复核、无网络、无实验运行；超出停止记录。
- **禁止事项**：不预装权重/语义映射/目标关系表/隐藏优先级/完整因果图；不恢复旧状态机/许可/账本；不改历史/保护文件/子项目/旧基线；不超预算追加复核。
- **修订规则**：本预注册与产物可修订，记录旧/新/可比状态、依据、显式裁定；不得静默覆盖。

## 5–9. 实施、证据、裁定与下一步

记录于 [RESULT.md](RESULT.md)；本预注册不预填结论。
