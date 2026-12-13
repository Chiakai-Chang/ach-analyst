# AGENTS.md — ach-analyst agent 入口（Codex／repo 內作業）

這個 repo 是 **ach-analyst skill 的 canonical 來源**——一個通用「不確定性收斂」協定。你讀到這個檔＝你正在這個 repo 內作業或掃到它（Codex／agy 的慣例）。

- **本 skill 不綁本 repo**：跨專案使用時，裝進各宿主代理的共用技能目錄即可（細節見 `PORTING.md`）。本檔只在你**於本 repo 內維護開發**時提供指引。
- **協定本體**：`SKILL.md`（同一協定；Hermes／Claude Code 格式入口）。核心四段是 agent 中立的。

## 核心（agent 中立）

任何「為什麼／怎麼回事／誰做的／是真是假／會怎樣」的問題，用四段收斂：

- **S1 假設生成**：盤 facts → 產競合假設（強制槽位：結構性／單因／動機／機制＋巧合 null）→ 每假設給「若為真的指紋預測」。只有 1 個假設＝沒做 ACH。
- **S2 證據矩陣**：每證據×每假設 → 五級一致性（CC/C/N/I/II）＋可信度（1-5）→ 跑 `scripts/ach_report.py` 計分。看哪個假設**反駁負荷最輕**（REF-sum：II=−2、I=−1；非只數 II 條數、不是看支援最多）；全相容＝無訊號。
- **S3 窮盡查證**：指紋預測 → 採集向量（MECE）→ 工具 → 鑑別性×成本排序 → fan-out 執行 → 覆蓋帳本。「工具回 0」必跑指紋預測反駁；部分覆蓋不得宣稱完成。
- **S4 收斂敘事**：反駁負荷最輕（REF-sum）者領先——**排名靠後≠排除**（判讀守則必附）→ 因果鏈＋逐環信心（Noisy-OR）→ 矛盾進未決清單（不 silently drop）→ 保鮮期。

三種重量：**Light**（單代理快速，日常）／**Standard**（fan-out 面板，有爭議或後果大）／**Heavy**（案件級，＋覆蓋帳本＋多輪推進）。

fan-out 用你（宿主 agent）的原生 sub-agent／並行能力；無此能力則降級單代理 Light 模式（協定已內建降級路徑）。

## 工具

- 計分引擎：`python3 scripts/ach_report.py --hypotheses <h.csv> --evaluations <e.csv>`（純 stdlib，無依賴）。模板見 `templates/`。
- 設計理由與決策記錄：`references/DESIGN.md`；實測：`references/TESTWRITES.md`；經驗臺帳：`references/EXPERIENCE.md`；維護計劃：`references/ROADMAP.md`。
- 領域介面卡：`adapters/`（偵查／工程／研究／查核／日常）。

## 證據紀律

- 逐字原文＋permalink＋時間戳；一手優於轉述。
- 全相容證據＝無訊號（每個假設都相容＝沒有鑑別力）。
- 矛盾進未決清單、不偷渡結論；結論標保鮮期。
- 「完成」＝每個 acceptance criterion 驗證過；部分覆蓋要先講覆蓋範圍＋沒查項。

## 滾動維護（改這個 skill 時）

本 repo 是 canonical：改動 → `git commit` → `git push origin main`。每次實戰把教訓 append 到 `references/EXPERIENCE.md`。核心四段改動需跨介面卡驗證（至少一個非偵查介面卡）。明細見 `CONTRIBUTING.md`。
