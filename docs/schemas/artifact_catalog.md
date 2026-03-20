# Artifact Catalog

## 1. 目的

この文書は、MVP で扱う artifact の一覧、役割、主担当、最低必須項目を整理したカタログである。

---

## 2. 戦略・企画系

### FREE_PAID_POLICY
- 主担当: ChatGPT
- 役割: 無料 / 有料の切り分け原則を定義する
- 最低必須項目:
  - `artifact_type`
  - `artifact_id`
  - `version`
  - `status`
  - `monetization_principle`
  - `free_paid_decision_rules`

### SERIES_MAP
- 主担当: ChatGPT
- 役割: シリーズ全体の構造と記事ポジションを定義する
- 最低必須項目:
  - `series_title`
  - `series_id`
  - `series_objective`
  - `article_slots`

### STRATEGIC_HANDOFF_NOTE
- 主担当: ChatGPT
- 役割: 戦略から記事仕様へ渡すべき判断材料を整理する
- 最低必須項目:
  - `target_series_id`
  - `article_spec_must_include`

### ARTICLE_SPEC
- 主担当: ChatGPT
- 役割: 記事仕様の正本
- 最低必須項目:
  - `title_working`
  - `theme`
  - `purpose`
  - `audience`
  - `article_type`
  - `value_goal`

### PROJECT_CONTROL_NOTE
- 主担当: ChatGPT
- 役割: プロジェクト進行上の補足管理情報
- 最低必須項目:
  - `current_priority`
  - `next_recommended_stage`

---

## 3. 骨格・安全性管理系

### ISSUE_MAP
- 主担当: Claude
- 役割: 論点洗い出し
- 最低必須項目:
  - `linked_article_spec_id`
  - `entries`

### OUTLINE_PLAN
- 主担当: Claude
- 役割: 構成案
- 最低必須項目:
  - `outline`
  - `title_candidates`

### RESEARCH_GAP_NOTE
- 主担当: Claude
- 役割: 未調査・不足論点の記録
- 最低必須項目:
  - `open_questions`
  - `missing_points`

### CLAIM_LEDGER
- 主担当: ChatGPT
- 役割: 主張と根拠の対応整理
- 最低必須項目:
  - `claims`
  - `assertability_summary`

### RISK_REGISTER
- 主担当: ChatGPT
- 役割: 誤認・断定・比較表現などの危険箇所整理
- 最低必須項目:
  - `risks`
  - `priority_risks`

### HANDOFF_NOTE
- 主担当: ChatGPT
- 役割: 執筆担当への注意事項引継ぎ
- 最低必須項目:
  - `must_follow_rules`
  - `caution_points`

---

## 4. 差別化・補強系

### INSIGHT_MEMO
- 主担当: Gemini
- 役割: 解釈・意味づけ・切り口追加
- 最低必須項目:
  - `entries`

### DIFFERENTIATION_NOTE
- 主担当: Gemini
- 役割: 読者価値差分の整理
- 最低必須項目:
  - `article_angle`
  - `non_obvious_points`

### EYECATCH_BRIEF
- 主担当: Gemini
- 役割: アイキャッチ設計方針
- 最低必須項目:
  - `article_goal`
  - `core_message`
  - `composition_options`

### CONCLUSION_ENHANCEMENT_NOTE
- 主担当: Gemini
- 役割: 結論補強案
- 最低必須項目:
  - `entries`

---

## 5. 執筆・レビュー系

### DRAFT_ARTICLE
- 主担当: Claude
- 役割: note 公開前の本文初稿
- 最低必須項目:
  - `title_candidates`
  - `draft_body`

### REVISION_LOG
- 主担当: Claude
- 役割: 差し戻し対応履歴
- 最低必須項目:
  - `changes`

### REVIEW_REPORT
- 主担当: ChatGPT
- 役割: 公開前レビュー結果
- 最低必須項目:
  - `severity`
  - `findings`
  - `required_actions`

### PUBLICATION_DECISION
- 主担当: ChatGPT / Human
- 役割: 公開可否判断
- 最低必須項目:
  - `decision`
  - `reason_summary`

---

## 6. 実装メモ

- ここに書いた最低必須項目は MVP validator の出発点である
- 詳細 schema はコードと一緒に段階的に厳格化する
- artifact を追加したら `workflows/` と `prompts/` を必ず見直す
