# ISSUE-002: Domain Models and Schema Baseline

## Goal
artifact-first の中心となる domain model と最小 schema をコード化する。

## References
- `基本設計書_v1.0_note_workflow_console.md`
- `docs/schemas/common_fields.md`
- `docs/schemas/artifact_catalog.md`

## In Scope
- ArtifactType / WorkflowStage / Severity / ModelProvider の列挙を実装する
- ArtifactRecord / ArticleCase / Project / PromptPackage などの中心 model を定義する
- 主要 artifact の最低必須項目 validator を定義する
- schema の説明と実コードの対応表を docs に追記する

## Out of Scope
- UI 実装
- 高度な型変換や parser 最適化

## Acceptance Criteria
- [ ] 主要 enum / model が一貫した命名で定義されている
- [ ] ARTICLE_SPEC / ISSUE_MAP / CLAIM_LEDGER / DRAFT_ARTICLE / REVIEW_REPORT の validator がある
- [ ] tests で最低必須項目の欠落が検知できる

## Dependencies
- ISSUE-001

## Notes
- 小さめの PR に分割してよい。
- 仕様変更がある場合は docs を先に確認する。
