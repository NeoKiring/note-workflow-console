# ISSUE-003: Stage Definitions and Workflow State Machine

## Goal
stage 遷移の正本をコードへ落とし、入力不足の判定を可能にする。

## References
- `docs/workflows/workflow_master.md`
- `docs/workflows/stage_matrix.md`
- `docs/workflows/routing_rules.md`

## In Scope
- StageDefinition の構造を定義する
- 標準 stage 一覧をコードへマッピングする
- 必須 input 不足の判定ロジックを実装する
- optional stage の扱いを明示する

## Out of Scope
- レビュー差し戻しの UI 表示
- 複数 workflow バリアントの導入

## Acceptance Criteria
- [ ] すべての標準 stage がコード上で定義されている
- [ ] 各 stage の required / optional / outputs が取得できる
- [ ] 不足 input を tests で検知できる

## Dependencies
- ISSUE-001
- ISSUE-002

## Notes
- 小さめの PR に分割してよい。
- 仕様変更がある場合は docs を先に確認する。
