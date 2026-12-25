# N025 预注册：在 STRUCTURE.md 定义 `handoffs/` 职责（最小结构修订）

> **对象契约**：类型=建设/治理节点；初衷=补齐 N024 独立复核与结果均指出的结构文档缺口：`handoffs/` 已在根仓库和入口中使用，但 `STRUCTURE.md` 未定义其职责、边界与不可替代项；职责=对 `STRUCTURE.md` 做最小结构一致性修订并在入口登记；边界=不新建调度平台/自动派发/状态机，不改 `GOVERNANCE.md`/`CHARTER.md`/`DEFINITION.md`/历史节点/子项目/旧基线，不宣称真实双窗口消费或 MW-001 `REUSED`。

## 1. 起因与出处

- 直接出处：N024 独立复核报告（`db941cb0622e17882ca23fb0e8f8b8b8ec2faf63:handoffs/N024-independent-review-result.md#sha256:fd60d27be1fe98da4025ea4fa841259eedd19459c1005ef1f9c5983060234385`）指出 `STRUCTURE.md` 未定义 `handoffs/` 顶层目录职责；N024 最终结果（`37b92e30006378989daf313a71ca04d22812de2d:nodes/N024-handoff-relay-closure/RESULT.md#sha256:58c031984feb738148302f57bf8049cc1e351178d319e87cbcebdffab5a844b7`）§6 第 2 项裁定：将 `STRUCTURE.md` 对 `handoffs/` 的职责说明作为后继最小结构一致性修订，先记录可核验出处并预注册，不扩大成新调度系统。
- 现状：`STRUCTURE.md` 已定义顶层仓库（§2.1）、子项目（§2.2）与 `science/`（§2.3），但未定义 `handoffs/`；`README.md`、`HANDOFF.md`、`CURRENT.md` 与 `handoffs/README.md` 已使用该目录。此前 N024 预注册边界只允许入口/handoff 索引，未越界改 `STRUCTURE.md`。
- 外部触发：委方指令“执行科研经理裁决”，要求继续执行上述已裁定下一步；本节点开始仍由 N024 结果与复核缺口引出。
- 继承假设：
  - `handoffs/` 为根仓库顶层协作任务/结果索引目录（已由现有文件支持，`DOCUMENTED`）；
  - 该目录不承担自动调度/运行授权（N024 复核与结果一致，`DOCUMENTED`）；
  - 独立窗口实际消费/跨问题复用未证明（`UNKNOWN`）。

## 2. 目标

1. 在 `STRUCTURE.md`：
   - §2.1 顶层仓库“承担”加入远端协作交接索引（`handoffs/`）；“不承担”加入自动派发/运行授权/替代独立复核或裁定；
   - 新增 §2.4 `handoffs/` 远端协作交接索引，写明承担事项、不承担事项、与 `nodes/`/`GOVERNANCE.md`/子项目关系、非权威与非自动派发边界；
   - 更新版本状态行，记录 N025 最小修订（保留 N003/N008/N023 基础）。
2. 在 `README.md`、`CURRENT.md` 节点状态表登记 N025 及其阶段状态；不新增 `handoffs/` 外的新目录或平台。
3. 1 轮独立上下文只读复核，PASS 后写 `REVIEW.md`、最终 `RESULT.md`，并将节点状态更新为 `PASS`。

不解决：不创建 workflow/runner/trigger；不实现自动派发；不证明另一窗口实际读取/消费；不改 MW-001 状态；不写基线 v6 或修改 `BASELINE.md`（理由见 §4 边界）。

## 3. 核心判断

`handoffs/` 是根仓库内可被读取共同历史的窗口发现的协作任务/结果索引与接力约定层，不是权威、调度器或许可/运行授权。其职责与不可替代项写入 `STRUCTURE.md`，可减少结构文档与入口/实际使用不一致；但文档存在不证明真实双窗口接力或科学演化能力。

## 4. 预注册与验收标准

- **分析单元与系统边界**：`STRUCTURE.md`、`README.md`、`CURRENT.md`、`nodes/N025-handoffs-structure/`。不修改 `CHARTER.md`、`DEFINITION.md`、`GOVERNANCE.md`、`AGENTS.md`、`HANDOFF.md`、`BASELINE.md`、`PROJECT_MAP.md`、`science/`、`handoffs/` 现有文件、历史节点或子项目。`STRUCTURE.md` 仍属基线 v5 固定快照文件；本节点只在产品提交及之后形成新内容，不改写 `BASELINE.md` 的 v5 历史。是否建立 v6 当前快照需另有可核验周期出处并按 BASELINE 规则单独预注册；本节点不擅自升级。
- **对问题/框架本身的反证**：若 `STRUCTURE.md` 已足够定义 `handoffs/`（当前无，`37b92e3:STRUCTURE.md` 无该目录）；或加入职责会重复 `HANDOFF.md`/`handoffs/README.md` 形成矛盾权威/新状态机；或该目录实为应归子项目的原始证据存储，则本节点前提不成立，停止并记录。
- **预期结果**：`STRUCTURE.md` 有 `handoffs/` 最小职责与边界；入口状态表含 N025；独立复核 PASS。
- **成功标准**：
  1. `STRUCTURE.md` §2.1 顶层承担/不承担分别列出 `handoffs/` 与自动派发/运行授权/独立复核替代边界；新增 §2.4，含承担（任务/结果索引、任务存在/结果形成/独立回写/后继消费区分、独立分支结果固定引用、可发现而无需自动 trigger）、不承担（不替代 `nodes/`/独立复核/`GOVERNANCE.md`/commit+path+SHA-256 证据；不自动派发/授权/许可/状态机；不把写入/结果形成等同消费/复用；不覆盖源任务/他人结果/旧记录；不存原始实验数据/机器能力证据）、与 §2.1/§2.2/§2.3 关系一致；版本状态行不再保留 N023 待复核旧句；
  2. 不新增调度平台/自动 consumer/trigger，不改保护文件与历史；不宣称后继窗口消费或 MW-001 `REUSED`；
  3. README/CURRENT 登记 N025 且阶段/最终状态与 RESULT 一致；`check_docs.py` 与 5 项单测通过；
  4. 1 轮独立上下文只读复核对固定预注册提交与固定产品提交给出 `PASS`；超预算或无 PASS 停止记录，不追加复核。
- **失败或停止标准**：`STRUCTURE.md` 未定义边界；新增自动派发/平台/授权/状态机；与现有入口/治理矛盾；修改保护文件/历史/基线；检查器或单测失败；1 轮独立复核未 PASS。
- **验证方法**：独立复核检查预注册/产品固定提交、diff 范围、`STRUCTURE.md` 文本与链接、入口状态一致性、保护文件未改、运行检查器/单测。
- **证据要求**：按完整 40 位 commit + 路径 + 64 位小写 SHA-256 绑定；不得用短哈希/分支/工作区作为最终证据。
- **复核预算、轮次上限与独立性**：1 轮独立上下文 AI 只读复核；必须声明独立性范围（非外部人类审计）；超出停止记录，不追加复核。
- **预算**：1 份最小结构修订 + 入口登记 + 1 轮复核；无网络实验、无运行授权。
- **禁止事项**：不新建平台/调度器/自动派发/workflow/runner/trigger；不恢复旧账本/ROOT/PROMOTE 许可状态机；不改 `GOVERNANCE.md`/历史/子项目/基线 v5；不宣称真实双窗口消费/跨问题复用/科学演化能力；不预装权重/关系/因果图。
- **修订规则**：本预注册可修订，须记录旧/新状态、因果与事实依据、显式裁定并保留旧记录。

## 5. 预期与不预填结论

实施、复核、结果裁定记录于 [RESULT.md](RESULT.md)；本预注册不预填结论。
