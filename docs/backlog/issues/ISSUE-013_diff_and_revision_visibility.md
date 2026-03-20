# ISSUE-013: Diff and Revision Visibility

## Goal
REVISION_LOG と artifact 版差分を追いやすくする。

## References
- `README.md`
- `docs/workflows/workflow_master.md`
- `docs/schemas/artifact_catalog.md`

## In Scope
- artifact version の差分表示方針を決める
- REVISION_LOG の表示方法を整理する
- UI か docs のどちらを正本にするか明確にする

## Out of Scope
- 高度な rich diff editor
- 外部 SaaS 連携

## Acceptance Criteria
- [ ] artifact version の見比べ方法が決まっている
- [ ] REVISION_LOG を案件詳細からたどれる
- [ ] docs に差分ポリシーが追記されている

## Dependencies
- ISSUE-009
- ISSUE-011
- ISSUE-012

## Notes
- 小さめの PR に分割してよい。
- 仕様変更がある場合は docs を先に確認する。
