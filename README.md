# ach-analyst — 競合假設分析 × 因果鏈 × 窮盡查證

> 通用「不確定性收斂」協定。任何「為什麼／怎麼回事／誰做的／是真是假／會怎樣」的問題，
> 用**競合假設＋鑑別性計分＋窮盡查證＋因果敘事**收斂。偵查只是其中一個領域介面卡，不是本體。

起源：2026-12-13 為第一線偵查工作設計（試寫 TW-001＝上游清空合規波事件），隨即泛化為通用協定。
方法整合：Heuer《Psychology of Intelligence Analysis》ACH 正典＋MECE 角色 fan-out＋OSINT 偵查迴圈。

## 核心四段（領域無關）

| 段 | 做什麼 | 關鍵紀律 |
|---|---|---|
| **S1 假設生成** | 盤 facts→產競合假設（強制槽位：結構性/單因/動機/機制＋巧合 null）→「若為真的指紋預測」 | 只有 1 個假設＝沒做 ACH |
| **S2 證據矩陣** | 每證據×每假設→五級一致性＋可信度→`scripts/ach_report.py` 計分 | 看哪列**反駁負荷最輕**，非支援最多；全相容證據＝無訊號 |
| **S3 窮盡查證** | 指紋預測→採集向量（MECE）→工具→鑑別性×成本排序→fan-out 執行→覆蓋帳本 | 「工具回 0」必跑指紋預測反駁；部分覆蓋不得宣稱完成 |
| **S4 收斂敘事** | 反駁負荷最輕者勝→因果鏈＋逐環信心（Noisy-OR）→矛盾進未決清單→保鮮期 | silently dropping contradictions＝偷渡結論 |

## 三種重量（依問題大小選）

- **Light**（單代理快速 ACH）：日常問題，分鐘級、無 fan-out。
- **Standard**（fan-out 面板）：有爭議或後果大的判斷，角色面板 2-4 child。
- **Heavy**（案件級）：偵查/複雜除錯/多週問題，＋覆蓋帳本＋多輪推進＋窮盡閘門。

## 領域介面卡（adapters/）

核心四段 Frozen；每個領域只是「工具庫＋紀律＋指紋範例」的介面卡：

- [`adapters/investigation.md`](adapters/investigation.md) — 偵查/OSINT（案情研判、歸因、誰做的）
- [`adapters/engineering.md`](adapters/engineering.md) — 工程除錯（為什麼掛了/壞了）
- [`adapters/research.md`](adapters/research.md) — 研究/學習（對一個觀察的競合解釋）
- [`adapters/fact-check.md`](adapters/fact-check.md) — 事實查核/訊息真偽
- [`adapters/daily.md`](adapters/daily.md) — 生活/輕判斷（Light 模式）

## 結構

```
SKILL.md            # skill 本體（核心四段＋重量＋介面卡索引；可攜）
AGENTS.md           # Codex／repo 內作業的 agent 入口（同一協定、agent 中立）
README.md           # 本檔
CHANGELOG.md        # 版本歷史
CONTRIBUTING.md     # 貢獻／維護指南（滾動最佳化 workflow）
PORTING.md          # 跨 agent 安裝／使用指南（Hermes/Claude/Codex/agy/pi）
LICENSE             # MIT
references/
  DESIGN.md         # 設計理由與決策記錄（D1-D6＋泛化論證）
  TESTWRITES.md     # 實測記錄（TW-001/002/003）
  EXPERIENCE.md     # 經驗臺帳（append-only）
  ROADMAP.md        # 維護 loop 與發展計劃
scripts/
  ach_report.py     # 計分引擎（純 stdlib、五級刻度/鑑別性/Heuer）
templates/
  hypotheses.csv/.md   # 假設登記模板
  evaluations.csv/.md  # 證據矩陣模板（含來源/佐證欄）
  coverage.csv/.md     # S3 覆蓋帳本（Heavy 核心產物）
  report.md            # S4 交付報告模板
adapters/              # 領域介面卡（見上）
tests/
  test_ach_report.py   # 計分引擎測試（13 條；改 engine 必全綠）
  test_traditional_lint.py # 正體中文 lint（2 條；簡體污染回歸 guard）
```

## 快速開始

```bash
# 計分引擎（兩份 CSV → markdown 矩陣報告）
python3 scripts/ach_report.py --hypotheses templates/hypotheses.csv --evaluations templates/evaluations.csv
python3 scripts/ach_report.py --help
```

五級一致性刻度（PARC 五級為基底＋加 contrived 級 CC）：`CC`(相容但刻意) / `C`(相容) / `N`(中性) / `I`(不相容) / `II`(高度不相容/反證)。權重＝證據可信度 1-5。

## 安裝與使用（多 agent）

本 repo 是一個可攜 skill 的 canonical 來源。各宿主環境（Claude Code／Codex／Antigravity／Hermes／Pi）的安裝與使用方式見 [`PORTING.md`](PORTING.md)。設計決策見 `references/DESIGN.md`。

## 驗證狀態

已完成三領域首跑驗證（2026-12-13）：偵查（TW-001）、工程（TW-002）、查核（TW-003），加上去識別化合成長鏈演練（TW-004）。明細見 `references/TESTWRITES.md`。計分引擎 15/15 單元測試全綠，升「全面泛化成立」條件見 `references/ROADMAP.md` 驗證電路。

## 授權

MIT — 詳見 [LICENSE](LICENSE)。