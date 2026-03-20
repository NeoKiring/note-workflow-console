# ISSUE-007: Artifact Validator

## Goal
artifact ごとの最低必須項目と stage 遷移前提を検証する。

## References
- `docs/schemas/artifact_catalog.md`
- `docs/workflows/stage_matrix.md`

## In Scope
- artifact payload validator を拡張する
- stage 遷移時の必須 input validator を実装する
- 不足や不整合を UI へ返しやすい構造にする

## Out of Scope
- 高度な真偽判定
- 引用整合性の自動検証

## Acceptance Criteria
- [ ] 主要 artifact の欠落フィールドが検知できる
- [ ] 必須 input 不足時に遷移不可を判定できる
- [ ] テストで複数パターンを検証している

## Dependencies
- ISSUE-002
- ISSUE-003
- ISSUE-006

## Notes
- 小さめの PR に分割してよい。
- 仕様変更がある場合は docs を先に確認する。
