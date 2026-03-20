# ISSUE-006: Raw Output Importer and Markdown Parser

## Goal
外部AIから貼り戻した raw text を保存し、最低限の section parsing を行う。

## References
- `README.md`
- `基本設計書_v1.0_note_workflow_console.md`
- `docs/schemas/artifact_catalog.md`

## In Scope
- raw ディレクトリへ原文を保存する
- Markdown section parser を実装する
- parsed 中間表現を返せるようにする
- 将来の artifact-specific parser へ拡張しやすいインターフェースにする

## Out of Scope
- 完全自動 artifact 抽出
- 高度な自然言語解析

## Acceptance Criteria
- [ ] raw 保存 API/Service がある
- [ ] 見出しベースの簡易 parser がある
- [ ] fixture を使った parser test がある

## Dependencies
- ISSUE-001
- ISSUE-004
- ISSUE-005

## Notes
- 小さめの PR に分割してよい。
- 仕様変更がある場合は docs を先に確認する。
