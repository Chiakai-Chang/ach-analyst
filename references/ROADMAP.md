# ROADMAP — repo 結構與維護 loop

## 現況（2026-12-13 更新）
- **Canonical repo 已建**：`github.com/Chiakai-Chang/ach-analyst`（public、MIT）。
- **滾動最佳化 workflow**：改本機工作副本 → 通過單元測試與正體中文檢查 → `git commit` → `git push origin main`。
- 四項驗證案例：TW-001 偵查（合規波）／TW-002 工程（GitHub 搜尋 scope）／TW-003 查核（敘事查證）／TW-004（去識別化合成長鏈演練）。核心四段**初步成立**，仍待更多跨執行者獨立案例補強；核心四段 Frozen（改核心需跨介面卡驗證）。
- 計分引擎已內建：`scripts/ach_report.py`（純 stdlib、無依賴）。

## repo 結構（已落地）
```
SKILL.md            # Hermes skill 本體（核心四段＋重量＋介面卡索引）
README.md           # 對外說明
LICENSE             # MIT
references/
  DESIGN.md         # 設計理由與決策記錄（D1-D6＋泛化論證）
  TESTWRITES.md     # 實測記錄（TW-001/002/003）
  EXPERIENCE.md     # 經驗臺帳（append-only）
  ROADMAP.md        # 本檔
scripts/
  ach_report.py     # 計分引擎（純 stdlib、五級刻度/鑑別性/Heuer）
templates/
  hypotheses.csv/.md、evaluations.csv/.md   # 兩表模板＋欄位說明
  coverage.csv/.md        # S3 覆蓋帳本（Heavy 核心產物）
  report.md               # S4 交付報告模板（白話＋permalink＋未決＋保鮮期）
tests/
  test_ach_report.py      # 13 條迴歸測試（改 engine 必須全綠）
adapters/
  investigation/engineering/research/fact-check/daily.md   # 領域介面卡
```

## 維護 loop（持續最佳化）
1. 每次實戰→append EXPERIENCE.md（觸發/失敗/教訓/淨增益）→commit+push。
2. 工具 quirk→SKILL.md S3 失敗模式節＋EXPERIENCE.md。
3. 新介面卡：任務需要時新增 `adapters/<name>.md`＋SKILL.md 一行；核心四段不動。
4. 升格閘門：Light→Standard→Heavy 依問題重量；一次成功≠通用，重複有效才升預設。
5. 每月工具挖掘 cron（既有）→新工具進對應介面卡的工具庫。
6. 核心改動：需至少 2 個介面卡的驗證案例才改核心（防單介面卡特化污染）。

## 已裁決（原開放問題）
- repo timing 與名稱→**已建**（2026-12-13，`ach-analyst`）。
- TW-002/003 驗證泛化→**首跑完成**（三介面卡全驗證；惟實質 ≈1.5 個獨立案件，升「泛化成立」條件見下節驗證電路）。
- ach_report.py vendored→**已內建**於 `scripts/`。

## 驗證電路（泛化宣稱升「成立」的條件）
- ≥2 個**非同源血統**的獨立案例（不同情境、非 TW-001 衍生），且由**不同執行者**實測。
- **1 個負對照**：協定應該失敗或不如直覺的案件——測協定邊界，防「什麼都贏」的不可證偽。
- **1 個規模案**：≥15 證據 × 4 假設——測 pattern-fill（填「看起來合理」而非真評值）開始腐化的臨界點。
- 研究域 testwrite（TW-005）補完 research 介面卡驗證。

## 未來候選（未排程，等需求）
- 是否出 pip/package 介面（目前純 CLI＋skill）。
- 上游方法來源（Heuer/0b10/open-synthesis/eatyeo）若更新→重查 source lock。