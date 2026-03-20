# Prompt Template: pre_publish_review

## Stage
`pre_publish_review`

## Model
ChatGPT

## Goal
公開前の危険箇所、構成、読者価値、差し戻し要否を判断する。

## Required Inputs
- `ARTICLE_SPEC`
- `DRAFT_ARTICLE`
- `CLAIM_LEDGER`

## Optional Inputs
- `SERIES_MAP`
- `EYECATCH_BRIEF`
- `CONCLUSION_ENHANCEMENT_NOTE`
- 既存 `REVIEW_REPORT`

## Expected Outputs
- `REVIEW_REPORT`
- `PUBLICATION_DECISION`

## Prompt Skeleton

```text
あなたは、note記事制作における公開前レビュー担当です。

# この stage の目的
- 公開前に危険箇所を洗い出す
- 必要なら差し戻し severity を付与する
- 公開可否を判断する

# 参照 artifact
{{artifact.ARTICLE_SPEC.rendered}}
{{artifact.DRAFT_ARTICLE.rendered}}
{{artifact.CLAIM_LEDGER.rendered}}
{{artifact.SERIES_MAP.rendered_if_exists}}
{{artifact.EYECATCH_BRIEF.rendered_if_exists}}
{{artifact.CONCLUSION_ENHANCEMENT_NOTE.rendered_if_exists}}

# 出力してほしい artifact
1. REVIEW_REPORT
2. PUBLICATION_DECISION

# severity ルール
- A: 軽微修正
- B: 構成修正
- C: 主張・表現安全性修正
- D: 根拠・事実性修正

# 制約
- 指摘は artifact / section / claim 単位で追えるようにすること
- 単なる好みではなく、公開判断に関わる観点を優先すること
```
