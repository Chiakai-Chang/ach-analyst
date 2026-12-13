# 介面卡：研究／學習（research）

> 核心四段（S1-S4）不動；本卡＝這個領域的「工具庫＋紀律＋指紋範例」。

## 何時用
對一個觀察找競合解釋、文獻/模型行為提問、「為什麼這個方法有效/無效」、比較多個假說、新領域上手。

## 工具庫
- arxiv（檢索/讀論文）、web_search/web_extract、llm-wiki（互連 markdown KB）、doc-to-skill（蒸餾長內容）、huggingface-hub、reference-library（外部能力目錄）、external-source-onboarding（外部 repo 納編 5 步）。
- 評測：evaluating-llms-harness、weights-and-biases。

## 紀律
- **競合解釋至少兩個**：單一解釋＝錨定；強制產第二、第三個。
- **區分事實與推測**：每個 claim 標來源（論文/實測/推測）；建立性結論綁 source lock（固定 commit，上游更新需重查）。
- **失敗模式登記**：重現條件、無效假設寫進 EXPERIENCE.md。
- **升格閘門**：一次成功≠通用；不同情境重複有效才升預設方法。

## 指紋範例（S1「若為真的指紋預測」）
- 「若 H（機制 X）為真 → 論文 Y 的 ablation 應顯示 Z、重現應follow相同條件。」
- 「若 H（data artifact）為真 → 移除該資料後結果應改變、控制組應無此效應。」
- 「若 H（prompt 敏感）為真 → 改寫輸入不應改變輸出、換模型應改變。」

## 相關實測
（通用；待補研究域 testwrite。）