# AGENTS.md

## 1. このファイルの目的

このリポジトリは、Claude 4.6 Opus / ChatGPT 5.4 / Gemini 3.1 Pro を分業させた note 記事制作フローを、
**Human-in-the-Loop 前提で半自動化する GUI プラットフォーム**として実装するためのものである。

本ファイルは、主に **Codex(Web) / OpenAI系のコーディングエージェント** が、このリポジトリで安全かつ一貫した実装を行うための作業規約を定義する。

このリポジトリで最重要なのは、チャット操作の自動化ではなく、**artifact-first の制作オーケストレーション**を実装することである。

---

## 2. 最上位方針

常に以下を優先すること。

1. **artifact-first**
   - 会話履歴ではなく成果物を正本として扱う。
   - `ARTICLE_SPEC`、`CLAIM_LEDGER`、`DRAFT_ARTICLE` などの artifact を中心に設計・実装する。

2. **human-in-the-loop**
   - 外部AIの実行、コピペ、承認、差し戻しの最終責任は人間にある。
   - MVP では外部AIのブラウザ自動操作を実装しない。

3. **Git-friendly**
   - 差分が追える構造・命名・保存単位を優先する。
   - 本文・正規化データ・raw 取得結果は分離して保存する。

4. **schema-driven**
   - artifact ごとの最小 schema をコード上で明示し、検証可能にする。
   - 出力揺れは parser で吸収し、domain へは正規化済みデータを渡す。

5. **small but extensible**
   - 初期実装では軽量にまとめる。
   - ただし将来の API 連携や複数案件運用を妨げる密結合は避ける。

---

## 3. リポジトリの目的

このシステムの目的は次の通り。

- 記事案件を作成・追跡できること
- workflow の現在地と次工程を明示できること
- 次工程へ渡す Prompt Package を生成できること
- 外部AIの出力を貼り戻して artifact として保存できること
- 必須 artifact の不足や不整合を検知できること
- review 結果から差し戻し先を提案できること
- GitHub 上で制作資産を継続管理できること

---

## 4. 参照順序

作業前に、以下を優先順で参照すること。

1. `README.md`
2. `要求仕様書_v1.0_note_workflow_console.md`
3. `基本設計書_v1.0_note_workflow_console.md`
4. `docs/` 配下の設計・運用ドキュメント
5. 本ファイル `AGENTS.md`
6. `CLAUDE.md`
7. `tests/` と既存実装

将来的に仕様書が `docs/product/` や `docs/architecture/` へ移された場合は、**最新版の配置先を正本**として扱うこと。

---

## 5. プロダクト理解

### 5.1 対象ワークフロー

本システムは、現行の【改善2】ワークフローを基準にする。

- ChatGPT 担当
  - 無料 / 有料方針
  - シリーズ設計
  - 記事仕様定義
  - 主張台帳整理
  - 公開前レビュー

- Claude 担当
  - 論点探索
  - 調査骨格作成
  - 構成整理
  - 初稿執筆

- Gemini 担当
  - 独自視点追加
  - 差別化補強
  - アイキャッチ方針
  - 結論強化

### 5.2 主要 artifact

最低限、以下の artifact を理解してから実装すること。

- 戦略・企画系
  - `FREE_PAID_POLICY`
  - `SERIES_MAP`
  - `STRATEGIC_HANDOFF_NOTE`
  - `ARTICLE_SPEC`
  - `PROJECT_CONTROL_NOTE`

- 骨格・安全性管理系
  - `ISSUE_MAP`
  - `OUTLINE_PLAN`
  - `RESEARCH_GAP_NOTE`
  - `CLAIM_LEDGER`
  - `RISK_REGISTER`
  - `HANDOFF_NOTE`

- 差別化・補強系
  - `INSIGHT_MEMO`
  - `DIFFERENTIATION_NOTE`
  - `EYECATCH_BRIEF`
  - `CONCLUSION_ENHANCEMENT_NOTE`

- 執筆・レビュー系
  - `DRAFT_ARTICLE`
  - `REVISION_LOG`
  - `REVIEW_REPORT`
  - `PUBLICATION_DECISION`

---

## 6. MVP の境界

### 6.1 MVP に含めるもの

- 案件作成・管理
- workflow 進行管理
- Prompt Package 生成
- AI出力の貼り戻し取り込み
- raw / parsed / normalized / rendered の保存
- artifact の版管理
- 必須 artifact の不足チェック
- review 結果に基づく routing 提案
- GitHub で追跡しやすい保存

### 6.2 MVP に含めないもの

- Claude / ChatGPT / Gemini のブラウザ自動操作
- API によるモデル直接呼び出し
- note への自動投稿
- 高度な権限管理
- 完全自動なファクトチェック

MVP の範囲外を実装しそうな変更は、既存スコープとの整合を明記してから行うこと。

---

## 7. 実装原則

### 7.1 レイヤ責務

想定構成は以下。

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

- `domain/`
  - artifact、workflow state、routing decision 等の中核モデル
- `services/`
  - ユースケース実行
- `parsers/`
  - Markdown からの分解・抽出・正規化
- `validators/`
  - schema、整合性、遷移前提の検証
- `routing/`
  - 差し戻し先と次工程の決定
- `repositories/`
  - SQLite と file system の橋渡し
- `ui/`
  - 表示責務のみ。業務判断を埋め込まない

### 7.2 依存方向

- `ui -> services -> domain`
- `services -> repositories / parsers / validators / routing`
- `domain` は UI や I/O 実装詳細に依存しない

### 7.3 保存戦略

DB とファイルのハイブリッド構成を維持すること。

- SQLite
  - 一覧、検索、状態管理、関連参照
- file system
  - 本文、normalized payload、rendered markdown、raw output

raw を直接編集しないこと。

---

## 8. workflow と routing の固定ルール

### 8.1 基本工程

最低限、以下の流れを保つこと。

1. 戦略設計
2. 記事仕様定義
3. 論点探索 / 調査骨格
4. 主張監査 / 危険箇所整理
5. 独自視点 / 差別化 / アイキャッチ
6. 初稿執筆
7. 公開前レビュー
8. 必要に応じた結論強化

### 8.2 差し戻し severity

- `A`: 軽微修正 → 現担当で直接修正
- `B`: 構成修正 → Claude の構成 / 初稿工程へ差し戻し
- `C`: 主張・表現安全性修正 → ChatGPT の主張台帳整理工程へ差し戻し
- `D`: 根拠・事実性修正 → 調査骨格 / 主張台帳工程へ差し戻し

routing を if 文の散在で表現せず、**明示的なルールテーブルまたは専用モジュール**で扱うこと。

---

## 9. artifact 取り扱い規約

### 9.1 保存単位

各案件は概ね以下に保存する。

```text
content/projects/<project_id>/<case_id>/
├─ raw/
├─ parsed/
├─ artifacts/
├─ rendered/
├─ prompts/
├─ reviews/
└─ exports/
```

### 9.2 raw / parsed / normalized / rendered の意味

- `raw/`
  - 外部AIから取得した原文
  - 不可逆変換前の一次保存
- `parsed/`
  - セクション分割や抽出結果などの中間表現
- `artifacts/`
  - schema ベースの正規化結果
- `rendered/`
  - 人間が読む Markdown

### 9.3 命名規則

- 案件ID: `case-YYYYMMDD-xxx`
- artifact: `<artifact_type>__<artifact_id>__<version>.<ext>`
- raw: `<stage>__<source_model>__<timestamp>.md`

命名は勝手に短縮しないこと。

---

## 10. UI 実装の原則

- 初期 UI は **FastAPI + Jinja2 + HTMX** 前提で進める
- 重い SPA を先に持ち込まない
- MVP では以下を優先する
  - 案件一覧
  - 工程ボード
  - artifact 一覧 / 詳細
  - Prompt Package 表示
  - 出力取り込み
  - review / routing 表示
  - diff 表示

UI は見栄えよりも、**どの artifact があり / 何が欠け / 次に何をするか**が瞬時に分かることを優先する。

---

## 11. Codex 向け実務ルール

### 11.1 作業の進め方

- 変更前に、関連する仕様・既存コード・テストを読む
- 1つの変更で複数の責務を混ぜすぎない
- 大きい作業は、小さな実装単位に分解してから着手する
- 推測で artifact schema を変えない
- 設計変更を伴う場合は、コードだけでなく関連ドキュメントも更新する

### 11.2 変更優先度

以下を優先する。

1. domain / schema / routing の正しさ
2. parser / validator の堅牢性
3. 永続化の整合性
4. UI の操作性
5. 補助的な最適化

### 11.3 禁止事項

- raw データの上書き
- schema を曖昧なまま実装すること
- route handler に業務ルールを直書きすること
- reviewer が判断すべきことを silent default にすること
- 仕様未確認のまま workflow を短絡化すること

---

## 12. テスト方針

最低限、以下を重視すること。

### 12.1 優先テスト対象

- parser の抽出安定性
- validator の必須項目検知
- workflow 遷移制御
- routing severity 判定
- repository の保存 / 読み出し整合
- Prompt Package 生成における不足 artifact の検知

### 12.2 テスト粒度

- `tests/unit/`
  - domain, parsers, validators, routing
- `tests/integration/`
  - service 経由の end-to-end に近い流れ
- `tests/fixtures/`
  - 実際の AI 出力に近い Markdown 断片

バグ修正時は、可能なら再発防止テストを追加すること。

---

## 13. ドキュメント更新ルール

以下に該当する変更では、関連ドキュメント更新を忘れないこと。

- artifact 型追加
- schema 変更
- workflow 変更
- routing 変更
- 画面遷移変更
- 保存場所 / 命名規則変更
- 開発ルール変更

少なくとも以下のどれを更新すべきか確認すること。

- `README.md`
- `要求仕様書_v1.0_note_workflow_console.md`
- `基本設計書_v1.0_note_workflow_console.md`
- `AGENTS.md`
- `CLAUDE.md`
- `docs/` 配下

---

## 14. 完了条件

タスク完了と見なせるのは、原則として以下を満たしたとき。

- 変更目的がコード上で実現されている
- 既存設計と矛盾していない
- 最低限のテストまたは検証がある
- 既存の命名・保存・責務分離を壊していない
- 必要なドキュメント更新が済んでいる
- ユーザーが次の判断をしやすい形で成果が残っている

---

## 15. 困ったときの判断基準

迷った場合は、以下の順で判断すること。

1. artifact-first を守れているか
2. Human-in-the-Loop を壊していないか
3. Git diff で追いやすいか
4. parser / validator / routing に責務を寄せられないか
5. MVP を不必要に膨らませていないか

このプロジェクトでは、派手な自動化よりも、**人が迷わず運用できる構造化と再現性**が価値である。
