<!-- DERIVED VIEW. Authority: state/current.json and ledger/events.jsonl. -->

# Current State

| 字段 | 值 |
|---|---|
| Root status | `DEFINED` |
| Root question | 预注册的判据—干预—反事实闭环能否产生可独立复核、可反驳并驱动后继步骤的认识增量？ |
| Root boundary | 仅限主仓库治理闭环与固定子项目提交的单步证据衔接；不授权批量实验或能力写入 |
| Mainline | `M001` (`ACTIVE`) |
| Active step | `null` |
| Pending gaps | `G001`, `G002`, `G003`, `G004`, `G005` (`OPEN`) |
| Constraints | `[]` |
| Capabilities | `[]` |
| Negative results | `N001` (`REFUTED`, immutable) |
| Archived mainlines | `[]` |
| Last event | `E000009` |

`D002` 已按九问重建 `N0–N4`，将项目元目标明确为“从空白开始，建设一个能够自主、持续实现科学演化的系统”，并采用九问节点契约。[D003](decisions/D003-evidence-and-hierarchy-review.md) 对 D002 做二次复核后确认：方向采纳，整体为有限通过（`PARTIAL`），同时修正 N2/N3/N4 的证据边界并保持 `G004` 方案开放。D002 与 D003 仍待外部独立复核。`G003` 记录历史形成链与验收标准缺口；`G004` 记录现行 `ROOT` 与元目标的层级建模缺口，不预设迁移或替换方案；`G005` 记录 PR001 的自动化测试、CI/运行日志与外部独立审计覆盖缺口。机器 `ROOT` 未改写，仍为 D001 固定的机制验收问题。

`S001` 已由 PR001 的两臂数据裁定为 `REFUTED`（仅限 PR001 合成基准），证据绑定子项目提交 `52cd4c1`；本地验证器复算、SHA256 校验与确定性重生成通过，工程复核为 `PARTIAL`（尚无 CI/持久运行日志或外部独立审计）；阴性记录 `N001` 不可改写。结果没有写入机器能力，并产生局部后继缺口 `G002`。D002/D003 均不把 `G002` 作为项目下一主线；`G001` 仍未关闭，因为单次受控试验不能证明科学演化能力。
