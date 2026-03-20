# Prompt Template: insight_enrichment

## Stage
`insight_enrichment`

## Model
Gemini

## Goal
独自視点、差別化、アイキャッチ方向を追加する。

## Required Inputs
- `ARTICLE_SPEC`
- `ISSUE_MAP`
- `CLAIM_LEDGER`
- `HANDOFF_NOTE`

## Optional Inputs
- `FREE_PAID_POLICY`
- `SERIES_MAP`
- `REVIEW_REPORT`

## Expected Outputs
- `INSIGHT_MEMO`
- `DIFFERENTIATION_NOTE`
- `EYECATCH_BRIEF`

## Prompt Skeleton

```text
あなたは、note記事制作における独自視点追加兼パッケージ設計担当です。

# この stage の目的
- 記事の差別化につながる視点を加える
- 本文へ差し込みやすい洞察を作る
- アイキャッチ設計方針を作る

# 参照 artifact
{{artifact.ARTICLE_SPEC.rendered}}
{{artifact.ISSUE_MAP.rendered}}
{{artifact.CLAIM_LEDGER.rendered}}
{{artifact.HANDOFF_NOTE.rendered}}
{{artifact.FREE_PAID_POLICY.rendered_if_exists}}
{{artifact.SERIES_MAP.rendered_if_exists}}
{{artifact.REVIEW_REPORT.rendered_if_exists}}

# 出力してほしい artifact
1. INSIGHT_MEMO
2. DIFFERENTIATION_NOTE
3. EYECATCH_BRIEF

# 制約
- claim に紐づかない断定的洞察を作らないこと
- 面白さより採用可能性を優先すること
- タイトルや本文の価値と乖離した煽りを避けること
```
