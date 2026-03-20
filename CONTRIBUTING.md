# Contributing

## 1. 前提
- `README.md`, `AGENTS.md`, `CLAUDE.md`, `docs/workflows/`, `docs/schemas/` を先に読む。
- このリポジトリは **artifact-first / human-in-the-loop** を守る。
- MVP では外部AIのブラウザ自動操作を実装しない。

## 2. 変更の原則
- domain / parser / validator / routing の責務を分離する。
- raw を上書き編集しない。
- schema 変更時は `docs/schemas/` を更新する。
- workflow 変更時は `docs/workflows/` を更新する。

## 3. 開発フロー
1. Issue を選ぶ
2. 変更範囲を確認する
3. 小さめの PR を作る
4. テストと docs を更新する
5. PR テンプレートに沿って提出する

## 4. 最初の実装順
1. domain schema
2. workflow state machine
3. prompt package generation
4. importer / parser
5. validator
6. routing
7. UI
