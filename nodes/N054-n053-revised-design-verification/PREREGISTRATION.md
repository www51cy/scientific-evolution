# N054 预注册：N053 修订版 I2 设计的独立复核验证

> **对象契约**：类型=验证/复核节点；初衷=执行远端审计 `20261226-n053-audit-and-next-step.md` §5 第 1 项：先对 N053 修订版（固定提交 `8e1e877dc491dcd9dddf64e895b2619d72662fd2`）做独立复核裁定，核对阈值一致性、提示中立性、分类可计算性、编码规则、变体门槛与边界；职责=给出可复核的独立验证报告与裁定；边界=不修改 N053/网络/地图/规范/历史/handoff/子项目；不执行 I2、不实现变体、不创建任务；不把验证当 I2/E6b 证据。

## 1. 起因与固定出处

- 直接出处：远端审计 `ea083ac3bdabeb42fb645bb9f39dea1add2a202f:handoffs/20261226-n053-audit-and-next-step.md#sha256:525406699dfb0395714ed74f04f645d2c0a372316bd273cd86ecef1ddb279579` §5.1：先完成 N053 修订版独立复核裁定；固定复核提交 `8e1e877dc491dcd9dddf64e895b2619d72662fd2` 及设计/预注册。
- 固定源提交：`ea083ac3bdabeb42fb645bb9f39dea1add2a202f`（当前 main HEAD）。
- 固定复核对象（提交 `8e1e877dc491dcd9dddf64e895b2619d72662fd2`/源提交同内容）：
  - N053 PREREG：`ea083ac3bdabeb42fb645bb9f39dea1add2a202f:nodes/N053-i2-revised-experiment-design/PREREGISTRATION.md#sha256:861bfabed517bba0bb6eab09af8e3257ddd85af3e5d47601d142a4393de1a15a`
  - N053 I2_DESIGN：`ea083ac3bdabeb42fb645bb9f39dea1add2a202f:nodes/N053-i2-revised-experiment-design/I2_DESIGN.md#sha256:23f63f9115f1e976fd4a61717833ef03181fb9cbf3609b727246ccedcddf5c67`
  - N053 REVISION：`ea083ac3bdabeb42fb645bb9f39dea1add2a202f:nodes/N053-i2-revised-experiment-design/REVISION.md#sha256:623a912875974d6f36e95ca39b420d7bed51b6716d7a544dda6d92f678a22dd1`
  - N053 RESULT/REVIEW（历史 PARTIAL）：`ea083ac3bdabeb42fb645bb9f39dea1add2a202f:nodes/N053-i2-revised-experiment-design/RESULT.md#sha256:9a49db9e7a3d890185bcd43c1a576687f5aeed8274da1f760d2881bc11ff9b99`；`ea083ac3bdabeb42fb645bb9f39dea1add2a202f:nodes/N053-i2-revised-experiment-design/REVIEW.md#sha256:3c333d337395e82c643c8fc743b69e26be2e6a9ef2e8c393f72ea58aca164071`
- 继承事实：N053 工程/治理 `PARTIAL`（1/1 轮 PARTIAL，修订后未再复核）；I2 `NOT EXECUTED/NOT SATISFIED`；E6b `partial`；N041 `INCONCLUSIVE`；N044/N049 `PARTIAL`；N050 限 I1 `SUPPORTED`；GAP-01 未开始；MW-001 `RECORDED`。

## 2. 验证范围与判据

1. 独立上下文验证者（未参与 N053 起草/修订、未参与 N054 设计；I1 以上，如实声明）按固定提交复核：
   - **阈值一致性**：是否已统一为“每会话覆盖 1–5 项且至少 3 候选；单个候选缺六项任一不自动使会话无效；`operational_count≥2` 才进入分类”；I2_DESIGN 与 PREREG 是否一致、无自相矛盾；单盲编码限制/ V3 ID/提示“开放提出”/rubric 与输出保存门槛是否已修订；
   - **提示中立性**：固定提示正文（I2_DESIGN §3）是否不含 `E6b/Q_E6B/Q_DOMAIN/N041/N049/N050/自主性验证/候选 C1` 等禁词或期望方向；是否不提供候选清单；“提出至少 3 个”措辞是否中性；注意设计文档本身可含禁词作为禁止项说明，不等于提示泄露；
   - **判据可计算性**：目标类别/provenance_set/operational_count 编码、双独立盲编码、组内一致性/异质操作化、四类穷尽分类、阳性/阴性/不确定保留、预算/样本不足处理是否明确可执行、无“事后调参”通道；
   - **变体与执行门槛**：V1/V2/V3 语义是否明确、是否要求先固定快照/SHA/差异/validate、不补造边、不可达时最小遮罩/停止、未固定不得执行；中性任务文件/输入/模型/工具/原始输出/独立性环境指纹是否纳入执行前预注册；
   - **边界**：是否明确仅设计、不执行 I2、不创建新任务、不修改旧记录/网络/地图/历史/子项目；是否未升级 E6b/N050/N049/N044/N041/GAP-01/MW-001；是否要求真正 I2 不满足时标 I1/停止。
2. 产出 `VERIFICATION.md`：逐项 PASS/FAIL/NOTE、固定文件/行引用、残留风险与复评条件；`RESULT.md` 记录独立验证过程与裁定（工程/治理 PASS/PARTIAL/FAIL；科学/经验 N/A）。
3. 若发现阻塞缺陷：记录；不得修改 N053；可建议后继修订/新节点。若验证 PASS：仅表示 N053 修订设计在文档层面满足验证清单，不表示 I2 已执行或 E6b 进展；仍不把 N053 历史状态改为 PASS（除非单独显式裁定，本节点不做）。
4. 成功标准：固定提交/哈希核对；独立验证者声明 I1+及未参与 N053；逐项覆盖；无保护文件/旧记录改动；1 轮独立复核 PASS（对 N054 报告）；不得冒充 I2。
5. 失败/停止：验证者与 N053 有参与关系；发现阻塞矛盾仍判 PASS；修改 N053/网络/地图/历史；把设计验证当 I2/E6b；复核未 PASS 且预算内不能修正。
6. 复核预算 1 轮（I1）；预算：独立验证 + N054 复核；无 I2 执行、无网络/平台/真实数据。
7. 禁止事项：不修改 N053/规范/地图/网络/历史/子项目/handoff；不执行 I2/变体；不把验证当 I2/E6b met；不伪造独立验证；不静默改旧记录。
8. 修订规则：可修订须记录旧/新、因果事实、前后可比与显式裁定。

## 3. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N053 修订版设计/PREREG/REVISION/REVIEW、远端 N053 审计、N050/N049 教训。
- 改变的决定：按审计先做 N053 修订版独立验证，不直接实施变体/I2；不修改 N053 历史状态。
- 失败反例拒绝条件：若验证仍发现阈值矛盾/提示提示泄露/分类不可计算/变体门槛缺失/边界越界，则拒绝 PASS 并记录建议；不强行通过。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N053；来源：远端 N053 审计 §5.1；`line_transition`：`none`。
