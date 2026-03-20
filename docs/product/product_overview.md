# Product Overview

## 1. プロダクト名

**Note Workflow Console**（仮称）

---

## 2. 一文でいうと何か

Claude 4.6 Opus / ChatGPT 5.4 / Gemini 3.1 Pro を役割分担させた note 記事制作フローを、**Human-in-the-Loop 前提で半自動化する artifact 駆動の GUI プラットフォーム**。

---

## 3. 解決したい問題

現行ワークフローは品質面では成立している一方で、次の判断や整理が人の頭の中に残りやすい。

- 次工程でどのモデルへ何を渡すか
- どの artifact が最新版か
- review 指摘をどこへ戻すべきか
- 何が不足していて、何が揃っているか
- 過去案件から何を再利用できるか

このプロダクトは、こうした**運用上の認知負荷と情報散逸**を下げる。

---

## 4. 本質

このプロダクトの本質は、AI の自動操作ではない。  
本質は、以下をソフトウェアとして明示化することである。

- workflow の現在地
- stage ごとの input / output
- artifact の保存と版管理
- Prompt Package の組み立て
- review 起点の routing
- GitHub で追跡可能な制作資産化

---

## 5. 守るべき原則

### artifact-first
チャット履歴ではなく、`ARTICLE_SPEC` や `DRAFT_ARTICLE` のような成果物を正本とする。

### human-in-the-loop
外部AIの実行・貼り付け・承認・公開判断は人間が行う。

### schema-driven
artifact ごとの最小構造を明文化し、validator で扱える形にする。

### Git-friendly
raw / parsed / normalized / rendered を分けて保存し、差分追跡しやすくする。

### small but extensible
MVP は軽量に始めるが、将来の API 連携や多案件運用を妨げない。

---

## 6. 想定利用シーン

- 新しい note 記事案件を立ち上げる
- 今の stage に必要な input artifact を確認する
- 次工程用の Prompt Package を生成する
- 外部AIの結果を貼り戻す
- review 結果を元に差し戻し先を判断する
- 複数案件を GitHub で追跡する

---

## 7. 主要な成果物

### 戦略・企画系
- `FREE_PAID_POLICY`
- `SERIES_MAP`
- `STRATEGIC_HANDOFF_NOTE`
- `ARTICLE_SPEC`
- `PROJECT_CONTROL_NOTE`

### 骨格・安全性管理系
- `ISSUE_MAP`
- `OUTLINE_PLAN`
- `RESEARCH_GAP_NOTE`
- `CLAIM_LEDGER`
- `RISK_REGISTER`
- `HANDOFF_NOTE`

### 差別化・補強系
- `INSIGHT_MEMO`
- `DIFFERENTIATION_NOTE`
- `EYECATCH_BRIEF`
- `CONCLUSION_ENHANCEMENT_NOTE`

### 執筆・レビュー系
- `DRAFT_ARTICLE`
- `REVISION_LOG`
- `REVIEW_REPORT`
- `PUBLICATION_DECISION`

---

## 8. 成功条件

MVP では、少なくとも次を満たせれば成功とみなす。

1. 1本の記事案件を end-to-end で管理できる
2. 次工程の Prompt Package を生成できる
3. AI 出力を artifact として保存・版管理できる
4. review から差し戻し先を提案できる
5. GitHub 上で制作資産が追跡できる
