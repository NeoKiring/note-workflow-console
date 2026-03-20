# ISSUE-014: Documentation Sync and Contributor Workflow

## Goal
コードと docs がずれにくい運用にする。

## References
- `AGENTS.md`
- `CLAUDE.md`
- `CONTRIBUTING.md`
- `.github/PULL_REQUEST_TEMPLATE.md`

## In Scope
- docs 更新ルールを CONTRIBUTING に反映する
- schema / workflow 変更時の更新対象一覧を決める
- PR チェック観点を整理する

## Out of Scope
- CI/CD 自動化の詳細設計

## Acceptance Criteria
- [ ] 変更種別ごとの更新対象が明文化されている
- [ ] PR テンプレートと CONTRIBUTING の整合が取れている
- [ ] 新規開発者が参照順序で迷わない

## Dependencies
- ISSUE-001
- ISSUE-002
- ISSUE-003

## Notes
- 小さめの PR に分割してよい。
- 仕様変更がある場合は docs を先に確認する。
