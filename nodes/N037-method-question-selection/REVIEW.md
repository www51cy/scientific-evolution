# N037 独立复核记录

> **对象契约**：类型=复核证据；初衷=记录独立上下文复核者对 N037 多候选表示/方法选择与问题选择原型的评审；职责=保留 PASS 判定、复算、数值与限制；边界=不等同于外部人类或无前史远端独立窗口，不把玩具原型外推为真实领域科学/E6b。

## 独立性说明

- 复核由独立上下文 AI 复核者完成，未参与 N037 起草/执行；只读检查预注册 `b0cda7860bf9113096db9bbd8a3616bf90f58ed6` 与固定产物 `44ac5b231c7ec8e9b137ae455663cc6eb2a49872`；基线前 `cc8a089a39aec3509353efe6864cba08ea71909d`。
- 非外部人类审计、非无前史远端独立窗口（I1 级）；复核预算 1 轮，实际 1 轮；本轮 `PASS`（限定受控原型）。

## 固定产物 SHA-256（`44ac5b231c7ec8e9b137ae455663cc6eb2a49872`）

- `PREREGISTRATION.md`：`ffdca580547802de9416b45f17e578a71d5f4b82405159bb6d6bf7276aa54d18`
- `method_question_prototype.py`：`fa7296a05bdb301779994d9ac750f86805212aa45609b5fadf69871669f0e3fb`
- `results.json`：`6d20c306fb734c21ed2a86e6272b5c18a18958d12d2ee8d026b3dd43b411bc45`
- `trace.md`：`8e751939fd9cf0e088479d95f172ce7902afe427009af222da4ff232a3cbaebe`
- `EXPERIMENT.md`：`e9571c1c08bef0cbf639dcdedfb19dee2aac98fe7de0726055d8d4a33ae727b9`

## 复核结果

**判定：`PASS`（限定范围：固定受控原型与预注册判据）。**

- 预注册先于产物且字节未变；diff `cc8a089..44ac5b2` 仅改 `README.md`/`CURRENT.md` 与 N037 节点文件；保护文件/历史/子项目未改；README/CURRENT `PENDING` 与阶段 RESULT 一致。
- 脚本忠实实现：16 个程序生成真值表、无具体规则先验；`static`/`one_switch` 一致性/合法切分；最简单一致方法选择（无预注册事件触发/隐藏权重）；期望熵问题选择/最小索引；预算 12；Static-only 对照；第 5 次观测反事实；判据与预注册一致，无事后改判据。
- 独立复跑输出与提交 `results.json`、`trace.md` 字节一致；数值复核：
  - Full/变化世界：方法 `static`×5→`one_switch`×7（1 次变化），12 次查询，唯一合法切分 c=5，pre XOR/post XNOR，历史解释率 1.0；
  - Full/稳定世界：始终 static，XOR，历史解释率 1.0，12 次查询；
  - Static-only/变化世界：第 5 次后被反驳停止（5 次查询），无一致静态模型（解释率 0.0），无方法变化；
  - 反事实：前 4 次相同，第 5 次输入 (0,0) 观测 0 vs 1 导致下一步方法 static vs one_switch；
  - 14 项操作判据全 true，`SUPPORTED` 正确。
- 产物树 `check_docs.py` 与 5 项单测通过；文档/轨迹数值一致，限制明确（两方法、16 真值表、至多一次切换、固定最简单一致/EIG 规则、玩具环境、非真实领域、非开放表示发现、非 E6b met）。

## 非阻断注记（收尾/后续）

1. 预注册列 5 条编号条件，14 项是脚本操作分解；“第 5 次反例后切换”由方法序列/trace 显示，非独立布尔判据。
2. 指标名与预注册略有差异（`final_model.explained` vs `history_explained_fraction`；`method_after_step5` vs `counterfactual_method_after_step5`）。
3. Static-only trace 未记录候选数；Full 有。
4. Static-only `explained=0.0` 表示停止时无一致静态模型，不是前缀比例。
5. `one_switch` 最终模型并列时按候选规则数/最小 c 的 tie-break 未在预注册写明；本结果最终切分唯一，不影响；`valid_splits` 允许空前段 c=1，本环境无影响。
6. 收尾需补固定产物引用、实际检查输出、方法与线继承、下一步。
7. 既有 CURRENT 文字称地图登记 N001–N018 + N020–N026、N029–N035，但 PROJECT_MAP 仍含 N019 行（非本节点引入，后续可整理）。

## 复核结论

**`PASS`（限定范围：受控原型 `44ac5b2...` 与预注册判据；I1 级独立上下文 AI，非外部人类/无前史窗口；不构成真实领域科学、开放表示发现或 E6b `met`）。**
