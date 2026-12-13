# PORTING — 跨 agent 使用指南

> 本 skill 的本體是**純 markdown＋純 stdlib Python＋CSV**，本質上跨 agent 可攜。
> 各家差異在「自動載入／觸發」機制。本頁說明在各環境怎麼用。
> 查證日期：2026-12-13（Claude Agent Skills 規格／Codex AGENTS.md／Antigravity agy／Pi coding agent）。

> **關鍵（2026-12-13 更正）**：skill **不綁本 repo**——各 agent 從它自己的**全域 skills／rules 目錄**載入，跨所有專案可用。本 repo 是 **canonical 來源**，用法＝裝進各 agent 的全域位置（見下方「安裝」）。（若在 repo 根放 AGENTS.md，它只在「於本 repo 內作業」時被 Codex/agy 自動載入——次要入口、非跨專案機制；跨專案一律靠裝進各 agent 全域目錄。）

## 核心原則：內容可攜、機制各異
- **可攜**：四段方法論（S1-S4）、`adapters/`、`templates/`、`references/DESIGN.md`——純文字，任何 LLM agent 讀得懂就能跑。
- **可執行**：`scripts/ach_report.py` 純 stdlib Python→在**任何 agent 的終端或手動跑，結果相同**。
- **各異**：怎麼「讓 agent 自動發現並觸發此 skill」——各家慣例不同。

## 安裝（裝進各 agent 的全域位置＝跨專案可用）

### 通用跨工具（推薦：Agent Skills 標準）
將**整個 repo 目錄**（排除 `.git`，不可只複製 `SKILL.md` 單檔，因相對路徑會引用 `scripts/`、`templates/`、`adapters/`、`references/`）放入跨工具共用技能目錄（`~/.agents/skills/ach-analyst/`）或各宿主技能目錄：
- **Claude Code**：支援專案級或使用者級技能目錄，與 Agent Skills 開放規格原生相容。
- **Google Antigravity（agy）**：讀取 `~/.agents/skills/ach-analyst/`，開新對話即可載入。
- **OpenAI Codex CLI**：支援技能目錄載入（建議設為按需層）並可搭配全域 `AGENTS.md` 索引；本機已附 `scripts/ach_report.py` 可直接在終端執行。
- **Hermes / Pi**：直接將整個目錄置入各自技能／擴充路徑即可自動觸發。

### 任何 agent（無技能機制時）
直接讓 agent 讀取 `SKILL.md`＋`references/DESIGN.md`，並於終端執行 `python3 scripts/ach_report.py`。方法論與引擎皆為純文字＋純 stdlib，完全可攜。

## 實測狀態（實測過 vs 文件推斷，2026-12-13）

> 誠實區分：哪些是**實際跑過**、哪些是**文件推斷**。別把推斷當實測。

- **計分引擎與測試套件**：**實測通過**——`tests/` 15/15 測試全綠（含 UTF-8 子行程驗證與正體中文 lint）。
- **Hermes**：**實測過**——完整跑過 TW-001～TW-003 與多案例驗證。
- **agy（Antigravity）**：Plugin manifest（`.agents/plugins/`）與安裝說明已就緒；**本機尚未實際裝入／實測**——本機 agy 技能目錄為 `~/.gemini/config/skills/`（現僅 mece-autopilot），與 README 引用的 `~/.agents/skills/` 跨工具慣例不同。實際載入待實測。
- **Claude Code / Codex / Pi**：SKILL.md 符合開放 Agent Skills 規格；Codex 端建議搭配按需載入與本機 `unittest` 驗證。

**結論**：內容（方法論＋引擎＋模板）可攜是**設計事實**（純文字＋純 stdlib）；「各 agent 自動載入機制」除 Hermes 外多為**文件推斷**，逐一實測是 ROADMAP 驗證電路的一環。

## 轉嫁時的 Hermes 專屬點（awareness）
- frontmatter `metadata.hermes.tags/related_skills`：Hermes 專屬欄位，其他 agent 忽略（無害）。
- `related_skills`（mece-autopilot／hypothesis-driven-patrol／osint-methods／systematic-debugging）：Hermes skill 指標，別環境不存在——但只是「重用資產」參考、**非硬依賴**；拿掉skill 仍自成一片。
- **fan-out 角色引擎**（S1 步驟3、`delegate_task`）：這是 Hermes 機制。概念（委派互不相見的獨立角色）可攜→其他 agent 接它們的原生 sub-agent／並行能力（Claude Code sub-agents、Codex 並行、pi extensions）。
- **`adapters/` 工具庫名稱**（camofox／xurl／coldtrail／telegram-web-osint／openosint／systematic-debugging…）：全部是 Hermes skill 名。非 Hermes 環境映射為等價能力（瀏覽器自動化／CLI 搜尋／web fetch／git bisect 等）——卡片講的是「能力」，Hermes 只是實例；轉嫁時換成目標環境的工具名或加一行對映。

## 唯一硬依賴
**無。** 方法論＋`ach_report.py` 自成一片。唯一注意：fan-out 需要宿主 agent 有 sub-agent／並行能力；若無，退回單代理 **Light 模式**（協定已內建此降級路徑）。

## 最小可用子集（想極簡移植時）
只要這三樣就能在別環境重現核心價值：
1. `SKILL.md` 的「核心四段」＋「三種重量」節（方法論本體）。
2. `scripts/ach_report.py`（計分引擎）。
3. `templates/*.csv`（兩表格式）。
其餘（adapters/references）是領域細節與設計脈絡，可選。