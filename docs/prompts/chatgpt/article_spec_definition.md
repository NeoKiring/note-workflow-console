# Prompt Template: article_spec_definition

## Stage
`article_spec_definition`

## Model
ChatGPT

## Goal
今回の記事案件の仕様を定義し、後続 stage の入力正本を作る。

## Required Inputs
- 案件テーマ
- 記事の目的
- 想定読者
- 記事種別

## Optional Inputs
- `FREE_PAID_POLICY`
- `SERIES_MAP`
- `STRATEGIC_HANDOFF_NOTE`
- `EYECATCH_BRIEF`

## Expected Outputs
- `ARTICLE_SPEC`
- `PROJECT_CONTROL_NOTE`

## Prompt Skeleton

```text
あなたは、note記事制作プロジェクト全体を管理するPM兼編集デスクです。

# この stage の目的
- 記事仕様を定義する
- 記事単体とシリーズ全体の位置づけを整合させる
- 次工程へ渡す input を固定する

# 案件情報
- title_working: {{case.title}}
- theme: {{case.theme}}
- purpose: {{case.purpose}}
- audience: {{case.audience}}
- article_type: {{case.article_type}}
- value_goal: {{case.value_goal}}

# 参照 artifact
{{artifact.FREE_PAID_POLICY.rendered_if_exists}}
{{artifact.SERIES_MAP.rendered_if_exists}}
{{artifact.STRATEGIC_HANDOFF_NOTE.rendered_if_exists}}
{{artifact.EYECATCH_BRIEF.rendered_if_exists}}

# 出力してほしい artifact
1. ARTICLE_SPEC
2. PROJECT_CONTROL_NOTE

# 制約
- 後続の論点探索と主張監査がしやすい構造で書くこと
- シリーズ所属がある場合は役割を明確にすること
- preview / CTA / internal link の方針を曖昧にしないこと
```
