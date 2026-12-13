# Changelog

All notable changes to this project will be documented in this file.
格式基於 [Keep a Changelog](https://keepachangelog.com/)，版本號 follows SemVer。

## [Unreleased]
（規劃中：內容深化、更多實測累積、標準檔補齊——見 `references/ROADMAP.md`）

## [1.3.0] - 2026-12-13
跨平臺發布與產品級檔案（外部重構同步）。

### Added
- 跨平臺 Plugin manifest：`.claude-plugin/`（plugin＋marketplace）、`.codex-plugin/`（含 interface 顯示欄位）、`.agents/plugins/marketplace.json`——repo 可被 Claude Code／Codex／Agent Skills 市集直接安裝
- `README.md` 產品級改寫：徽章、協定總覽、多平臺安裝、30 秒實測輸出範例（與引擎實跑一致）、設計原則、目錄結構

### Changed
- SKILL.md frontmatter 標準化：雙語 description（中英觸發關鍵字）、version 1.3.0、新增 `compatibility`／`allowed-tools` 欄位
- 去識別化與匿名化：人物→泛稱（委託者／肖某／聯絡人A·B）、案件編號與內部代號泛化（承接 [1.2.0] 正體校訂）
- 測試強化：`test_ach_report.py` 加 UTF-8 subprocess 驗證；`test_traditional_lint.py` 字表加「權」

## [1.2.0] - 2026-12-13
五角色複審面板（mece-autopilot 模式 A：方法論／操作員／跨 agent／魔鬼代言人／使用者席位）收斂改進。

### Added
- `tests/test_ach_report.py` 計分引擎測試（初 7 條→13 條；改 engine 必全綠）
- `.gitignore`（排除 `__pycache__`／`*.pyc`）
- 引擎 `ach_report.py`：孤兒假設ID警告、ruled-out 分割槽（已排除假設不參與領先）、鑑別性 ≥2 假設門檻（「評值不全」與「無訊號」分開標記）、覆蓋欄＋領先者覆蓋警告（零證據領先≠最可信）、單方來源警告、`--top` 實際接線＋`--help` 充實（欄位規格＋範例）、非 UTF-8 終端不崩、死碼清除
- 模板：`coverage.csv/.md`（S3 覆蓋帳本）、`report.md`（S4 交付報告模板）；`evaluations.csv/.md` 加來源連結／來源性質／佐證狀態列

### Changed
- **F1 排名修復**：排名第一鍵由字典序 `(ii,i)` 改 REF-sum 反駁負荷（最輕者領先），`(ii,i)`／加權分降為 tiebreak（對齊 DESIGN D6／Heuer）
- **F2/F3/F4 honesty**：PARC 宣稱降格為「五級基底＋刻意修正」；變異數標為 proxy；Noisy-OR 0.8 標佔位／未校準／無反證通道
- **正體化**：全 repo 簡體污染清除（opencc s2twp＋WL 白名單保留；引用原文照轉）
- SKILL.md：動機槽改條件式（僅施動性主體才填）；fan-out「真互斥」軟化為「降低自我參照、不消除相關性偏差」＋跨面板 killer 任務；核心加「程序凍結、內容可生長」註記；重量選擇硬準則＋降級條件；Light 可跳過 CSV
- honesty：泛化宣稱由「成立」降為「初步成立（實質 ≈1.5 獨立案件）」（SKILL／README／ROADMAP）＋新增驗證電路（ROADMAP）；EXPERIENCE TW-001 加更正標記；PORTING 安裝統一為「複製整個目錄」

## [1.1.0] - 2026-12-13
### Added
- 公開 repo 組裝：`README.md`、`LICENSE`（MIT）、`PORTING.md`（跨 agent 安裝／使用指南）
- 5 張領域介面卡 `adapters/`（investigation／engineering／research／fact-check／daily）
- `templates/`（hypotheses／evaluations 兩表 md＋csv 模板）
- `scripts/ach_report.py` 計分引擎（vendored、純 stdlib、五級刻度／鑑別性／Heuer）
### Changed
- SKILL.md v1.1.0：泛化定位（偵查只是其中一個介面卡、不是本體）；S1 fan-out 泛化為「宿主 agent 原生 sub-agent／並行能力」
- 跨 agent 模型更正：skill 不綁 repo——各 agent 裝進自己的全域目錄（Hermes／Claude／agy／Codex／pi）

## [1.0.0] - 2026-12-13
### Added
- 初版：核心四段協定（S1 假設生成／S2 證據矩陣計分／S3 窮盡查證／S4 收斂敘事）＋三種重量（Light／Standard／Heavy）
- 設計理由 `references/DESIGN.md`（決策記錄 D1-D6）
- 試寫驗證 `references/TESTWRITES.md`（TW-001 偵查／TW-002 工程／TW-003 查核——三領域介面卡各首跑）
- 經驗臺帳 `references/EXPERIENCE.md`、維護計劃 `references/ROADMAP.md`
