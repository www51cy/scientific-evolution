# N036 结果：合并修复地图/入口一致性、N033 修订裁决与当前复跑

> **对象契约**：类型=治理/一致性合并节点结果；初衷=执行审计下一步裁决：修复地图/入口、裁决 N033 九项修订并复跑当前版本；职责=记录地图补登记、入口同步、N033 修订附注、复跑证据与基线 v7；边界=不改历史/规范/子项目，不建 CI/平台，不把 N033 升级权威。

## 1. 预注册与固定版本

- 预注册：`nodes/N036-consistency-merge/PREREGISTRATION.md`。
- 预注册提交：`d81e9754b08984f70ef11a76fd38cc7467590782`。
- 阶段状态：`PENDING`（产品修改已形成，待独立复核与 closure 建 v7）。

## 2. 实施摘要

- `PROJECT_MAP.md`：L001 node_refs 加入 N030–N035；新增 N030–N035 节点行；追加有证据的 D/I 关系（N030→N031；N030/N031→N032；N032→N033；N033→N034；N034→N035）；修正 §3.2 v6 归因为 N031 承接 N030 PARTIAL 建立；GAP-02 注明 N034/N035 为合成/玩具机制证据、E6b 仍 partial。
- `CURRENT.md`/`science/README.md`：同步地图覆盖说明（N001–N018 + N020–N026、N029–N035；N027/N028 为 handoff 任务）与基线说明；登记 N036 阶段状态；`README.md` 加 N036 行/目录。
- 新增 `nodes/N036-consistency-merge/N033-DESIGN-REVISION.md`：逐项裁决 N033 REVIEW 九项，全部采纳为未来 DESIGN v0.2 修订内容；不修改固定 DESIGN v0.1，仍为未采纳 PROPOSAL。
- 当前版本复跑（在固定输入 `bc2d6aa` 工作区执行）：N034 脚本输出与提交 `results.json` 字节一致；N035 脚本 `results.json`/`trace.md` 与提交字节一致；`check_docs.py` 通过、5 项单测通过。
- 不新增 CI（决定：当前证据不要求；复评触发为明确需要自动门禁且具备资源/权限；不以无 workflow 直接判必须新增）。
- `BASELINE.md` v7 将在复核 PASS 后由 closure 写入（固定 N036 产物 P 的 8 文件哈希，v6 SUPERSEDED 保留）。

## 3. 阶段验证

- 待固定产物提交前复跑检查器/单测/脚本；待独立复核。

## 4. 阶段裁定

- 工程/治理验收：`PENDING`
- 科学/经验裁定：`N/A`
- 理由：待独立复核与 closure 基线 v7。
