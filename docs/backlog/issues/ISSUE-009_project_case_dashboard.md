# ISSUE-009: Project / Case Dashboard UI

## Goal
案件一覧と案件詳細で workflow 現在地を見えるようにする。

## References
- `README.md`
- `基本設計書_v1.0_note_workflow_console.md`
- `docs/workflows/stage_matrix.md`

## In Scope
- project list / case detail の画面を実装する
- current_stage と保有 artifact 一覧を表示する
- 不足 required artifact を表示する

## Out of Scope
- 高度なデザイン調整
- 複雑な JS フレームワーク導入

## Acceptance Criteria
- [ ] 案件一覧が表示できる
- [ ] 案件詳細で stage と artifact が見える
- [ ] 不足 input が視覚的に分かる

## Dependencies
- ISSUE-001
- ISSUE-003
- ISSUE-004
- ISSUE-005
- ISSUE-007

## Notes
- 小さめの PR に分割してよい。
- 仕様変更がある場合は docs を先に確認する。
