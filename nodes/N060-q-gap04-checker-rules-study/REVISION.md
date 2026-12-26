# N060 复核后修订记录

> **对象契约**：类型=复核后修订记录；初衷=记录 N060 独立复核（1/1 轮 I1，`PARTIAL`）发现的处置与补充；职责=保留旧/新状态、依据与可比状态；边界=不改原 `results.json`/规则/预测/预注册/旧复核对象；复核预算 1/1 已用尽，修订/补充未追加第二轮独立复核，N060 工程/治理维持 `PARTIAL`，科学/经验 `SUPPORTED_LIMITED`（限定）不变。

## 1. 复核对象与依据

- 复核记录：`nodes/N060-q-gap04-checker-rules-study/REVIEW.md#sha256:ea731e60ec38bbaecda526ca69d723da37971d55e5c35ecb43f9c78b9564de97`（对象提交 `e70229c86fc6460955a7f7312ddf01fdf2846a69`）。
- 复核裁定：`PARTIAL`（1 MAJOR、2 MINOR、2 NOTE；核心实验独立复现 `results.json` `0dc6dd6c...` 逐字节一致、H1–H6 与预注册一致、保护文件未改、测试通过）。
- 复核预算：1/1 已用尽；修订/补充后未再复核。

## 2. 逐项处置（旧 `e70229c86fc6460955a7f7312ddf01fdf2846a69` → 本修订提交）

1. **MAJOR 每例注入 baseline 检出/退出码未记录** → 新增**复核后补充**（非原研究结果、不改预测/规则/原 `results.json`）：
   - `run_baseline_supplement.py`（sha256 `40224c19ff0ac2a6bea7ea21f670bf2ed62466cf30b5db8deb819edf25a39bb5`）在固定 11 个注入案例（S0/S4 各 D6/D8_LINE/D8_REF/D9_HEAD/D9_CONTENT、S0 D7）上运行快照自身 `tools/check_docs.py`；
   - `baseline_supplement.json`（sha256 `dcfd406ef501b399d4e7d2ffa4ae4da69889b21fdf4a2c719d696235d8caea47`）记录 11/11 baseline rc=0、未检出（baseline_detected=[]）；
   - 明确标注为 post-review 补充、未再独立复核；原 `results.json`（`0dc6dd6c...`）与 H1–H6 规则计数结论不变；不静默补写原实验、不事后调规则。
2. **MINOR RESULT §2 标题残留“（产品提交待固定）”** → 更新后的 `RESULT.md` §2 标题改为“实验与结果”；旧版保留于 `e70229c...` 与 git 历史。
3. **MINOR CURRENT 第60行重复 N060 状态且与状态表不一致** → 更新后的 `CURRENT.md` 去除重复，统一为最终 `PARTIAL` 状态与 README/状态表一致；旧版保留于 `e70229c...`（`CURRENT.md#sha256:6fa354d0...`）。
4. **NOTE R6 字面歧义/未用变量与 SKIP_DIRS** → 不改脚本/规则（保持原 `results.json` 复现哈希）；作为限制记录于 `EXPERIMENT.md`/本记录：本次 S0–S5 均单一候选链行且结果一致；后续规则实现应使用词边界/明确 token 解析并明确子模块目录过滤；不静默改规则。
5. **NOTE H4 措辞** → `EXPERIMENT.md`（旧 sha `86bd35c2a0affaf7f09895ffb09577f8ad900639e334935541a5d8e916856cf0` → 新 sha `d02abc316bd00919b44e379467a277c68ca76914150575b4a1e13ed99441061e`）与更新后的 `RESULT.md` 将“证明 R9_HEAD 不足”改为“表明 R9_HEAD 不足以覆盖内容失效（限定于构造注入）”。
6. **旧/新 RESULT 哈希**：旧 `e70229c86fc6460955a7f7312ddf01fdf2846a69:nodes/N060-q-gap04-checker-rules-study/RESULT.md#sha256:9e8f71b83a8948f35c7e6c50ad174d5716a5e52cfd546df66e142b49f263ff6f`；新版在收尾提交固定。

## 3. 保留与复评

- 旧提交 `e70229c...`、旧 RESULT/CURRENT/EXPERIMENT 保留于 git 历史；原 `results.json`/脚本/预注册/预测/评审对象未改；保护文件/网络/历史/子项目未改。
- 按 1/1 复核预算未追加第二轮独立复核；N060 工程/治理 `PARTIAL`，科学/经验 `SUPPORTED_LIMITED`（固定 6 快照/11 注入/候选原型规则；非真实领域）；候选规则未采纳、不改 `tools/check_docs.py`/BASELINE、GAP-04 未关闭；E6b `partial`、I2 `NOT EXECUTED/NOT SATISFIED`、MW-001 `RECORDED`、GAP-01 未开始、N058 `PARTIAL/REFUTED`、N059 `PARTIAL` 不变。
- 复评触发：若需修订版达到 PASS，须新工作包/新预注册/新复核预算，对修订后固定提交（含复核后 baseline 补充、文档口径）独立复核；若补充记录被质疑，按 §6.2 修订保留旧版。
