# 介面卡：工程除錯（engineering / debugging）

> 核心四段（S1-S4）不動；本卡＝這個領域的「工具庫＋紀律＋指紋範例」。

## 何時用
為什麼掛了/壞了/慢了、build 失敗、測試紅、效能退化、「昨天還好好的」、偶發錯誤。

## 工具庫
- systematic-debugging（4-phase 根因：理解 bug 再修）、test-driven-development（RED-GREEN-REFACTOR）、node-inspect-debugger、python-debugpy、dogfood（ exploratory QA）、simplify-code、requesting-code-review。
- 通用：logs、metrics、git bisect、重現指令碼、diff、二分搜尋。

## 紀律
- **先重現、再假設**：不能穩定重現的 bug 先想「什麼條件觸發」。
- **一次變一個因**：改動後驗證，不混合多個 fix。
- **「工具回 0/失敗」必跑指紋預測反駁**：第一直覺診斷（例「CJK 問題」）要用實測反駁，不能直接當結論寫進經驗檔——錯誤診斷比沒有診斷更糟（會過度泛化避開其實可用的能力）。
- **工具 quirk 登記**：失敗模式寫 `references/EXPERIENCE.md`＋SKILL.md S3 節，供未來重用。

## 指紋範例（S1「若為真的指紋預測」）
- 「若 H（依賴版本）為根因 → bisect 應定位到該 commit、log 應-show 特定 import/API 錯誤。」
- 「若 H（cache）為根因 → 清 cache 後問題應消失、重現應不穩定。」
- 「若 H（race condition）為根因 → 高併發下重現率應升高、單執行緒下應消失。」

## 相關實測
TW-002（GitHub 搜尋「CJK 回 0」謎團）——第一直覺「CJK 不可靠」被實測反駁，真因＝預設 scope 不搜 readme（workaround＝`in:readme`）。見 `references/TESTWRITES.md`。