# prompts/ README

このディレクトリは、各 stage で Prompt Package を生成する際の**テンプレート原本**を置く場所です。

---

## 1. 目的

- stage ごとの役割を固定する
- 外部AIに渡す入出力契約を安定させる
- Prompt Package 生成の素材をコードと分離する
- 改善時に diff しやすくする

---

## 2. テンプレートの考え方

各テンプレートは、次の5要素を持つ前提で設計する。

1. **Role Context**
2. **Task Definition**
3. **Input Contract**
4. **Output Contract**
5. **Copy Payload Skeleton**

実際の Prompt Package 生成では、ここに案件固有 artifact の rendered 内容を差し込む。

---

## 3. 変数の表記

テンプレート文中のプレースホルダは次の形式を使う。

- `{{case.title}}`
- `{{artifact.ARTICLE_SPEC.rendered}}`
- `{{warnings.missing_inputs}}`
- `{{expected_outputs}}`

MVP 実装では、必ずしもこの表記どおりでなくてよい。  
重要なのは、**どの入力を差し込むかが docs とコードで一致すること**である。

---

## 4. ディレクトリ構成

- `chatgpt/`: 戦略、仕様、監査、レビュー
- `claude/`: 論点探索、初稿執筆
- `gemini/`: 洞察補強、結論強化

---

## 5. 更新ルール

以下の変更時はテンプレート更新候補になる。

- workflow stage の役割変更
- artifact schema 変更
- required input の変更
- severity routing の変更
- 出力 artifact の追加・削除
