# Routing Rules

## 1. 目的

この文書は、review や不足検知にもとづいて、どの stage / 担当モデル / artifact へ戻すかを定める。  
routing は UI の便宜ではなく、**workflow の中核ルール**として扱う。

---

## 2. 基本 severity

| Severity | 意味 | 基本戻り先 | 主担当 |
|---|---|---|---|
| `A` | 軽微修正 | 現担当の直近成果物修正 | 現担当 |
| `B` | 構成修正 | `drafting` または `issue_discovery` | Claude |
| `C` | 主張・表現安全性修正 | `claim_audit` | ChatGPT |
| `D` | 根拠・事実性修正 | `issue_discovery` と `claim_audit` の再実施 | Claude / ChatGPT |

---

## 3. 具体ルール

### 3.1 severity A
対象:
- 語尾調整
- 文章圧縮
- 一部見出し修正
- CTA の位置調整
- アイキャッチ文言微修正

戻り方:
- 現担当 stage のまま再提出
- version を上げる
- `REVISION_LOG` または同等記録を残す

### 3.2 severity B
対象:
- 構成が読みにくい
- 章立ての順序が悪い
- 導入と結論の対応が弱い
- 無料 / 有料境界が不自然
- シリーズ内ポジションと構成がズレる

戻り方:
- 原則 `drafting`
- 骨格レベルに問題がある場合は `issue_discovery`
- `OUTLINE_PLAN` の再設計有無を明記する

### 3.3 severity C
対象:
- 危険な断定
- 主張と根拠のズレ
- 比較表現の危うさ
- 読者誤認リスク
- claim_id に紐づかない強い主張

戻り方:
- `claim_audit`
- `CLAIM_LEDGER`, `RISK_REGISTER`, `HANDOFF_NOTE` を更新
- 執筆側はその更新を input に再執筆する

### 3.4 severity D
対象:
- 根拠不足
- 事実性の担保不足
- 重要論点の未調査
- 参照範囲の不足
- 重要な比較軸の欠落

戻り方:
- `issue_discovery` で論点 / 調査骨格を見直す
- 続いて `claim_audit` を再実施する
- 必要なら `RESEARCH_GAP_NOTE` を更新する

---

## 4. optional routing

### 結論だけ弱い
- `conclusion_enhancement` へ分岐可能
- ただし根拠不足は `D` として扱い、結論強化だけでごまかさない

### アイキャッチと本文の温度差
- `insight_enrichment` へ戻す
- ただし本文自体の構成問題なら `B` を優先する

### 記事仕様の前提ズレ
- `article_spec_definition` へ戻す
- pricing や target reader の定義が崩れている場合に適用する

---

## 5. routing 決定時に見るべき項目

- severity
- 指摘対象 artifact
- 指摘対象 section / claim / insight の ID
- 修正対象が表現か、構造か、根拠か
- 既存 input artifact のどこを更新すべきか
- 現在の最新版との整合性

---

## 6. 実装ルール

- routing は散在した if 文で実装しない
- `routing/` にルールテーブルまたは専用判定器を置く
- UI は routing 結果を表示するだけに留める
- docs 更新なしで severity 定義を変えない

---

## 7. 最低限の出力項目

routing decision は最低限、次を含むこと。

- `decision_id`
- `source_review_report_id`
- `severity`
- `return_to_stage`
- `target_model`
- `target_artifacts`
- `reason_summary`
- `required_actions`
- `warnings`
