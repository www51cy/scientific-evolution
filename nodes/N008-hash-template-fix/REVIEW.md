# N008 独立复核记录

> **对象契约**：类型=复核证据；初衷=记录独立上下文复核者对 N008 模板字段修复的评审；职责=保留判定、哈希核验与依据；边界=不等同于外部人类独立审计。

## 独立性说明

- 复核由独立上下文 AI 复核者完成，未参与起草；只读检查预注册 `ec5793bffb2391ddf03a00bd15e19430d1b89bd9` 与产物 `eea4b51b7b58586e3afcfaa332e86cabb95b55b9`。
- 非外部人类或第三方审计；预算 1 轮，本轮 `PASS`。

## 复核结论

**判定：`PASS`。**

### 逐条成功标准

| # | 标准 | 结果 | 依据 |
|---|---|---|---|
| 1 | 模板 §4 含完整格式与“哈希≠真理性”说明 | 满足 | 产物 `templates/NODE.md` 第 30 行同时包含 40 位 commit、路径、64 位小写 SHA-256、短哈希/分支/工作区禁令、原文“哈希一致仅证明内容/版本一致，不证明结论成立或科学演化”及 `GOVERNANCE.md` §4.1、§4.1.1 引用 |
| 2 | N007 规则未弱化、示例哈希一致、旧记录未改 | 满足 | `git diff d7f3a15 eea4b51` 对治理/结构/定义仅状态行变更；三条 PR001 示例重新计算一致；N001–N006 记录无差异 |
| 3 | 预注册先于产物 | 满足 | `ec5793b` 为 `eea4b51` 的父提交，预注册提交仅新增预注册文件 |
| 4 | 1 轮复核 PASS | 满足 | 本轮为 N008 第 1 轮独立复核，无超预算或追加轮次 |

### 哈希核验

- 示例哈希重算一致：
  - `preregistrations/PR001.md` = `a01e623206dd263019e2f2bf030ac4dd42dcca4e8e560715888615f7bb2203ab`
  - `evidence/PR001/result.json` = `5e7d49fc84dd274c4fd25f98c809fbe78229e00adcda20374e775f1025be2d34`
  - `evidence/PR001/SHA256SUMS` = `091206cdaf7d6a19d431d5d6a3a5c5bd6089625454f1c76d7e8b0ed8cc8441c2`
- 预注册文件 `ec5793b...:nodes/N008-hash-template-fix/PREREGISTRATION.md#sha256:7a9955139654697d8d3b554d238a4aae47919880b4e084f5cf99a362c706ba72`
- 产物：
  - `eea4b51...:templates/NODE.md#sha256:d4d6f9857c5a2827ee51ae225ee1ef845982bd280092c975b6eb2b988237f5a2`
  - `eea4b51...:GOVERNANCE.md#sha256:6aea281293fc09b76515ebe2c8bbbb03cd7189128f6cc90248ec02b0922adf0b`
  - `eea4b51...:STRUCTURE.md#sha256:59657cccd3d007bdfddaaedf77d9b19f5d3535aabc6c1cdde78fde7c4456d215`
  - `eea4b51...:DEFINITION.md#sha256:6831f21e7cde54299b9c6ca28f53d12065bc8b1191a9518d54a325f18787fafe`

### 阻断条款

无。
