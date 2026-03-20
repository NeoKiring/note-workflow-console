# Storage Layout

## 1. 保存方針

保存は **SQLite + File System のハイブリッド** とする。

- SQLite: 一覧、検索、関連、現在状態
- File System: raw / parsed / normalized / rendered / prompts / reviews / exports

---

## 2. ディレクトリ構造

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

---

## 3. 各ディレクトリの意味

### raw/
外部AIから貼り戻した原文。  
正本の一次保存であり、不可逆変換前の証跡。

### parsed/
見出し分割、artifact 境界抽出、front matter 解析などの中間表現。

### artifacts/
schema ベースの正規化済み構造。  
YAML または JSON を想定するが、MVP では YAML 優先。

### rendered/
人間が読む Markdown。  
Prompt Package 差し込みやレビュー参照の主入力になる。

### prompts/
生成した Prompt Package。  
いつ、どの stage に、何を元に、どのテンプレートで作られたかが追えること。

### reviews/
`REVIEW_REPORT` と routing 記録。  
差し戻し判断の証跡を残す。

### exports/
note 公開向けの束ね出力。  
例: `main_article.md`, `title_candidates.md`, `cta.md`

---

## 4. 命名方針

### 原則
- 可読性優先
- 時系列が追える
- artifact_type と version が分かる
- Git diff で比較しやすい

### 例
- `raw/20260319T174500_chatgpt_claim_audit.md`
- `parsed/20260319T175200_claim_audit_sections.yaml`
- `artifacts/CLAIM_LEDGER__CL-001__v1.0.yaml`
- `rendered/CLAIM_LEDGER__CL-001__v1.0.md`
- `prompts/20260319T180100_stage-claim_audit__chatgpt.md`
- `reviews/REVIEW_REPORT__RR-001__v1.0.yaml`

---

## 5. DB とファイルの関係

SQLite では以下を主に持つ。

- project
- case
- artifact metadata
- artifact version metadata
- latest pointer
- prompt package metadata
- review / routing metadata
- stage transition log

ファイル実体は file path で関連付ける。

---

## 6. 保存時の不変条件

- raw は上書きしない
- artifact version は上書きしない
- 最新版は pointer 更新で表現する
- validator 失敗時も raw は保存する
- parsed / artifact / rendered の生成失敗を review しやすくする

---

## 7. export の初期想定

```text
exports/
├─ main_article.md
├─ title_candidates.md
├─ cta.md
├─ internal_links.md
└─ publish_checklist.md
```

export は最終用途に合わせた束ね出力であり、artifact の代替正本ではない。
