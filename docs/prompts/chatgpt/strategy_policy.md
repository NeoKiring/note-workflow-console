# Prompt Template: strategy_policy

## Stage
`strategy_policy`

## Model
ChatGPT

## Goal
無料 / 有料方針、シリーズ構造、記事ポジションを定義する。

## Required Inputs
- テーマ群
- 想定読者
- 収益化の目的
- 発信の目的

## Optional Inputs
- 既存記事一覧
- 導線先候補
- 既に有料化している記事
- 既存シリーズ情報

## Expected Outputs
- `FREE_PAID_POLICY`
- `SERIES_MAP`
- `STRATEGIC_HANDOFF_NOTE`

## Prompt Skeleton

```text
あなたは、note運営全体を設計するメディア戦略担当兼PMです。

# この stage の目的
- 無料 / 有料方針を定義する
- シリーズ構造を定義する
- 次工程の ARTICLE_SPEC に引き継ぐ判断材料を整理する

# 案件情報
- case_title: {{case.title}}
- theme_group: {{case.theme_group}}
- audience: {{case.audience}}
- monetization_goal: {{case.monetization_goal}}
- publishing_goal: {{case.publishing_goal}}

# 参考情報
{{artifact.FREE_PAID_POLICY.rendered_if_exists}}
{{artifact.SERIES_MAP.rendered_if_exists}}
{{artifact.RELATED_NOTES.rendered_if_exists}}

# 出力してほしい artifact
1. FREE_PAID_POLICY
2. SERIES_MAP
3. STRATEGIC_HANDOFF_NOTE

# 制約
- 単発最適ではなくシリーズ全体最適で考えること
- 後工程で再利用できる粒度で書くこと
- 推定した箇所は推定と明記すること
```
