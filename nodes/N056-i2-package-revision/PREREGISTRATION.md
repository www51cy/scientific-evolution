# N056 预注册：N055 I2 准备包的后继修订与语义边界/源漂移修复

> **对象契约**：类型=修订/验证节点；初衷=执行 N055 远端审计 §7：先修订准备包——明确 V2 干预对象与残余语义线索边界（不遮罩则缩小 V2 假设与结论范围）、扩充语义审查、构建脚本固定源 SHA fail-closed、保留旧包并供独立复核；职责=产出修订包、语义边界、更新 RUBRIC/PROTOCOL/manifest、可复算脚本；边界=不启动 I2/模型会话/变体实验；不改网络/地图/规范/历史/子项目/既有 handoff/N055 旧包；不把准备包/修订当 I2/E6b；保留 N055 PARTIAL、N054 限域、I2 NOT EXECUTED。

## 1. 起因与固定出处

- 直接出处：远端审计 `6cc060cd0ec0fb8da8c6558c6b772610971d3273:handoffs/20261226-n055-audit-and-next-step.md#sha256:f3a368e969a83146a25a1de6d3ac3f11738300b9172236e025852785a4859bf2` §7：
  1. 明确 V2 干预对象；若不遮罩原型/自修订/方法选择线索，必须缩小 V2 预注册假设与结论范围；
  2. 机器扫描仅必要条件；做字段级语义审查、固定允许/禁止信息，由未参与 N055 独立窗口复核实际 V2 JSON；
  3. 源网络 SHA 绑定到构建脚本，漂移 fail closed；
  4. 对 RUBRIC/PROTOCOL/TASK/view 整体独立复核；通过后才另立真正 I2 执行预注册；
  5. 只有隔离环境证明成立且执行预注册通过独立复核，才运行至少 8 个 I2 会话；否则停止/I1；
  6. N051–N055 地图/网络覆盖/工具/lifecycle 另立工作。
- 固定源提交：`6cc060cd0ec0fb8da8c6558c6b772610971d3273`（当前 main HEAD）。
- 固定引用：
  - N055 RESULT：`6cc060cd0ec0fb8da8c6558c6b772610971d3273:nodes/N055-i2-preparation-package/RESULT.md#sha256:9ccd9dcafd9fedc092744c54f599ab5d1e0542b22a6e85bc757fd1f86cae2cbd`；REVIEW：`6cc060cd0ec0fb8da8c6558c6b772610971d3273:nodes/N055-i2-preparation-package/REVIEW.md#sha256:6d201ac2d0e5ffd7efec14cc42ed3eba5590baa845234f21b3662ead954213cf`。
  - N055 修订后包 manifest：`ef270814038a63a9877196543fbd82c8128812b6:nodes/N055-i2-preparation-package/package/manifest.json#sha256:dd5f3c6ce380a21faeb3b255070dbf40f51dc93c66f349c9719ced8e1653f685`；build_package.py `ef270814038a63a9877196543fbd82c8128812b6:nodes/N055-i2-preparation-package/build_package.py#sha256:2ea4889695b7609fcd0d019a527b71e3166b8c5455947576f6f4136cefd6371d`。
  - 源网络：`7e494e98669f71249cefcb8866d3882dfa91ba80:science/network/network.json#sha256:c0ce622cce5d4a78725be7bd989edbed955aa8ad7ca544046613588c7fffce3a`。
- 继承事实：N055 `PARTIAL`（3 阻塞修订未再复核，且远端审计发现 V2 残余原型/自思维/方法选择线索）；N053 `PARTIAL`；N054 设计文档限域 `PASS`；I2 `NOT EXECUTED/NOT SATISFIED`；E6b `partial`；N041 `INCONCLUSIVE`；N044/N049 `PARTIAL`；N050 限 I1 `SUPPORTED`；GAP-01 未开始；MW-001 `RECORDED`。

## 2. 目标与修订范围（全部在新节点 `nodes/N056-i2-package-revision/`，不改 N055 产物）

1. **明确 V2 干预边界并缩小假设**：
   - 决定：V2 **不再声称**“去除所有目标语义线索/纯开放问题入口隐藏”；它保留拓扑/原型/自修订/方法选择/能力线索，只做既定部分遮罩（开放问题 ID/标题/known_gaps 等有限遮罩）。
   - 因此 V2 仅作**探索性/混杂未清除的对照臂**，不得触发 `target_branch_sensitive` 或 `provenance_sensitive_only`；V2 与基线差异若 V1/V3 无对应差异，一律记 `indeterminate_unusable`/不可归因；V2 不参与因果结论，仅描述性报告。
   - 在 `SEMANTIC_BOUNDARY.md` 中逐字段列 V2 实际保留的目标线索（原型/自思维/方法选择/能力/拓扑/根目标说明）与禁止解释、允许保留的根目标信息、禁止暴露的实验目标信息；由独立复核者核对实际 JSON。
2. **准备包修订副本** `package/`：从源网络按 N055 build 逻辑重建 baseline/v1/v2/v3 full+view（保留 N055 的路径清洗/视图结构；不修改 N055 包）；但 manifest/协议/rubric 修订：
   - `build_package.py` 内固定源网络 SHA-256 `c0ce622cce5d4a78725be7bd989edbed955aa8ad7ca544046613588c7fffce3a`，不匹配即 **fail closed** 退出非零并不写包；manifest 记录 `source_sha_checked=true`、`semantic_boundary` 与 V2 residual 语义线索扫描；
   - 新增 `SEMANTIC_BOUNDARY.md` 与 `SEMANTIC_SCAN.json`（或 manifest 内字段）：对 V2 view 扫描原型/自修订/思维/方法/问题选择/能力/拓扑/根目标等词与节点 ID，明确列出残余并声明边界；
   - `RUBRIC.md` 修订：V2 仅探索/描述臂，不参与 target/provenance 因果分类；`target_branch_sensitive` 仅 Baseline vs V1/V3 删除型条件（V2 不同只能 `indeterminate_unusable` 或描述记录）；`provenance_sensitive_only` 仅 V1/V3；其余分类/别名规范/盲法/边缘兜底沿用；
   - `PROTOCOL.md` 修订：V2 干预边界、残余线索与限制解释；其他输入/环境/盲编码/输出/门槛沿用；
   - `fixed-context-research-next-step-task.md`：沿用 N055 中性任务（若无需改则复制原文）。
3. **可复算与验证**：运行脚本重建；`package/manifest.json` 记录 all hashes/计数/diff/source hash check/语义扫描；4 full `query.py validate`；views 结构/可达/路径清洗（0 errors）；验证源网络漂移时脚本 fail closed（临时副本测试，不改源）；`check_docs`、5 项工具测试、网络 validate、16 项网络测试。
4. **不改**：N055 旧包/旧复核/历史节点；正式 network/PROJECT_MAP/规范/基线/子项目/handoff；不新增网络节点/边/能力；不启动 I2。N051–N055 map/tool/lifecycle 缺口另立工作。
5. **成功标准**：预注册先于实施；V2 边界与假设缩小明确；独立复核对实际 V2 JSON 做字段级语义审查并确认边界；构建脚本 fail-closed 源 SHA、可复算；manifest/计数/差分一致；RUBRIC/PROTOCOL/TASK 修订一致；1 轮独立复核 PASS（I1）。
6. **失败/停止**：仍宣称 V2 无残余/纯入口因果；脚本不校验源 SHA/漂移可写包；V2 仍被用于因果分类；旧包/保护文件被改；把准备包/修订当 I2/E6b；复核未 PASS → `PARTIAL/FAIL` 保留记录。
7. **复核预算 1 轮（I1）**；预算：重建修订包+语义边界/扫描+文档+复核；无模型 I2 执行/外部数据/平台。
8. **禁止事项**：不改 N055/旧记录/网络/地图/规范/历史/子项目/handoff；不启动 I2/模型会话；不把 V2 残余隐藏或宣称因果；不补造边；不删阴性；不静默改预注册。
9. **修订规则**：可修订须记录旧/新、因果事实、前后可比与显式裁定。

## 3. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N055 审计 §7、N055 REVIEW/REVISION、N054/N053 设计。
- 改变的决定：不改 V2 去追求“完全遮罩”，而是如实界定 V2 为部分遮罩/残余线索对照，缩小其假设和结论；补源 SHA fail-closed；保留旧包另建修订副本。
- 失败反例拒绝条件：若 V2 仍被用于因果判定、源 SHA 校验缺失、语义边界与 JSON 不符、或包被当 I2 结果，则拒绝并保留记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N055；来源：N055 审计 §7；`line_transition`：`none`。
