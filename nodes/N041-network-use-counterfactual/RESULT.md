# N041 结果：N040 网络修正、AI 实际使用与上下文反事实测试

> **对象契约**：类型=科研上下文使用/反事实验证节点结果；初衷=执行 N040 结果下一步：修正网络小问题、让 AI 实际读取网络作下一初衷选择并测试关键结果移除后的上下文反事实；职责=记录修正、反事实变体、两次 AI 输出与裁定；边界=不新增科学实验/领域结论，不证明 E6b/真实领域科学，不改规范/基线/地图/历史/子项目。

## 1. 预注册与固定版本

- 预注册：`nodes/N041-network-use-counterfactual/PREREGISTRATION.md`。
- 预注册提交：`df930013ee1ee99b7d2a1e55e47af55a06fdb63b`。
- 阶段状态：`PENDING`（网络修正/反事实脚本已生成，AI 使用与复核待完成）。

## 2. 实施摘要

- 修正 `science/network/README.md` 能力节点数为 7 节点/8 探针；`network.json` 修正 `B_E6B.origin_refs`、`B_PROTO` 措辞与 `meta.known_gaps`；`query.py` 增加 `--network`、未知 capability 非零退出与 origin_refs 校验；新增 `make_counterfactual.py` 与 8 项网络测试。
- 反事实变体 `ablate_pr001` 生成 33 节点/33 边，validate 通过，`position` 不再含 `R_PR001` 并显示反事实摘要。
- AI 实际使用（基线 vs 反事实网络）待执行并记录于 `AI_CONTEXT_USE.md`。

## 3. 阶段验证

- 待 AI 使用、最终检查与独立复核；本文件暂不预填结论。

## 4. 阶段裁定

- 工程/治理验收：`PENDING`
- 科学/经验裁定：`N/A`
- 理由：待 AI 上下文使用/反事实结果与独立复核。
