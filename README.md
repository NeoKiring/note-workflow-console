# Note Workflow Console

> Claude 4.6 Opus / ChatGPT 5.4 / Gemini 3.1 Pro を分業させた note 記事制作フローを、**Human-in-the-Loop 前提で半自動化する GUI プラットフォーム**。

---

## 1. このリポジトリの目的

本リポジトリは、複数の生成AIを使い分けて note 記事を制作する既存ワークフローを、再利用しやすく・差し戻ししやすく・GitHub で追跡しやすい形へ落とし込むための実装リポジトリです。

このプロジェクトが解決したい課題は、主に次の3つです。

1. 次工程で **どのモデルへ、何を、どの形で渡すか** の判断コストを下げること
2. 成果物の保存、版管理、差し戻し判断を **artifact 単位**で構造化すること
3. API 非連携の Web UI 運用を前提に、**完全自動化ではなく半自動化**で制作速度と再現性を上げること

---

## 2. これは何で、何ではないか

### これは何か

- note 記事制作ワークフローの **制作オーケストレータ**
- AI 同士の分業を支える **artifact 管理システム**
- 人間の判断を残したまま、周辺作業を減らす **GUI プラットフォーム**

### これは何ではないか

- Claude / ChatGPT / Gemini を自動でブラウザ操作するツール
- API で各モデルを直接呼び出す自動実行システム
- 単なるチャット履歴保存ツール
- note への自動投稿システム

本プロジェクトの本質は、**AI の自動操作**ではなく、**AI 分業ワークフローの構造化・保存・誘導・差し戻し支援**にあります。

---

## 3. 想定する制作フロー

本システムは、現行の【改善2】ワークフローを基準に設計します。

| モデル | 主担当 | 主な出力 artifact |
|---|---|---|
| ChatGPT | 媒体戦略、記事仕様、主張監査、公開前レビュー | `FREE_PAID_POLICY`, `SERIES_MAP`, `ARTICLE_SPEC`, `CLAIM_LEDGER`, `RISK_REGISTER`, `REVIEW_REPORT`, `PUBLICATION_DECISION` |
| Claude | 論点探索、調査骨格、構成設計、初稿執筆 | `ISSUE_MAP`, `OUTLINE_PLAN`, `RESEARCH_GAP_NOTE`, `DRAFT_ARTICLE`, `REVISION_LOG` |
| Gemini | 独自視点、差別化補強、アイキャッチ、結論強化 | `INSIGHT_MEMO`, `DIFFERENTIATION_NOTE`, `EYECATCH_BRIEF`, `CONCLUSION_ENHANCEMENT_NOTE` |

### 標準フロー

1. ChatGPT で無料 / 有料方針とシリーズ設計を定義する
2. ChatGPT で記事仕様を定義する
3. Claude で論点探索と調査骨格を作る
4. ChatGPT で主張・根拠・危険箇所を整理する
5. Gemini で独自視点・差別化・アイキャッチ方針を追加する
6. Claude で初稿を執筆する
7. ChatGPT で公開前レビューを行う
8. 必要に応じて Gemini で結論や示唆を強化する

---

## 4. 最重要原則

このリポジトリでは、以下を最優先します。

### artifact-first
- チャット履歴ではなく、`ARTICLE_SPEC` や `DRAFT_ARTICLE` のような成果物を正本とします。
- 1つの大きな文章ではなく、再利用しやすい単位へ分けて保存します。

### human-in-the-loop
- 外部AIの実行、承認、差し戻し、公開判断は人間が行います。
- MVP ではブラウザ自動操作を実装しません。

### Git-friendly
- Git diff で差分が追いやすいファイル構成と命名を優先します。
- `raw / parsed / artifacts / rendered` を分離して保存します。

### schema-driven
- artifact ごとに最小 schema を定義し、validator で検証可能にします。
- 出力揺れは parser で吸収し、domain には正規化済みデータを渡します。

### small but extensible
- MVP は軽量構成で作ります。
- ただし、将来の API 連携や複数案件運用を妨げない構造にします。

---

## 5. MVP の範囲

### MVP に含めるもの

- 案件作成・管理
- workflow 進行管理
- Prompt Package 生成
- AI 出力の貼り戻し取り込み
- raw / parsed / normalized / rendered の保存
- artifact の版管理
- 必須 artifact の不足チェック
- review 結果に基づく routing 提案
- GitHub で追跡しやすいファイル出力

### MVP に含めないもの

- Claude / ChatGPT / Gemini のブラウザ自動操作
- 生成AI API の直接呼び出し
- note への自動投稿
- 高度な権限管理
- 完全自動なファクトチェック

---

## 6. 主要概念

### Project
シリーズやテーマ群を束ねる上位単位です。

### Article Case
1本の記事案件です。workflow は case 単位で進みます。

### Artifact
各工程で生成・受け渡し・保存される構造化成果物です。
例: `ARTICLE_SPEC`, `ISSUE_MAP`, `CLAIM_LEDGER`, `DRAFT_ARTICLE`

### Prompt Package
次工程で外部AIへ貼り付ける入力一式です。テンプレート、必要 artifact 抜粋、不足警告、期待出力形式を含みます。

### Routing
`REVIEW_REPORT` や不足検知にもとづき、どの工程へ差し戻すべきかを提案する仕組みです。

---

## 7. 差し戻しルール

レビュー差し戻しの severity は以下を基準にします。

- `A`: 軽微修正 → 現担当で直接修正
- `B`: 構成修正 → Claude の構成 / 初稿工程へ差し戻し
- `C`: 主張・表現安全性修正 → ChatGPT の主張台帳工程へ差し戻し
- `D`: 根拠・事実性修正 → 調査骨格 / 主張台帳工程へ差し戻し

routing ロジックは散在させず、専用モジュールまたはルールテーブルへ集約します。

---

## 8. 想定アーキテクチャ

MVP は以下を前提にします。

- Language: Python
- Web Framework: FastAPI
- UI: Jinja2 + HTMX
- Validation: Pydantic
- Database: SQLite
- Storage: SQLite + File System のハイブリッド

### 採用理由

- Python でドメインロジックと Web バックエンドを一貫して扱いやすい
- Claude Code / Codex での実装支援と相性がよい
- SPA を避けて初期実装を軽く始められる
- content を Git 管理しやすい

---

## 9. リポジトリ構成

現時点の設計上、以下の構成を想定します。

```text
repo/
├─ app/
│  ├─ api/
│  ├─ ui/
│  ├─ domain/
│  ├─ services/
│  ├─ parsers/
│  ├─ validators/
│  ├─ routing/
│  ├─ repositories/
│  └─ shared/
├─ content/
│  └─ projects/
│     └─ <project_id>/
│        └─ <case_id>/
│           ├─ raw/
│           ├─ parsed/
│           ├─ artifacts/
│           ├─ rendered/
│           ├─ prompts/
│           ├─ reviews/
│           └─ exports/
├─ docs/
│  ├─ product/
│  ├─ architecture/
│  ├─ workflows/
│  ├─ prompts/
│  └─ schemas/
├─ tests/
│  ├─ unit/
│  ├─ integration/
│  └─ fixtures/
├─ .github/
│  ├─ ISSUE_TEMPLATE/
│  └─ PULL_REQUEST_TEMPLATE.md
├─ AGENTS.md
├─ CLAUDE.md
└─ README.md
```

### 保存ポリシー

- `raw/`: 外部AIから貼り戻した原文を無編集で保存
- `parsed/`: セクション分割や抽出結果などの中間表現
- `artifacts/`: schema ベースの構造化データ
- `rendered/`: 人が読む Markdown
- `prompts/`: 生成済み Prompt Package
- `reviews/`: review と routing の記録
- `exports/`: 公開向け束ね出力

---

## 10. まず読むべきドキュメント

実装・レビューに入る前に、以下の順で読むことを推奨します。

1. `README.md`
2. `要求仕様書_v1.0_note_workflow_console.md`
3. `基本設計書_v1.0_note_workflow_console.md`
4. `AGENTS.md`
5. `CLAUDE.md`
6. `docs/` 配下の最新版

### 役割の違い

- `README.md`: 初見の開発者向けの入口
- `要求仕様書`: プロダクト要求の正本
- `基本設計書`: アーキテクチャ・データ・画面・処理の正本
- `AGENTS.md`: Codex / OpenAI系エージェント向けの作業規約
- `CLAUDE.md`: Claude Code 系エージェント向けの作業指針

---

## 11. 開発の進め方

### 基本姿勢

- まず domain と workflow を固める
- UI はドメインの表現層として実装する
- routing ルールはコード上で集約する
- raw を直接編集しない
- docs とコードをずらさない

### 変更時に必ず確認すること

- その変更は **artifact-first** を壊していないか
- その変更は **MVP の非目標** を侵食していないか
- その変更で **workflow / routing / schema** の正本更新が必要ではないか
- UI に業務判断が埋め込まれていないか

### ドキュメント更新の原則

以下に影響する変更は、原則としてドキュメント更新を伴います。

- workflow の変更
- artifact schema の変更
- routing ルールの変更
- 保存レイアウトの変更
- 画面遷移や主要画面要素の変更
- 開発運用ルールの変更

---

## 12. 画面の考え方

MVP では、次の画面を中心に組み立てます。

| 画面 | 役割 |
|---|---|
| 案件一覧 | 案件全体の俯瞰 |
| 案件詳細 / 工程ボード | 現在地、次工程、artifact 充足の確認 |
| Prompt Package 生成 | 外部AIへ貼る入力の組み立て |
| 結果取り込み | AI 出力の貼り戻しと artifact 抽出 |
| artifact 詳細 | rendered / normalized / linked ids / diff の確認 |
| レビュー / 差し戻し | severity 集計と routing 提案 |
| 最終出力 | 公開前チェックと export |

UI は CRUD 画面の集合ではなく、**工程ガイド**として機能することを重視します。

---

## 13. 開発担当の想定分担

### Claude Code 向け

- domain model 設計
- workflow state machine 実装
- routing rule 実装
- parser / validator の堅牢化
- 複雑な構造変更

### Codex 向け

- UI 実装
- Issue 駆動の小機能実装
- PR レビュー補助
- ドキュメント整備補助
- テストケース追加

詳細ルールは `AGENTS.md` と `CLAUDE.md` を参照してください。

---

## 14. 初期マイルストーン

### M1: ドメインの固定
- artifact schema 定義
- workflow stage 定義
- routing rule 定義

### M2: コア機能の実装
- 案件作成
- Prompt Package 生成
- 結果取り込み
- artifact 保存

### M3: 品質管理の実装
- review 取り込み
- severity routing
- diff 表示
- 不足 artifact 可視化

### M4: 運用整備
- GitHub 連携前提の保存整備
- docs / templates 整備
- export 整備

---

## 15. 受け入れ基準の要約

MVP の受け入れ条件は、少なくとも次を満たすことです。

- 1案件について、戦略設計から公開前レビューまでの artifact を登録・閲覧・更新できる
- 次工程、対象モデル、必要入力 artifact を自動提示できる
- AI 出力を貼り戻し、artifact 単位へ分解・保存できる
- `REVIEW_REPORT` から severity に応じた差し戻し先を提案できる
- artifact の版差分を確認できる
- GitHub で追跡しやすい形でファイル出力できる
- 不足 artifact や blocking 指摘を公開前に可視化できる

詳細は要求仕様書を参照してください。

---

## 16. コントリビューション方針

Issue / PR を作る際は、必ずテンプレートを利用してください。

- 機能追加: `feature_request.md`
- 不具合報告: `bug_report.md`
- ワークフロー / artifact / routing の変更提案: `workflow_rule_change.md`
- 実装提案・変更提出: `PULL_REQUEST_TEMPLATE.md`

テンプレートでは、単に「何を変えるか」ではなく、**どの workflow / artifact / stage / docs に影響するか** を明示することを求めます。

---

## 17. 現状ステータス

この README は **初版**です。

現時点では、要求仕様書 v1.0 / 基本設計書 v1.0 / `AGENTS.md` / `CLAUDE.md` と整合する、開発着手用の入口として位置づけます。

今後、実装が進んだら以下を追記してください。

- 実際のセットアップ手順
- 実行コマンド
- テストコマンド
- 画面キャプチャ
- fixture の使い方
- export 仕様

---

## 18. 参考資料

- `要求仕様書_v1.0_note_workflow_console.md`
- `基本設計書_v1.0_note_workflow_console.md`
- `AGENTS.md`
- `CLAUDE.md`
- `【ChatGPT】note執筆フロー【改善2】.md`
- `【Claude】note執筆フロー【改善2】.md`
- `【Gemini】note執筆フロー【改善2】.md`

