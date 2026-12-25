# N038 结果：未知变化时点/规则下的全联合模型选择与查询 EIG

> **对象契约**：类型=机制原型/受控实验节点结果；初衷=回应 N037 审计的设计耦合与边际并集 EIG 局限，检验全联合候选空间下的变化检测/查询选择；职责=记录预注册、实际输出、限制与裁定；边界=仅合成二输入布尔任务，不构成真实领域科学或 E6b `met`。

## 1. 预注册与固定版本

- 预注册：`nodes/N038-full-joint-change-detection/PREREGISTRATION.md`。
- 预注册提交：`a6c8e59506e75edec1cf5d06d546c06b4ee5bc3f`。
- 阶段状态：`PENDING`（脚本与结果已生成，待独立复核；尚未最终裁定）。

## 2. 实施摘要

- 新增 `full_joint_change.py`：24 个任务（12 静态/12 切换，切换 c=4–7 各 3 任务；随机规则），候选 1552 个联合假设（16 静态 + 6×16×16 单切换），完整联合后验 Bayes 更新与全联合 EIG 查询选择；RandomQuery 与 StaticOnly 对照。
- 实际结果：Full 静态/切换 final rule MAP 正确率均 1.0，true final rule 后验 0.990654/0.979167，MAP kind 1.0/1.0；RandomQuery 0.666667/0.666667、后验 0.772231/0.651929；StaticOnly 切换 final rule 0.0；Full 切换 MAP change point 0.5（辅助）；9 项预注册判据全部满足，阶段科学裁定 `SUPPORTED`（仅限受控合成任务）。
- 新增 `results.json`、`EXPERIMENT.md`。

## 3. 阶段验证

- 待固定产物提交前运行检查器/单测；独立复核尚未完成。

## 4. 阶段裁定

- 工程/治理验收：`PENDING`
- 科学/经验裁定：`SUPPORTED`（仅限预注册受控合成任务；待独立复核）
- 理由：待独立复核固定产物。
