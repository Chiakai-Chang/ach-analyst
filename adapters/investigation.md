# 介面卡：偵查（investigation / OSINT）

> 核心四段（S1-S4）不動；本卡＝這個領域的「工具庫＋紀律＋指紋範例」。

## 何時用
案情研判、歸因（誰做的）、因果推測（為什麼發生）、真偽＋源頭追查、帳號關聯追查、介選/賭盤/賄選查察、境外勢力追查。

## 工具庫（見 osint-methods / reference-library）
> 工具名以 Hermes 為例；非 Hermes 環境以等價能力替代（瀏覽器自動化／CLI 搜尋／web fetch 等），見 `PORTING.md`。
- 瀏覽器/平臺：camofox-browser（web search＋OSINT 登入）、telegram-web-osint（tg 群組）、facebook-gql-scraper、xurl（X/Twitter raw search）。
- 來源追查：openosint（email/username/DNS/IP）、coldtrail（username 帳號關聯追查）、wayback CDX／x-deletion-reconstruction（刪文重建）、dead-url-forensics、analyzing-email-headers。
- 方法論：osint-methods（recon 7 向量、pivot 8 鏈、dork 庫、工具 registry）、hypothesis-driven-patrol（選舉域下屬：詞表＋呈報 gate）、external-source-onboarding（外部 repo/API 納編）。

## 紀律（委託者裁示）
- **不主動接觸偵查對象**：不 DM、不加好友、不留言；只被動觀察。需「加朋友看內容」類動作一律列建議由委託人裁核。
- **覆蓋限定式宣稱**：蒐集/比對類要捲到收平（全量覆蓋）才可宣稱完成；部分覆蓋不得自行宣稱「完成」，時間緊急先問委託人是否接受。
- **證據紀律（v2）**：社群用完整 permalink、逐則貼文檢附原始來源＋截圖＋逐字全文。
- **正體中文**；內部代號（證據編號、優先順序等）換成可理解摘要稱呼。
- 需委託人本人出手的事只列建議不列待辦。
- **案件工作目錄慣例**：案件級 ACH 的 CSV＋報告＋截圖存證放於該案件工作目錄的 `ach/` 子目錄（由使用者指定位置），與覆蓋帳本同處；交付報告用 `templates/report.md`。

## 指紋範例（S1「若為真的指紋預測」）
- 「若 H（某帳號＝某人）為真 → 跨平臺應出現相同大頭貼/ID/註冊時間/發文節奏/語言習慣。」
- 「若 H（賄選）為真 → 應有可追溯轉帳/存款紀錄＋時間群聚＋特定地域集中。」
- 「若 H（介選）為真 → 帳號註冊時間應集中在事件前、內容題材應異常一致。」

## 相關實測
TW-001（上游清空合規波事件）——見 `references/TESTWRITES.md`。