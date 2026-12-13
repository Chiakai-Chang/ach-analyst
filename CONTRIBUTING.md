# Contributing／維護指南

這個 repo 是 ach-analyst skill 的 **canonical 來源**（一個通用「不確定性收斂」協定）。滾動最佳化＝**改 → commit → push**。公開 repo 是單一來源。

## 改進流程
1. **實戰優先**：拿這個 skill 跑一個真實任務（任何領域）→ 記錄觸發了什麼機制／什麼失敗／淨增益／教訓 → append 到 `references/EXPERIENCE.md`（append-only，不刪舊條）。
2. **工具 quirk**：失敗模式（例：某工具回 0 的真因）→ `references/EXPERIENCE.md` ＋ SKILL.md S3 失敗模式節。
3. **新領域介面卡**：任務需要時 → 新增 `adapters/<name>.md`（工具庫＋紀律＋指紋範例）＋ SKILL.md 介面卡節一行；**核心四段不動**。
4. **核心改動**：需至少 **2 個介面卡**的驗證案例才改核心（防單介面卡特化污染）。
5. **升格閘門**：一次成功≠通用；不同情境重複有效才升預設模式（Light→Standard）。

## 驗證
- 計分引擎測試（13 條；改 engine 必全綠）：`python3 tests/test_ach_report.py`
- 正體中文 lint（2 條；簡體污染回歸 guard）：`python3 tests/test_traditional_lint.py`
- 計分引擎 smoke test：`python3 scripts/ach_report.py --hypotheses templates/hypotheses.csv --evaluations templates/evaluations.csv`
- 方法論改動：跑至少一個試寫（見 `references/TESTWRITES.md` 格式）＋跨介面卡驗證。

## Commit 紀律
- 改動後 `git commit` → `git push origin main`。
- commit message：寫清楚改了什麼＋為什麼。
- 版本號：SemVer；記錄到 `CHANGELOG.md`。

## 檔案職責
| 檔案 | 職責 |
|---|---|
| `SKILL.md` | skill 本體（frontmatter＋核心四段＋重量＋介面卡索引） |
| `references/DESIGN.md` | 設計理由＋決策記錄（D1-D6）；不輕改 |
| `references/TESTWRITES.md` | 試寫記錄（append） |
| `references/EXPERIENCE.md` | 經驗臺帳（append-only） |
| `references/ROADMAP.md` | 維護 loop＋發展計劃 |
| `adapters/` | 領域介面卡（工具庫＋紀律＋指紋範例） |
| `scripts/ach_report.py` | 計分引擎（純 stdlib、無依賴） |
| `templates/` | hypotheses／evaluations／coverage 三表模板＋report 交付模板 |
| `tests/test_ach_report.py` | 計分引擎測試（13 條） |
| `tests/test_traditional_lint.py` | 正體中文 lint（簡體污染回歸 guard） |
| `PORTING.md` | 跨 agent 安裝／使用指南 |

## 跨 agent
本 skill 設計為可攜：核心四段 agent 中立、計分引擎純 stdlib。裝進各 agent 全域位置見 `PORTING.md`。改動時保持可攜性（別引入單一 agent 的硬依賴）。
