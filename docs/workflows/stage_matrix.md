# Stage Matrix

## 1. 目的

この文書は、各 stage の input / output / 完了条件 / 次工程候補を一覧化したものである。  
Prompt Package 生成と validator の参照元になる。

---

## 2. stage matrix

| Stage | 主担当 | 必須 input | 任意 input | 主要 output | 完了条件 | 次工程 |
|---|---|---|---|---|---|---|
| `strategy_policy` | ChatGPT | テーマ群、読者層、収益化目的 | 既存記事、導線先 | `FREE_PAID_POLICY`, `SERIES_MAP`, `STRATEGIC_HANDOFF_NOTE` | 3 artifact が保存済み | `article_spec_definition` |
| `article_spec_definition` | ChatGPT | テーマ、目的、読者、記事種別 | `FREE_PAID_POLICY`, `SERIES_MAP`, `EYECATCH_BRIEF` | `ARTICLE_SPEC`, `PROJECT_CONTROL_NOTE` | `ARTICLE_SPEC` 保存済み | `issue_discovery` |
| `issue_discovery` | Claude | `ARTICLE_SPEC` | `PROJECT_CONTROL_NOTE`, `FREE_PAID_POLICY`, `SERIES_MAP` | `ISSUE_MAP`, `OUTLINE_PLAN`, `RESEARCH_GAP_NOTE` | `ISSUE_MAP` と `OUTLINE_PLAN` 保存済み | `claim_audit` |
| `claim_audit` | ChatGPT | `ARTICLE_SPEC`, `ISSUE_MAP`, `OUTLINE_PLAN` | `RESEARCH_GAP_NOTE` | `CLAIM_LEDGER`, `RISK_REGISTER`, `HANDOFF_NOTE` | `CLAIM_LEDGER` 保存済み | `insight_enrichment` または `drafting` |
| `insight_enrichment` | Gemini | `ARTICLE_SPEC`, `ISSUE_MAP`, `CLAIM_LEDGER`, `HANDOFF_NOTE` | `FREE_PAID_POLICY`, `SERIES_MAP`, `REVIEW_REPORT` | `INSIGHT_MEMO`, `DIFFERENTIATION_NOTE`, `EYECATCH_BRIEF` | いずれか1つ以上の補強 artifact 保存済み | `drafting` |
| `drafting` | Claude | `ARTICLE_SPEC`, `ISSUE_MAP`, `OUTLINE_PLAN`, `CLAIM_LEDGER`, `HANDOFF_NOTE` | `INSIGHT_MEMO`, `DIFFERENTIATION_NOTE`, `FREE_PAID_POLICY`, `SERIES_MAP`, `EYECATCH_BRIEF`, `REVIEW_REPORT` | `DRAFT_ARTICLE`, `REVISION_LOG` | `DRAFT_ARTICLE` 保存済み | `pre_publish_review` |
| `pre_publish_review` | ChatGPT | `ARTICLE_SPEC`, `DRAFT_ARTICLE`, `CLAIM_LEDGER` | `SERIES_MAP`, `EYECATCH_BRIEF`, `CONCLUSION_ENHANCEMENT_NOTE` | `REVIEW_REPORT`, `PUBLICATION_DECISION` | `REVIEW_REPORT` 保存済み | `drafting`, `issue_discovery`, `claim_audit`, `conclusion_enhancement`, `publish_ready` |
| `conclusion_enhancement` | Gemini | `ARTICLE_SPEC`, `DRAFT_ARTICLE`, `CLAIM_LEDGER` | `SERIES_MAP`, `REVIEW_REPORT` | `CONCLUSION_ENHANCEMENT_NOTE` | 補強案保存済み | `pre_publish_review` または `publish_ready` |
| `publish_ready` | Human | `PUBLICATION_DECISION` | export 候補群 | export 一式 | 公開可否が明示 | - |

---

## 3. 実装上の使い道

- Prompt Package 生成時の input 解決
- UI の不足警告表示
- stage 遷移時の validator
- 案件詳細画面の next step 提示

---

## 4. 注意事項

- optional input が不足していても Prompt Package 生成は可能
- 必須 input が不足している場合は、生成はできても stage 遷移は不可とする設計を推奨
- `insight_enrichment` は案件特性に応じて部分省略可能だが、省略理由は記録する
