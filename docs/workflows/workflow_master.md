# Workflow Master

## 1. 目的

この文書は、Note Workflow Console が前提とする**標準 workflow の正本**である。  
現行の【改善2】フローを、システム上の stage と input / output に落としたものを定義する。

---

## 2. 担当モデル

| モデル | 主担当 | 代表 artifact |
|---|---|---|
| ChatGPT | 媒体戦略、記事仕様、主張監査、公開前レビュー | `FREE_PAID_POLICY`, `SERIES_MAP`, `ARTICLE_SPEC`, `CLAIM_LEDGER`, `RISK_REGISTER`, `REVIEW_REPORT`, `PUBLICATION_DECISION` |
| Claude | 論点探索、構成設計、初稿執筆 | `ISSUE_MAP`, `OUTLINE_PLAN`, `RESEARCH_GAP_NOTE`, `DRAFT_ARTICLE`, `REVISION_LOG` |
| Gemini | 独自視点、差別化、アイキャッチ、結論強化 | `INSIGHT_MEMO`, `DIFFERENTIATION_NOTE`, `EYECATCH_BRIEF`, `CONCLUSION_ENHANCEMENT_NOTE` |

---

## 3. 標準 stage 一覧

1. `strategy_policy`
2. `article_spec_definition`
3. `issue_discovery`
4. `claim_audit`
5. `insight_enrichment`
6. `drafting`
7. `pre_publish_review`
8. `conclusion_enhancement`
9. `publish_ready`

---

## 4. stage の意味

### 4.1 strategy_policy
**担当:** ChatGPT  
**目的:** 無料 / 有料方針、シリーズ位置づけ、記事の媒体内役割を固める。

主出力:
- `FREE_PAID_POLICY`
- `SERIES_MAP`
- `STRATEGIC_HANDOFF_NOTE`

### 4.2 article_spec_definition
**担当:** ChatGPT  
**目的:** 今回の記事案件の仕様を定義し、後続工程の input を固定する。

主出力:
- `ARTICLE_SPEC`
- `PROJECT_CONTROL_NOTE`

### 4.3 issue_discovery
**担当:** Claude  
**目的:** 論点を広く探索し、記事の骨格を作る。

主出力:
- `ISSUE_MAP`
- `OUTLINE_PLAN`
- `RESEARCH_GAP_NOTE`

### 4.4 claim_audit
**担当:** ChatGPT  
**目的:** 主張・根拠・危険箇所を整理し、執筆安全性を高める。

主出力:
- `CLAIM_LEDGER`
- `RISK_REGISTER`
- `HANDOFF_NOTE`

### 4.5 insight_enrichment
**担当:** Gemini  
**目的:** 独自視点、差別化、意味づけ、アイキャッチ方向を追加する。

主出力:
- `INSIGHT_MEMO`
- `DIFFERENTIATION_NOTE`
- `EYECATCH_BRIEF`

### 4.6 drafting
**担当:** Claude  
**目的:** 既存 artifact を統合して初稿を作る。

主出力:
- `DRAFT_ARTICLE`
- `REVISION_LOG`

### 4.7 pre_publish_review
**担当:** ChatGPT  
**目的:** 公開前に危険箇所、構成、読者価値、主張安全性を確認する。

主出力:
- `REVIEW_REPORT`
- `PUBLICATION_DECISION`

### 4.8 conclusion_enhancement
**担当:** Gemini  
**目的:** 必要に応じて結論・示唆・読後価値を補強する。

主出力:
- `CONCLUSION_ENHANCEMENT_NOTE`

### 4.9 publish_ready
**担当:** 人間  
**目的:** 公開可否を最終判断し、export を束ねる。

---

## 5. 標準フロー

```text
strategy_policy
  -> article_spec_definition
  -> issue_discovery
  -> claim_audit
  -> insight_enrichment
  -> drafting
  -> pre_publish_review
  -> conclusion_enhancement (optional)
  -> publish_ready
```

---

## 6. Human-in-the-Loop 前提

すべての stage で、以下は人間が行う。

- Prompt Package のコピー
- 外部AIへの貼り付け
- 結果の貼り戻し
- 必要に応じた補正
- 差し戻しの最終判断
- 公開判断

---

## 7. 逸脱時の扱い

- stage を飛ばす場合は理由を記録する
- optional な artifact を省略する場合も記録する
- workflow 変更時は `routing_rules.md` と `stage_matrix.md` も更新する
