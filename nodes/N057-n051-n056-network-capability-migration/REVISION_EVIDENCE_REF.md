# N057 证据格式补正（按 2026-12-26 N056–N057 远端审计 §8.4，由 N058 执行）

> **对象契约**：类型=预注册证据引用格式修正记录；初衷=执行远端审计 `27f868b4b37f048898093d37e8e0c27e9cf4b5f3:handoffs/20261226-n056-n057-audit-and-next-step.md#sha256:8c064355d11bb5dd4370ffa781c87cbb61f0088c4785a6ca59cd9f33b74dcac6` §8.4：补齐 N057 预注册对 `INPUT_RULING_20261226.md` 的完整 commit/path/SHA 引用；职责=保留旧/新引用、依据与可比状态；边界=不改裁决内容、旧版本保留于 git 历史；不改变 N057 工程/治理 `PARTIAL` 裁定。

## 修订

- 旧（`590360aab3e8597caa3ce8aea9c3591dd1f76427:nodes/N057-n051-n056-network-capability-migration/PREREGISTRATION.md#sha256:7c12d68cc3c182c525c78718856b10714068934151467d3ed92ee02f1d691205` 第7行）：
  `INPUT_RULING_20261226.md#sha256:35e3b65acc059f68ec50cb918620b76de833fe6bb9f4bc368094587d18b16999`（相对路径 + SHA，无完整 commit）。
- 新（N058 提交中修订后的 `PREREGISTRATION.md`，sha256 `d740a93e3ea3a3d7776f5d3a911898c19b75487f831ea9c79a9eaf6cb4d6b52f`）：
  `c693c43d8f4bb02e65cd2b6eab8667a690c4f98e:nodes/N057-n051-n056-network-capability-migration/INPUT_RULING_20261226.md#sha256:35e3b65acc059f68ec50cb918620b76de833fe6bb9f4bc368094587d18b16999`。
- 依据：`AGENTS.md` §5、`GOVERNANCE.md` §4.1/§4.1.1（完整 40 位 commit + 路径 + 64 位小写 SHA-256）；审计 §8.4。
- 内容与外部输入原文未变；仅引用格式补全；旧版保留于 git 历史（`c693c43...`/`590360a...`）。N057 工程/治理仍 `PARTIAL`（1/1 复核 PARTIAL、修订未再复核），不签发 PASS。
