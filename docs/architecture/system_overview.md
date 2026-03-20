# System Overview

## 1. アーキテクチャ要約

MVP では、**FastAPI + Jinja2 + HTMX + SQLite + File System** を採用する。  
重いフロントエンドや分散構成を避け、artifact-first の業務ロジックを先に安定させる。

---

## 2. 層構成

```text
Presentation Layer
  - HTML / Jinja2 / HTMX
Application Layer
  - use case / orchestration service
Domain Layer
  - artifact / stage / routing / validation rule
Infrastructure Layer
  - SQLite / file storage / serializer
```

---

## 3. 主モジュール

```text
app/
├─ api/
├─ ui/
├─ domain/
├─ services/
├─ parsers/
├─ validators/
├─ routing/
├─ repositories/
└─ shared/
```

### api/
HTTP エンドポイントと画面遷移の入口。

### ui/
一覧、詳細、Prompt Package、artifact 詳細、diff 表示などの UI 表現。

### domain/
`ArticleCase`、`Artifact`、`WorkflowStage`、`PromptPackage`、`ReviewDecision` などの中心モデル。

### services/
案件作成、Prompt Package 生成、出力取り込み、レビュー反映、export 生成などのユースケース。

### parsers/
raw Markdown からセクション分割・artifact 抽出候補作成・中間表現化を担う。

### validators/
必須項目、前提条件、linked ID、severity と戻り先の整合性を担保する。

### routing/
stage 遷移と差し戻しルールを一元管理する。

### repositories/
SQLite と file system の橋渡しを行う。

---

## 4. 依存方向

- `ui -> services -> domain`
- `services -> repositories / parsers / validators / routing`
- `domain` は UI やファイル I/O に依存しない

この方向を崩さない。

---

## 5. 主要ユースケース

1. 案件を作成する
2. 案件詳細で現在地を確認する
3. Prompt Package を生成する
4. 外部AIへ貼る
5. 出力を貼り戻す
6. artifact を抽出・検証・保存する
7. review に基づき戻り先を判断する
8. export を生成する

---

## 6. 設計判断

### なぜ SPA ではないか
MVP の本質は、複雑な動的 UI ではなく workflow / schema / routing の安定化にあるため。

### なぜ SQLite + file system か
一覧や検索は DB が得意で、本文や raw はファイルが Git-friendly だから。

### なぜ parser / validator / routing を分離するか
AI 出力の揺れ・整合性チェック・戻り先判断は、それぞれ失敗のしかたが違うため。

---

## 7. 守るべき禁止事項

- raw を上書き編集しない
- UI に業務判断を埋め込まない
- routing を複数箇所の if 文で散在させない
- schema 変更を docs なしで進めない
