# ISSUE-005: Prompt Package Generator

## Goal
現在 stage に必要な input を集めて、外部AIへ貼る prompt package を生成する。

## References
- `docs/prompts/README.md`
- `docs/workflows/stage_matrix.md`
- `docs/prompts/chatgpt/*.md`
- `docs/prompts/claude/*.md`
- `docs/prompts/gemini/*.md`

## In Scope
- current_stage から target_model を解決する
- required / optional artifact を収集する
- 不足 required artifact を明示する
- Prompt Package markdown を生成する

## Out of Scope
- Clipboard 連携
- ブラウザ自動操作

## Acceptance Criteria
- [ ] stage ごとに Prompt Package が生成できる
- [ ] 不足 required artifact が明示される
- [ ] included artifact id 一覧が取得できる

## Dependencies
- ISSUE-002
- ISSUE-003
- ISSUE-004

## Notes
- 小さめの PR に分割してよい。
- 仕様変更がある場合は docs を先に確認する。
