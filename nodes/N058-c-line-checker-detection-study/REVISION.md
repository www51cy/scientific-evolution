# N058 复核后修订记录

> **对象契约**：类型=复核后修订记录；初衷=记录 N058 独立复核（1/1 轮 I1，`PARTIAL`）发现的逐项文档/口径修订；职责=保留旧/新状态、依据与可比状态；边界=不改实验结果/脚本/`results.json`/预注册规则/历史；复核预算 1/1 已用尽，修订后未追加第二轮独立复核，N058 工程/治理维持 `PARTIAL`，科学/经验 `REFUTED`（H2 局部支持）不变。

## 1. 复核对象与依据

- 复核记录：`nodes/N058-c-line-checker-detection-study/REVIEW.md#sha256:2667304141ea5f6c8c4850261f745336a526d578ee866bf2e251d45f6ebf8aa1`（对象提交 `e185e24f38c9d608559842a94f2c1dc52817e6d4`）。
- 复核裁定：`PARTIAL`（无 BLOCKER/MAJOR；5 MINOR、3 NOTE；核心实验独立逐字节复现 `results.json` `ed9337bf...`）。
- 复核预算：1/1 已用尽；本修订后未再复核。

## 2. 逐项修订（旧 `e185e24f38c9d608559842a94f2c1dc52817e6d4` → 本修订提交）

1. **MINOR-1 BASELINE 行号错误** → `EXPERIMENT.md` 与更新后的 `RESULT.md` 改为“S0 快照 `BASELINE.md` 第8行独立‘固定提交’行（当前仓库 `BASELINE.md` 同内容在第121行）”，并给出 S0 `BASELINE.md` 固定引用 `9fa5214f9853cc477bcca5b4b726339bc42b168e:BASELINE.md#sha256:f3d64de6c1a3bb31238606ac478244938764f78b5b43af15c3df92df17e4614f`；结论 R8=0/H1 否证不变。
2. **MINOR-2 RESULT 修订记录矛盾** → 更新后的 `RESULT.md` §7 改为“无内容/规则修订；预注册引用格式修订见 `PREREGISTRATION_REVISION.md`；N057 引用补正见 `REVISION_EVIDENCE_REF.md`；复核后文档/口径修订见 `REVISION.md`”。
3. **MINOR-3 标题残留“产品提交待固定”** → 更新后的 `RESULT.md` §2 标题改为“实验与结果”。
4. **MINOR-4 R6/R8 实现细节与预注册字面差异** → `EXPERIMENT.md` 新增 §5“实现细节与指标说明”：R6 额外要求 `BASELINE.md` 在候选行内（S0 报 `chain line not found`，两版均报错，H3 否证不变）；`SKIP_DIRS` 仅 `.git`/`scientific_evolution_pilot`（worktree 中 `qlib`/`nautilus_trader` 为空，R8=0 不受影响）；结果/脚本未改。
5. **MINOR-5 `extended_detected` 指标语义** → `EXPERIMENT.md` §5 明确该字段为“任一规则有信号”，不是缺陷特异检出（S0 上 R6 恒报 1 使列表含 CLEAN/D7 等）；建议后续版本改名 `any_rule_signal`；`results.json` 未改（保持复现哈希）。
6. **NOTE-6 预注册格式修订时序** → 明确记录：原预注册 `5e6a6597e4a4134ec33f63342706efde4bb24e2f` 先于实验产品提交 `872ba893900ef3d7c108f37b22601e03eb1dbf7c`；格式修订提交 `088fb567a34d6337d98bbb56a633b7a56dcf836f` 晚于实验，但仅将 11 处 `` `...: `` 扩展为完整 `27f868b4b37f048898093d37e8e0c27e9cf4b5f3:` 引用，规则/预测/判据内容零变更，旧版保留于 git 历史。
7. **NOTE-7 补充观察范围措辞** → `EXPERIMENT.md` 改为“4 个干净快照（S0–S3）中 0 命中”，不再写“当前仓库历史中”。
8. **NOTE-8 回流时点** → 记录为复核前已回流（状态 `PENDING`、表述为暂定/否证），无过度宣称；复核后维持 `REFUTED` 与 GAP-04 未关闭。
9. **EXPERIMENT 旧/新哈希**：旧 `e185e24f38c9d608559842a94f2c1dc52817e6d4:nodes/N058-c-line-checker-detection-study/EXPERIMENT.md#sha256:22921068b8c48405ddce4da4ca976b6411a708e226e4c58a7dfc29b132ccb63e` → 新 `d8f211c780edadd3b5d1ad4f003e8051e1d063e7be7ae05d58b1b714996239b5`。

## 3. 保留与复评

- 旧提交 `e185e24f...` 及旧版 `EXPERIMENT.md` 保留于 git 历史；`run_detection_study.py`、`results.json`（`ed9337bf...`）、预注册规则/预测未改；保护文件/网络/历史/子项目未改。
- 按 1/1 复核预算未追加第二轮独立复核；N058 工程/治理 `PARTIAL`，科学/经验 `REFUTED`（复合假设否证；H2 R9 局部支持保留）；不改变 I2/E6b/MW-001/GAP-01。
- 复评触发：后继新工作包（新预注册+新复核预算）可复核修订后文档或按 N058 结果设计下一轮（R9 扩展评估、D8 独立 commit 行 vs hash-ref 形态、R6 版本感知、D7 语义）；发现新事实错误按 §6.2 再修订保留旧版。
