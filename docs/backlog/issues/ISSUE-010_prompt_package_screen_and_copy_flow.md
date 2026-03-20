# ISSUE-010: Prompt Package Screen and Copy Flow

## Goal
次工程へ渡す prompt package を GUI から確認できるようにする。

## References
- `docs/prompts/README.md`
- `docs/workflows/stage_matrix.md`

## In Scope
- Prompt Package 表示画面を作る
- 含まれる artifact / 不足 artifact を表示する
- コピーしやすい Markdown 表示を整える

## Out of Scope
- 外部AIサイト連携
- 自動貼り付け

## Acceptance Criteria
- [ ] current_stage の Prompt Package が表示される
- [ ] 不足 required artifact が見える
- [ ] 開発者がそのままコピペ運用できる

## Dependencies
- ISSUE-005
- ISSUE-009

## Notes
- 小さめの PR に分割してよい。
- 仕様変更がある場合は docs を先に確認する。
