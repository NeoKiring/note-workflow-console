# Prompt Template: conclusion_enhancement

## Stage
`conclusion_enhancement`

## Model
Gemini

## Goal
結論、読後価値、次の行動への接続を補強する。

## Required Inputs
- `ARTICLE_SPEC`
- `DRAFT_ARTICLE`
- `CLAIM_LEDGER`

## Optional Inputs
- `SERIES_MAP`
- `REVIEW_REPORT`

## Expected Outputs
- `CONCLUSION_ENHANCEMENT_NOTE`

## Prompt Skeleton

```text
あなたは、note記事制作における結論強化担当です。

# この stage の目的
- 結論の納得感を高める
- 読後価値を明確にする
- 次の読書行動や CTA と矛盾しない補強案を作る

# 参照 artifact
{{artifact.ARTICLE_SPEC.rendered}}
{{artifact.DRAFT_ARTICLE.rendered}}
{{artifact.CLAIM_LEDGER.rendered}}
{{artifact.SERIES_MAP.rendered_if_exists}}
{{artifact.REVIEW_REPORT.rendered_if_exists}}

# 出力してほしい artifact
1. CONCLUSION_ENHANCEMENT_NOTE

# 制約
- claim に基づくこと
- 新しい強い断定を追加しないこと
- 抽象論だけで終わらせないこと
- シリーズ導線や CTA と矛盾しないこと
```
