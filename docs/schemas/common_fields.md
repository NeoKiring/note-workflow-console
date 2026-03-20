# Common Artifact Fields

## 1. 共通フィールドの目的

すべての artifact に共通して持たせる最低限の項目を定義する。  
MVP では、以下を最小共通契約とする。

---

## 2. 最小共通フィールド

| フィールド | 必須 | 説明 |
|---|---|---|
| `artifact_type` | 必須 | artifact の種類。例: `ARTICLE_SPEC` |
| `artifact_id` | 必須 | 人間が追える識別子。例: `AS-001` |
| `version` | 必須 | 版。例: `v1.0` |
| `status` | 必須 | 現在状態。例: `active`, `ready_for_review` |
| `case_id` | 推奨 | 案件識別子 |
| `project_id` | 推奨 | プロジェクト識別子 |
| `created_at` | 推奨 | 作成日時 |
| `updated_at` | 推奨 | 更新日時 |
| `source_model` | 推奨 | 主生成元。例: `chatgpt`, `claude`, `gemini`, `human` |
| `source_stage` | 推奨 | 生成元 stage |
| `linked_artifact_ids` | 推奨 | 参照した主要 artifact 群 |
| `summary` | 推奨 | 一覧表示向け要約 |
| `body` または本文相当 | 推奨 | 人間が読むための内容保持 |

---

## 3. 運用ルール

### `artifact_type`
ドキュメント側とコード側で完全一致させる。

### `artifact_id`
人間が差し戻しや会話で参照しやすい形にする。  
ID の体系は artifact ごとにプレフィックスを分けてよい。

### `version`
上書きではなく追加保存を前提とする。  
破壊的更新時は version を上げる。

### `status`
自由記述にしすぎず、artifact ごとに主要状態を定義する。

### `linked_artifact_ids`
厳密な完全列挙でなくてもよいが、主に参照した正本は記録する。

---

## 4. YAML 例

```yaml
artifact_type: ARTICLE_SPEC
artifact_id: AS-001
version: v2.0
status: approved_for_research
case_id: case-20260319-001
project_id: ai-note-workflow
source_model: chatgpt
source_stage: article_spec_definition
linked_artifact_ids:
  - FPP-001
  - SM-001
summary: AIコーディング比較記事の仕様書
body: |
  ここに本文または構造化本文を保持する
```

---

## 5. 実装上の注意

- 共通フィールドがあるからといって、artifact ごとの専門項目を曖昧にしない
- raw と artifact を混同しない
- validator は「共通項目」と「artifact 個別項目」を分けて確認する
