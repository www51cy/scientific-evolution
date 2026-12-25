# N037 结果：多候选表示/方法选择与问题选择原型

> **对象契约**：类型=机制原型/受控实验节点结果；初衷=把预注册固定路径的表示修订推进为系统在多个候选表示/方法间依据自身证据选择，并自主选择下一问题；职责=记录预注册、轨迹、实际输出、限制与裁定；边界=仅受控布尔环境，不构成真实领域科学或 E6b `met`。

## 1. 预注册与固定版本

- 预注册：`nodes/N037-method-question-selection/PREREGISTRATION.md`。
- 预注册提交：`b0cda7860bf9113096db9bbd8a3616bf90f58ed6`。
- 阶段状态：`PENDING`（原型与结果已生成，待独立复核；尚未最终裁定）。

## 2. 实施摘要

- 新增 `method_question_prototype.py`：候选表示 `static`/`one_switch`；按最简单一致规则选择方法，按期望信息选输入；含 Static-only 对照与第 5 次观测反事实。
- 实际结果：Full 变化世界第 5 次反例后由 `static` 转为 `one_switch`（1 次变化），最终 pre XOR/post XNOR，历史解释率 1.0；Full 稳定世界始终 static、XOR、历史解释率 1.0；Static-only 变化世界被反驳停止、历史解释率 0.0；反事实方法选择对观测敏感；14 项判据全部满足，阶段科学裁定 `SUPPORTED`（仅限受控原型）。
- 新增 `results.json`、`trace.md`、`EXPERIMENT.md`。

## 3. 阶段验证

- 待固定产物提交前运行检查器/单测；独立复核尚未完成。

## 4. 阶段裁定

- 工程/治理验收：`PENDING`
- 科学/经验裁定：`SUPPORTED`（仅限预注册受控原型；待独立复核）
- 理由：待独立复核固定产物。
