# schemas/ README

このディレクトリは、Note Workflow Console が扱う artifact の**共通定義とカタログ**をまとめる場所です。

---

## 1. 目的

- artifact 名称のゆれを防ぐ
- validator の前提を固定する
- Prompt Package 生成時の input / output 契約を明文化する
- 実装コードとドキュメントの対応を取りやすくする

---

## 2. 運用方針

- `common_fields.md` はすべての artifact に共通する最小項目を定義する
- `artifact_catalog.md` は各 artifact の役割・主担当・最低必須項目を定義する
- 実装コードでは `app/domain/` と `app/validators/` に対応させる
- schema 変更時は `docs/workflows/` と prompt テンプレートへの影響も確認する

---

## 3. 初期方針

MVP では、**全文を完全構造化すること**よりも、**最小必須項目 + 本文保持**を優先する。  
つまり、細部の全フィールドを厳格に必須にするより、運用で壊れない最小契約を重視する。

---

## 4. 変更時のチェックリスト

- artifact_type は一意か
- version をどう上げるか決まっているか
- linked_* 系フィールドの整合は取れるか
- rendered 出力に必要な本文保持があるか
- Prompt Package がこの schema を前提に破綻しないか


## Schema-to-Code Baseline

ISSUE-002 では、MVP で最初に固定する schema とコードの対応を以下に定義する。

| Doc concept | Code | Notes |
|---|---|---|
| Common artifact fields | `app.domain.models.ArtifactRecord` | `artifact_id`, `artifact_type`, `version`, `status` を必須とし、`case_id`, `project_id`, `summary`, `body`, timestamp 群を保持する。 |
| Workflow stage / provider / severity catalogs | `app.domain.enums` | `ArtifactType`, `WorkflowStage`, `ModelProvider`, `Severity` を `StrEnum` で固定する。 |
| Core workflow containers | `app.domain.models.ArticleCase`, `Project`, `PromptPackage`, `ReviewDecision` | case/project/prompt/review の中心 model を Pydantic で表現する。 |
| Required payload schemas | `app.domain.artifact_schemas` | `ARTICLE_SPEC`, `ISSUE_MAP`, `OUTLINE_PLAN`, `CLAIM_LEDGER`, `DRAFT_ARTICLE`, `REVIEW_REPORT` の最小 payload schema を定義する。 |
| Required-field validation | `app.validators.artifact_validator` | 欠落検知と schema 形状検証を分離し、MVP validator の出発点にする。 |

### MVP implementation notes

- `ArtifactRecord.version` はコード上では整数 revision とし、将来ファイル名へ出力するときに `v1`, `v2` のような表記へ整形できる前提とする。
- `ArtifactRecord.status` は docs の自由記述例より狭い `draft/reviewed/approved/archived` に限定し、差分追跡しやすい列挙として扱う。
