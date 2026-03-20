# ISSUE-012: Artifact Persistence Strategy

## Goal
SQLite と file system の責務を明文化し、保存境界を安定させる。

## References
- `docs/architecture/storage_layout.md`
- `基本設計書_v1.0_note_workflow_console.md`

## In Scope
- repository 層の責務整理
- DB に持つ情報とファイルに持つ情報を明文化
- 将来の migration 方針の土台を作る

## Out of Scope
- 本格 ORM 導入
- マイグレーション自動生成

## Acceptance Criteria
- [ ] 保存責務が文書化されている
- [ ] repository 層の境界がコードに反映されている
- [ ] raw / parsed / artifacts / rendered の扱いが一貫している

## Dependencies
- ISSUE-001
- ISSUE-006
- ISSUE-007

## Notes
- 小さめの PR に分割してよい。
- 仕様変更がある場合は docs を先に確認する。
