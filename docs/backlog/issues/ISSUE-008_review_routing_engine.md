# ISSUE-008: Review Routing Engine

## Goal
REVIEW_REPORT の severity から戻り先 stage を一元決定する。

## References
- `README.md`
- `docs/workflows/routing_rules.md`
- `AGENTS.md`
- `CLAUDE.md`

## In Scope
- severity A/B/C/D の既定ルールをコード化する
- routing decision を返す service / module を実装する
- ルールの docs と実コードの差異をなくす

## Out of Scope
- レビュー本文の自動修正
- 人間承認のスキップ

## Acceptance Criteria
- [ ] severity ごとに戻り先が決まる
- [ ] tests で A/B/C/D を検証する
- [ ] routing rule が UI 以外の単一モジュールに集約されている

## Dependencies
- ISSUE-002
- ISSUE-003
- ISSUE-007

## Notes
- 小さめの PR に分割してよい。
- 仕様変更がある場合は docs を先に確認する。
