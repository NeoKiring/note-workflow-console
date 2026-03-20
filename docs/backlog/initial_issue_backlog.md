# Initial Issue Backlog

## 1. 目的
この文書は、Note Workflow Console の **実装開始直後に着手する初期バックログ** をまとめたものである。  
設計書は既に揃っているため、ここでは **何から順に PR を切ると破綻しにくいか** を固定する。

---

## 2. 優先順位の原則

1. domain / schema を先に固定する
2. workflow / routing を次に固定する
3. prompt package / importer をその後に実装する
4. UI はコアロジックが固まってから厚くする
5. docs と tests をコード変更と同時に追従させる

---

## 3. マイルストーン

### M1. Foundation
- ISSUE-001 Repository Bootstrap
- ISSUE-002 Domain Models and Schema Baseline
- ISSUE-003 Stage Definitions and Workflow State Machine
- ISSUE-004 Sample Data and Test Harness

### M2. Core Orchestration
- ISSUE-005 Prompt Package Generator
- ISSUE-006 Raw Output Importer and Markdown Parser
- ISSUE-007 Artifact Validator
- ISSUE-008 Review Routing Engine

### M3. First Usable UI
- ISSUE-009 Project / Case Dashboard
- ISSUE-010 Prompt Package Screen and Copy Flow
- ISSUE-011 Import / Review Screen

### M4. Hardening
- ISSUE-012 Artifact Persistence Strategy
- ISSUE-013 Diff and Revision Visibility
- ISSUE-014 Documentation Sync and Contribution Workflow

---

## 4. 着手順

最初の 4 Issue は順番を変えない。  
`ISSUE-002` と `ISSUE-003` が曖昧なまま UI へ入らない。

推奨順:
`001 -> 002 -> 003 -> 004 -> 005 -> 006 -> 007 -> 008 -> 009 -> 010 -> 011 -> 012 -> 013 -> 014`

---

## 5. Definition of Ready

各 Issue は、最低限以下を満たしてから着手する。

- 参照すべき docs が明記されている
- 変更対象のモジュールが明記されている
- スコープ外が書かれている
- 受け入れ条件がある

---

## 6. Definition of Done

- 変更コードが追加されている
- 対応する tests が追加または更新されている
- docs 更新が必要な場合、同 PR で更新されている
- PR テンプレートの影響範囲が埋まっている
