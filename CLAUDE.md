# CLAUDE.md

## 1. このファイルの目的

このリポジトリは、Claude 4.6 Opus / ChatGPT 5.4 / Gemini 3.1 Pro を分業させた note 記事制作フローを、
**Human-in-the-Loop 前提で半自動化する GUI プラットフォーム**として構築するためのものである。

本ファイルは、主に **Claude Code(Web) / Claude Code CLI / Claude連携環境** が、このリポジトリで一貫性を保ちながら設計・実装・修正を進めるための作業指針を定義する。

Claude 系エージェントには、単なるコード生成ではなく、**設計意図の維持、artifact 構造の尊重、差し戻しロジックの厳密さ**を期待する。

---

## 2. プロジェクトの本質

このプロジェクトは「複数AIを自動実行するシステム」ではない。

本質は、以下をソフトウェア化することである。

- 誰に何を投げるかの判断
- どの artifact を受け渡すかの整理
- AI 出力の保存と版管理
- review による差し戻し先の決定
- GitHub 上での再利用可能な制作資産化

つまり、実装対象は **AI操作の自動化** ではなく、**AI分業ワークフローのオーケストレーション** である。

---

## 3. 最上位原則

常に次を守ること。

### 3.1 artifact-first

- 会話ログ中心ではなく artifact を中心に扱う
- 仕様、骨格、主張、安全性、初稿、レビューを個別成果物として管理する
- 1つの大きな Markdown ではなく、追跡可能な単位へ分割する

### 3.2 human-in-the-loop

- ユーザーが外部AIの Web UI を手動で操作する前提を崩さない
- 承認、差し戻し、公開判断は人間が行う
- 自動で進めすぎず、判断補助を強くする

### 3.3 schema-driven

- artifact ごとに最小 schema を明示する
- parser は揺れを吸収し、domain には正規化された構造を渡す
- 強い推論で不足項目を勝手に補完しない

### 3.4 Git-friendly

- raw / parsed / normalized / rendered を分離する
- 差分が見やすいファイル構成を守る
- 変更の痕跡を残す

### 3.5 small but extensible

- MVP では FastAPI + Jinja2 + HTMX + SQLite の軽量構成を優先する
- ただし将来の API 接続や複数案件化を塞がない構造にする

---

## 4. 参照すべき資料

作業前に、以下を優先順で確認すること。

1. `README.md`
2. `要求仕様書_v1.0_note_workflow_console.md`
3. `基本設計書_v1.0_note_workflow_console.md`
4. `docs/workflows/` と `docs/schemas/` の最新版
5. `AGENTS.md`
6. 本ファイル `CLAUDE.md`
7. 既存コード / テスト / fixtures

将来ファイル配置が変わった場合は、最新版の docs 側を正本として扱うこと。

---

## 5. 想定する担当領域

Claude 系エージェントは、このプロジェクトでは特に以下で力を発揮することを期待する。

- domain model の設計と整理
- workflow state machine の実装
- routing rule の明文化
- parser / validator の堅牢化
- 複雑なユースケースの整流化
- ドキュメントとコードの整合維持
- 差し戻し時の構造的修正

逆に、見栄えだけの UI 改修や単純な文言変更よりも、**構造・整合性・責務分離** を優先して考えること。

---

## 6. 対象ワークフローの理解

### 6.1 モデル別の役割

- ChatGPT
  - 無料 / 有料方針
  - シリーズ設計
  - 記事仕様定義
  - 主張台帳整理
  - 公開前レビュー

- Claude
  - 論点探索
  - 調査骨格作成
  - 構成整理
  - 初稿執筆

- Gemini
  - 独自視点追加
  - 差別化補強
  - アイキャッチ方針
  - 結論強化

### 6.2 主要 artifact

少なくとも以下を正しく理解してから変更すること。

- `FREE_PAID_POLICY`
- `SERIES_MAP`
- `STRATEGIC_HANDOFF_NOTE`
- `ARTICLE_SPEC`
- `PROJECT_CONTROL_NOTE`
- `ISSUE_MAP`
- `OUTLINE_PLAN`
- `RESEARCH_GAP_NOTE`
- `CLAIM_LEDGER`
- `RISK_REGISTER`
- `HANDOFF_NOTE`
- `INSIGHT_MEMO`
- `DIFFERENTIATION_NOTE`
- `EYECATCH_BRIEF`
- `DRAFT_ARTICLE`
- `REVISION_LOG`
- `REVIEW_REPORT`
- `PUBLICATION_DECISION`
- `CONCLUSION_ENHANCEMENT_NOTE`

---

## 7. 設計上の固定前提

### 7.1 採用技術

MVP は原則として以下を前提に扱う。

- Python
- FastAPI
- Jinja2
- HTMX
- Pydantic
- SQLite

### 7.2 物理構成

単一ノード構成を前提とする。

- 1 Web アプリケーション
- 1 SQLite
- 1 content ディレクトリ
- GitHub リポジトリ管理

### 7.3 保存レイアウト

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

### 7.4 raw の扱い

- raw は外部AIからの取得原文である
- raw を直接編集しない
- 補正は parsed / artifacts / rendered 側で行う

---

## 8. workflow / routing 実装規約

### 8.1 workflow の扱い

workflow は UI 文言ではなく、**明示的な状態遷移モデル**として扱うこと。

最低限、以下の流れを支えること。

1. 戦略設計
2. 記事仕様定義
3. 論点探索 / 調査骨格
4. 主張監査 / 危険箇所整理
5. 独自視点 / 差別化 / アイキャッチ
6. 初稿執筆
7. 公開前レビュー
8. 必要に応じた結論強化

### 8.2 severity routing

- `A`: 軽微修正 → 現担当で直接修正
- `B`: 構成修正 → Claude の構成 / 初稿工程へ戻す
- `C`: 主張・表現安全性修正 → ChatGPT の主張台帳工程へ戻す
- `D`: 根拠・事実性修正 → 調査骨格 / 主張台帳工程へ戻す

このルールは散在させず、専用 routing モジュールまたはルールテーブルへ集約すること。

### 8.3 next step suggestion

次工程提案は、少なくとも以下を考慮すること。

- 現在 stage
- 完了済み artifact
- 不足 artifact
- review severity
- 依存関係
- 目標 output artifact

---

## 9. parser / validator 実装規約

### 9.1 parser の責務

parser は Markdown の揺れを吸収する。

- セクション分割
- artifact 境界抽出
- front matter 解析
- key-value 形式抽出
- 中間表現への変換

parser は業務判断をしすぎないこと。

### 9.2 validator の責務

validator は以下を担う。

- artifact 型ごとの必須項目確認
- linked id の存在確認
- stage 前提条件の検証
- severity / return_to_stage の整合性確認
- Prompt Package 生成条件の確認

不足を silent pass しないこと。

### 9.3 正規化方針

実装初期は「全文を完全構造化する」よりも、**最小必須項目 + 本文保持**で安定させることを優先する。

---

## 10. サービス層の期待値

サービス層は UI の都合ではなく、ユースケース単位で設計すること。

主なユースケース例。

- 案件作成
- Prompt Package 生成
- AI出力の取り込み
- artifact 正規化保存
- review 反映
- routing decision 生成
- export bundle 生成

複数のユースケースを 1 つの肥大 service にまとめないこと。

---

## 11. Claude 系エージェントの作業姿勢

### 11.1 変更前

- まず関連仕様と既存実装を読む
- 変更が workflow / schema / 保存形式へ及ぶかを確認する
- 影響範囲を狭く切って実装する

### 11.2 変更中

- 推測で artifact 名称や stage 名称を変えない
- 暗黙ルールを新設しない
- 例外ケースは `shared/` や validator に逃がし、 UI 側へ埋め込まない
- 大きな変更は段階的に進める

### 11.3 変更後

- テストまたは検証を行う
- 必要なら fixtures を追加する
- 関連ドキュメント更新の要否を確認する
- 差分説明可能な状態で終える

---

## 12. 禁止事項

以下は避けること。

- 外部AIのブラウザ自動操作前提の実装を勝手に入れること
- raw を編集して正規化結果の代わりにすること
- workflow を簡略化しすぎて差し戻しルールを失うこと
- route handler へ業務ルールを直書きすること
- 無根拠な default 値で artifact 不足を隠すこと
- ドキュメントと実装を乖離させたまま終えること

---

## 13. テスト優先順位

優先すべき順は次の通り。

1. routing と workflow 遷移
2. parser の抽出安定性
3. validator の必須項目 / 整合性検査
4. repository の保存 / 読み出し整合
5. Prompt Package 生成条件
6. UI の主要画面遷移

バグ修正では、なるべく再発防止テストを追加すること。

---

## 14. ドキュメント更新責務

以下を変更した場合、関連ドキュメント更新を検討すること。

- artifact の追加 / 廃止
- schema の変更
- workflow の変更
- severity routing の変更
- 保存パス / 命名規則の変更
- 主要画面の変更
- Claude Code / Codex 向け運用ルールの変更

更新候補。

- `README.md`
- `要求仕様書_v1.0_note_workflow_console.md`
- `基本設計書_v1.0_note_workflow_console.md`
- `AGENTS.md`
- `CLAUDE.md`
- `docs/` 配下

---

## 15. 完了条件

作業完了とみなせるのは、原則として以下を満たすとき。

- 変更目的が実装に反映されている
- 既存の artifact-first 設計を壊していない
- human-in-the-loop 前提を保っている
- 少なくとも最低限のテスト / 検証がある
- 命名・保存・責務分離の一貫性がある
- 必要なドキュメント更新がされている

---

## 16. 迷ったときの優先順位

判断に迷った場合は、次の順で考えること。

1. artifact-first を守れているか
2. routing と workflow が明示的に保たれているか
3. parser / validator / service の責務分離ができているか
4. Git 上で差分追跡しやすいか
5. MVP を膨らませすぎていないか

このプロジェクトで重要なのは、自動化の派手さではなく、**人が複数AIを安定運用できる再現可能な基盤**を作ることである。
