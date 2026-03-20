# ISSUE-011: Import / Review Screen

## Goal
外部AIの結果貼り戻しと review の戻り先提案を GUI 上で扱えるようにする。

## References
- `基本設計書_v1.0_note_workflow_console.md`
- `docs/workflows/routing_rules.md`

## In Scope
- raw paste form を作る
- parser 結果の確認画面を作る
- review severity に応じた戻り先提案を表示する

## Out of Scope
- 完全自動保存
- 複数人同時編集

## Acceptance Criteria
- [ ] raw text を保存できる
- [ ] 簡易 parser 結果を確認できる
- [ ] severity による戻り先提案が表示される

## Dependencies
- ISSUE-006
- ISSUE-007
- ISSUE-008
- ISSUE-009

## Notes
- 小さめの PR に分割してよい。
- 仕様変更がある場合は docs を先に確認する。
