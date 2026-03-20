# docs/ README

この `docs/` は、Note Workflow Console の**運用・設計・実装判断の真実源を段階的に集約していくためのディレクトリ**です。  
現時点ではトップレベルの要求仕様書 v1.0 / 基本設計書 v1.0 も正本として有効ですが、今後の運用では以下の `docs/` 配下を更新中心とすることを想定します。

---

## 1. このディレクトリの役割

`docs/` 配下は、次の目的で使います。

- プロダクト方針の共有
- アーキテクチャ判断の固定
- workflow / routing の明文化
- artifact schema の集約
- Prompt Package テンプレートの正本化
- Claude Code / Codex / 人間の間で参照先を一本化すること

---

## 2. 現時点の参照優先順位

現行の初期運用では、以下の順で参照してください。

1. `README.md`
2. ルートの `要求仕様書_v1.0_note_workflow_console.md`
3. ルートの `基本設計書_v1.0_note_workflow_console.md`
4. `docs/workflows/`
5. `docs/schemas/`
6. `docs/architecture/`
7. `docs/prompts/`
8. `AGENTS.md`
9. `CLAUDE.md`

将来的には、workflow / schema / prompt の正本は `docs/` 側へ寄せます。

---

## 3. ディレクトリ構成

```text
docs/
├─ README.md
├─ product/
│  ├─ product_overview.md
│  └─ mvp_scope.md
├─ architecture/
│  ├─ system_overview.md
│  └─ storage_layout.md
├─ workflows/
│  ├─ workflow_master.md
│  ├─ stage_matrix.md
│  └─ routing_rules.md
├─ schemas/
│  ├─ README.md
│  ├─ common_fields.md
│  └─ artifact_catalog.md
└─ prompts/
   ├─ README.md
   ├─ chatgpt/
   │  ├─ strategy_policy.md
   │  ├─ article_spec_definition.md
   │  ├─ claim_audit.md
   │  └─ pre_publish_review.md
   ├─ claude/
   │  ├─ issue_discovery.md
   │  └─ drafting.md
   └─ gemini/
      ├─ insight_enrichment.md
      └─ conclusion_enhancement.md
```

---

## 4. 更新ルール

以下に該当する変更では、`docs/` 更新を原則必須とします。

- workflow stage の追加・削除・名称変更
- artifact 型の追加・削除・必須項目変更
- routing severity の変更
- Prompt Package のテンプレート変更
- 保存パス / 命名規則の変更
- 主要画面の責務変更
- MVP 範囲の変更

---

## 5. docs/ の使い分け

### product/
何を作るか、何を作らないか、何を優先するかを扱います。  
要求仕様書と重なる内容はありますが、実装・運用時に迷いやすい論点を簡潔に引けるように整理します。

### architecture/
どう作るか、どの責務で分けるか、どこに保存するかを扱います。

### workflows/
誰がいつ何を担当し、何を input / output にし、どう差し戻すかを扱います。  
**将来的な真実源の中核**です。

### schemas/
artifact の定義と共通フィールドを扱います。  
`app/domain/` と一貫させます。

### prompts/
各 stage で Prompt Package を生成する際のテンプレート原本を置きます。  
あくまで「貼り付けベース」のテンプレートであり、API 呼び出し仕様ではありません。

---

## 6. 運用メモ

- `docs/` は実装コードの写経置き場にしない
- 画面文言だけの話でも、workflow や schema に影響するなら `docs/` を更新する
- 迷った場合は `workflows/` と `schemas/` を先に更新し、その後でコードを合わせる
