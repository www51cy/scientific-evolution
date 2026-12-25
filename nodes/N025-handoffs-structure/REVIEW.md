# N025 独立复核记录

> **对象契约**：类型=复核证据；初衷=记录独立上下文复核者对 N025 `handoffs/` 结构职责最小修订的评审；职责=保留判定与固定证据；边界=不等同于外部人类/第三方审计，不证明自动派发、真实后继窗口消费或 MW-001 `REUSED`。

## 独立性说明

- 复核由独立上下文 AI 复核者完成，未参与 N025 起草/实施；只读审查预注册提交 `b3f9efe91e84d258bbd781d27b0d6ab9619e6574`（含初版 `d682828dcbbab97f44f93da2b390e10f4b7a4f16`）与固定产物提交 `a5c12712bd56a7c5a9faf91c0c9faf52eb141563`。
- 非外部人类或第三方审计；复核预算 1 轮，实际 1 轮，本轮 `PASS`。
- 复核期间未修改文件、未提交、未推送；工作区保持干净。

## 固定证据

- 基线/主分支提交：`37b92e30006378989daf313a71ca04d22812de2d`
- 固定产物提交：`a5c12712bd56a7c5a9faf91c0c9faf52eb141563`
- `STRUCTURE.md`：`a5c12712bd56a7c5a9faf91c0c9faf52eb141563:STRUCTURE.md#sha256:272b8ce95b8952965fc0ebe19a0f6b19130208ca5b28e852527dba36ef87acfd`
- `README.md`：`a5c12712bd56a7c5a9faf91c0c9faf52eb141563:README.md#sha256:aa37277c3bd5e156d2774d7c46041be20af9e39d50a1a51d90c53db8e620b179`
- `CURRENT.md`：`a5c12712bd56a7c5a9faf91c0c9faf52eb141563:CURRENT.md#sha256:32e91c5e67234fffd64be17eea35bd8039b754dc2f58d445d5c5031108e5523d`
- `HANDOFF.md`：`a5c12712bd56a7c5a9faf91c0c9faf52eb141563:HANDOFF.md#sha256:4fd23923ac1fdd3558dfa9eb3d1999cca53888c43572aeeda35f1f329129d3dd`
- `PREREGISTRATION.md`：`a5c12712bd56a7c5a9faf91c0c9faf52eb141563:nodes/N025-handoffs-structure/PREREGISTRATION.md#sha256:c4f1a3908e447720a4876d55f926fa01a481b45772b3a5bdec9e703da2f68038`
- `RESULT.md`（阶段）：`a5c12712bd56a7c5a9faf91c0c9faf52eb141563:nodes/N025-handoffs-structure/RESULT.md#sha256:e511c9070563e417b66f2e733c92c5069a0dad5ff5d8137cc0618b5c38093d00`

## 实际检查命令与结果

在固定产物提交 `a5c12712bd56a7c5a9faf91c0c9faf52eb141563` 的干净工作树运行：

```text
python3 -B tools/check_docs.py
OK: links, evidence hash refs, node files and status tables valid
exit 0

python3 -B -m unittest tools.test_check_docs -v
Ran 5 tests in 0.384s
OK
exit 0
```

## 逐项复核

1. **PASS — STRUCTURE.md 职责与边界**：§2.1 顶层承担/不承担加入 `handoffs/` 与自动派发/运行授权/替代节点记录或复核边界；新增 §2.4 覆盖任务/状态/结果路径索引、读取/独立分支回写/后继读取约定、无自动 trigger 的发现、任务写入/结果形成/独立回写/实际消费区分、不替代 `nodes/`/独立复核/`GOVERNANCE.md`/commit+path+SHA-256 证据、不自动派发/授权/状态机、不等同消费/复用/科学能力、不覆盖源任务/他人结果/旧记录、原始证据留在子项目；状态行不再留 N023 待复核旧句。
2. **PASS — 范围与预注册修订**：预注册先于产物；diff `37b92e3...a5c1271` 仅 `CURRENT.md`、`HANDOFF.md`、`README.md`、`STRUCTURE.md` 与 N025 预注册/结果；保护文件、现有 `handoffs/` 文件、历史节点、子项目未改；实施前范围修订 `b3f9efe` 仅允许同步 `HANDOFF.md` 节点状态指针，实际 diff 只改该状态行，修订记录含旧/新状态、事实依据、可比状态、裁定与旧提交；无 workflow/平台/runner/trigger。
3. **PASS — 预注册字段**：GOVERNANCE §3 必填字段实质齐全；无经验/因果主张需另设干预判据。
4. **PASS — 入口状态一致**：README 表、CURRENT 状态/节点表、HANDOFF §0 均写 N025 `PENDING`/实施待复核；RESULT 阶段裁定 `PENDING` 与状态表一致；CURRENT/HANDOFF 已移除“无已登记节点实施”的旧矛盾表述。
5. **PASS — 验证命令**：`check_docs.py` 与 5 项单测通过。

## 非阻断注记

1. `README.md` 表前“以下节点均已执行独立上下文 AI 复核并形成裁定”在 N025 `PENDING` 时概称不精确，建议收尾时通用化。
2. README N025 产物列未列 `HANDOFF.md`（本次只改状态指针），非验收失败。
3. STRUCTURE §2.4 已实质覆盖独立分支结果固定引用（索引/回写/证据不替代），措辞可后续收紧。
4. §2.4 将 `handoffs/`、`science/`、`nodes/` 同称非权威来源，后句保留“节点裁定以固定节点记录为准”，与 GOVERNANCE §2.1 一致，措辞可更精确。
5. 预注册继承假设使用 `DOCUMENTED`（GOVERNANCE §3.3 实际标注体系为 `已验证/假设/UNKNOWN`），已标 `UNKNOWN`，非阻断。
6. RESULT 阶段记录待收尾补全预注册/产物固定引用与命令输出，属预期。

## 复核结论

**判定：`PASS`（限定范围：固定产物 `a5c12712bd56a7c5a9faf91c0c9faf52eb141563` 及预注册标准 1–4；非自动派发、非真实后继窗口消费、非 MW-001 `REUSED`、非科学演化能力、非外部人类审计）。**
