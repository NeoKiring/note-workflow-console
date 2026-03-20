# ISSUE-004: Sample Data and Test Harness

## Goal
開発を止めないための fixture とサンプル案件を整備する。

## References
- `README.md`
- `docs/workflows/stage_matrix.md`
- `docs/schemas/artifact_catalog.md`

## In Scope
- content/projects/ に sample project / case を配置する
- tests/fixtures/ に raw markdown fixture を配置する
- 初期 parser / validator / routing が参照できる data を揃える

## Out of Scope
- 本番記事データの投入
- 大規模データセット化

## Acceptance Criteria
- [ ] sample project が repository 経由で読める
- [ ] fixture を使った unit test が少なくとも 1 本ある
- [ ] 開発者が構造を理解できる README が fixtures にある

## Dependencies
- ISSUE-001
- ISSUE-002
- ISSUE-003

## Notes
- 小さめの PR に分割してよい。
- 仕様変更がある場合は docs を先に確認する。
