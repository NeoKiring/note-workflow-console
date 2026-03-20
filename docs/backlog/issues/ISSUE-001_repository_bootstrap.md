# ISSUE-001: Repository Bootstrap and Developer Tooling

## Goal
Python プロジェクトとして起動・テスト・lint ができる最初の土台を整える。

## References
- `README.md`
- `AGENTS.md`
- `CLAUDE.md`
- `docs/architecture/system_overview.md`

## In Scope
- pyproject.toml / Makefile / .env.example / .gitignore を整備する
- app/, tests/, content/, .github/, docs/ が期待どおり存在する状態にする
- FastAPI の最小起動エントリを置く
- 最低限の unit / integration test が実行できる状態にする

## Out of Scope
- ビジネスロジックの詳細実装
- 本格的な UI 作り込み
- DB マイグレーション詳細設計

## Acceptance Criteria
- [ ] `uvicorn app.main:app --reload` で起動できる
- [ ] `pytest` が通る
- [ ] `ruff check app tests` が通る
- [ ] サンプル case を 1 件読み込める

## Dependencies
- none

## Notes
- 小さめの PR に分割してよい。
- 仕様変更がある場合は docs を先に確認する。
