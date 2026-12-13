---
name: ach-analyst
description: "Use for causal, root-cause, attribution, fact-check, or forecasting questions (因果/根因/歸因/真偽/預測/案情研判): evaluates competing hypotheses via disconfirmation scoring (Heuer ACH), diagnostic evidence matrix, and exhaustive verification."
version: 1.3.0
author: Chiakai-Chang
license: MIT
compatibility: "Pure Markdown + Python 3 stdlib (zero external dependencies)"
allowed-tools: [read_file, python3, sub-agent delegation]
metadata:
  hermes:
    tags: [analysis, ach, hypothesis, causal-chain, root-cause, fact-check, prediction]
    related_skills: [mece-autopilot, hypothesis-driven-patrol, osint-methods, systematic-debugging]
---

# ACH Analyst（競合假設 × 因果鏈 × 窮盡查證）

> 通用「不確定性收斂」協定：任何「為什麼／怎麼回事／誰做的／是真是假／會怎樣」的問題，用競合假設＋鑑別性計分＋窮盡查證＋因果敘事收斂。**偵查只是其中一個領域介面卡（profile），不是本體。**
> 設計決策與數學模型見 `references/DESIGN.md`。

## When to Use（何時用／不用）
- **用**：因果問題（為什麼 X）、根因分析（怎麼回事）、歸因（誰做的）、真偽查證（訊息是真的嗎）、預測（會怎樣）、案情研判、除錯、研究假設、生活判斷。
- **不用**：純執行搬磚；答案單一且明顯；有真實權衡的「要決定」→ mece-autopilot（SWOT/TOWS 收斂）；單一事實查詢（直接查）。
- **與 mece-autopilot 分工**：同一 fan-out 引擎、不同任務——mece 辯論決策、本協定評量假設。案件從「要決定」轉「要研判」時切換；可併跑（面板產出當證據進矩陣）。

## 三種重量（依問題大小選，別殺雞用牛刀）
- **Light（單代理快速 ACH）**：日常問題（手機為什麼耗電／這訊息真嗎）。列 3-5 假設＋盤上已知 facts＋1-2 個鑑別性檢查→直接收斂。分鐘級、無 fan-out。**Light 可跳過 CSV/指令碼**——直接在報告列「假設×一致性」小表＋一個鑑別性檢查結果即可；CSV＋`ach_report.py` 僅 Standard/Heavy 使用（日常「這訊息真嗎」不該先開兩份 CSV）。
- **Standard（fan-out 面板）**：有爭議或後果大的判斷。S1-S4 全跑，角色面板 2-4 child。
- **Heavy（案件級）**：偵查/複雜除錯/多週問題。S1-S4＋覆蓋帳本＋多輪推進＋窮盡閘門。

**重量選擇硬準則（拿不準就往上升、不往下）**：結論會**對外發布／不可逆／涉他人名譽** → 至少 Standard。**降級條件**：Standard 跑一輪無新鑑別性證據 → 降 Light 收斂，不繼續燒 fan-out。

## 核心四段（領域無關；改核心需跨介面卡驗證）

### S1 假設生成（溯因）
1. 盤點所有可觀察 facts——每件：逐字原文／來源／時間戳／一手或轉述。
2. 生成競合假設，**強制槽位**：結構性（環境/制度力量）、單因（單一因素）、動機（主體想要什麼＝對抗槽「它想讓我看到什麼」；**僅當存在施動性主體時才填**——統計/物理/系統行為等非施動性原因用機制/結構槽，不硬湊）、機制（具體發生路徑）＋巧合 null。只有 1 個假設＝沒做 ACH。模板見 `templates/hypotheses.md`。
3. （Standard+）角色 fan-out：各角色獨立產假設＋「**若為真的指紋預測**」（該假設會留下什麼可觀察痕跡？）；互看不到彼此＝**降低自我參照、不消除相關性偏差**（同一 base model／同一組 priors，session 隔離只消除自我參照）。加跨面板 killer 任務：每個角色須顯式嘗試殺死其他角色的領先假設，把「互斥」從結構宣稱變成工作紀律。用宿主 agent 的原生 sub-agent／並行能力（Hermes＝`delegate_task`；Claude Code／agy／pi＝各自 sub-agent 機制；模式參考 `mece-autopilot`）；無 sub-agent 能力則降級單代理串行。
4. 產物：假設登記（ID／一句話機制／指紋預測／狀態）。核心題目照使用者最新一則重述衍生。**收斂前 self-check：假設兩兩互斥嗎？**不互斥要嘛重述成互斥、要嘛標明可共存（重疊假設共享證據會讓矩陣區分力模糊）。

### S2 證據矩陣與計分
1. 每證據×每假設→五級一致性（CC/C/N/I/II）＋可信度權重 1-5→CSV→本 repo `scripts/ach_report.py`（純 stdlib；CSV 模板見 `templates/`、用法見 `--help`）。
2. Heuer 紀律：**領先者找殺手反證、不加支援證據**；並頭差距<3＝敏感；全相容證據＝無訊號、不得當支援理由。
3. 證據≠來源：單方來源補第二來源才進矩陣；評值分歧寫清單、**不取平均**。

### S3 窮盡查證（自動化層）
1. 指紋預測→**採集向量清單**（MECE），逐向量對映工具（領域介面卡提供工具庫）。
2. 優先序＝**鑑別性×成本**：先高鑑別低成本；高風險/接觸對象/付費→列建議給裁決。
3. fan-out 執行（≤5 並行）→結果進矩陣計分＋**覆蓋帳本**（已查/未查/未查原因；部分覆蓋不得宣稱完成）。
4. **輪次收斂閘門**：新證據長出新假設→回 S1；窮盡閘門＝無新面向＋無可長出行動項（決策者沉默≠收工理由）。**stopping rule（操作化）**：連續 2 輪無新鑑別性證據即收斂、不繼續燒 fan-out；「還有沒有面向？」要能指到具體未查向量（覆蓋帳本的「未查」列），不是憑感覺。
5. 工具 quirk 登記：失敗模式寫 `references/EXPERIENCE.md`＋本節。已登記：GitHub repo search 預設 scope **不含 readme 內文**——跨欄位 AND 會回 0（非 CJK 問題）；內文比對要加 `in:readme`；單詞 CJK 正常（見 TESTWRITES TW-002）。一般原則：「工具回 0/失敗」必跑指紋預測反駁、不可直接當結論。（**核心＝程序凍結、內容可生長**：S1–S4 骨架 Frozen；quirk 登記區是隨實戰生長的內容，領域邏輯住 adapters、不堆進本節——防止核心變域外失敗模式的垃圾場。）

### S4 收斂與因果敘事
1. 排名＝**反駁負荷（REF-sum）最輕者領先**（非支援最多、非只數 II 條數）；排名靠後≠排除（判讀守則必附）。
2. 領先假設建因果鏈：時間線＋行為者＋機制，**逐環信心** Noisy-OR `1-0.8^n`（n＝獨立觀察數）。⚠ 0.8 為佔位未校準（依領域調整）、同源打折為人工判斷；只累積支援、無反證通道——反證看上面第 1 條 REF-sum。
3. **矛盾不丟**：未解釋 facts 進未決清單（每條寫「需要什麼證據解決」）。
4. 保鮮期：明示「哪些新證據出現會改結論」。
5. 報告：白話＋為何是判斷＋連結（列連結必講目的）；判斷值標「待人工複核」；三段式漸進揭露、矩陣不塞聊天。

## 領域介面卡（profile＝工具庫＋紀律＋指紋範例；核心四段不動）
> 明細見 `adapters/<name>.md`（investigation/engineering/research/fact-check/daily）；以下是速查摘要。
- **偵查（OSINT）**：工具＝camofox/xurl/tg/wayback/web_search/pivot 鏈（osint-methods）；紀律＝不主動接觸偵查對象、覆蓋限定式宣稱、permalink＋逐字＋截圖證據紀律；呈報 gate 語意見 hypothesis-driven-patrol。
- **工程除錯**：工具＝systematic-debugging（4-phase）、log 紀錄/metrics/bisect/重現；指紋範例＝「若是 X 根因，紀錄/重現會呈現 Y」。
- **研究/學習**：工具＝arxiv/web_search/實驗設計；假設＝對一個觀察的競合解釋。
- **事實查核/訊息**：工具＝reverse image/來源鏈/時間線；對抗槽＝「誰受益於這訊息被相信」。
- **生活/輕判斷**：Light 模式，無 fan-out。
- 新介面卡：任務需要時新增 `adapters/<name>.md`（工具＋紀律＋指紋範例）＋本節一行，核心不動。

## 重用資產（不重造）
- 計分引擎：本 repo `scripts/ach_report.py`（vendored、純 stdlib、五級/鑑別性/Heuer）；上游演化脈絡與設計理由見 `references/DESIGN.md`。
- 角色引擎：mece-autopilot 模式 A（互斥角色/查核員/魔鬼代言人/換角紀律）
- 信心數學：timeline-fusion Noisy-OR（osint-methods）
- 選舉域下屬：hypothesis-driven-patrol

## 維護（持續最佳化 loop）
- 每次實戰（任何領域）→ append `references/EXPERIENCE.md`：觸發了什麼機制/什麼失敗/淨增益/教訓。
- 升格閘門：一次成功≠通用；不同情境重複有效才升預設模式（Light→Standard）。
- 核心改動：需至少 2 個介面卡的驗證案例才改核心（防單介面卡特化污染）。
- 獨立 repo：2026-12-13 已建（`github.com/Chiakai-Chang/ach-analyst`，MIT）；本目錄是其 clone。**滾動最佳化＝改→commit+push**；結構與維護 loop 見 `references/ROADMAP.md`。

## 試寫驗證（2026-12-13，三介面卡各首跑）
明細＝`references/TESTWRITES.md`。
- **TW-001（偵查）**：上游清空合規波事件——S3 衍生動作→反證→假設精煉 scope 限定；新發現→分發壓力機制升。
- **TW-002（工程）**：GitHub 搜尋「CJK 回 0」謎團——第一直覺診斷被實測反駁，真因＝scope 問題（非 CJK）。教訓：錯誤診斷比無診斷更糟。
- **TW-003（查核，Light）**：「B站弄垮 BettaFish」敘事——部分為真、過度簡化（收函為真、單打因果為假）。
結論：三領域介面卡各首跑驗證→核心四段**初步成立，但驗證樣本實質 ≈1.5 個獨立案件**（TW-002/003 為 TW-001 案件血統的衍生、三跑同日同作者、research 域零試寫）。真正泛化需：≥2 個非 BettaFish 血統獨立案件＋不同執行者＋1 負對照＋1 規模案——驗證電路見 `references/ROADMAP.md`。