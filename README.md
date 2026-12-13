# ACH Analyst

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3 Stdlib](https://img.shields.io/badge/Python-3.x%20stdlib%20only-3776AB.svg)](scripts/ach_report.py)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-brightgreen.svg)](#結構與測試)
[![Agent Skills Spec](https://img.shields.io/badge/Agent%20Skills-Compatible-6e5494.svg)](SKILL.md)

**競合假設分析（Heuer ACH）× 鑑別性計分 × 窮盡查證 × 因果敘事**——一個不依賴外部套件的通用 AI Agent Skill，專門解決 LLM 面對複雜歸因、除錯、事實查核與案情研判時常見的「單一假設錨定」與「確認偏誤」。

> 任何「為什麼／怎麼回事／誰做的／是真是假／會怎樣」的開放性問題都能套用；偵查（OSINT）只是其中一張領域介面卡，不是本體。

---

## 為什麼需要它？

- **反駁優先，不數支持票**：依 Richards Heuer《Psychology of Intelligence Analysis》正典，領先者是**反駁負荷（REF-sum）最輕**的假設，而不是相容證據最多的假設。
- **抓出「沒鑑別力」的廢證據**：用跨假設評值變異數計算診斷力；對所有假設都相容（變異數 0）的證據會被自動標記為**無訊號**，禁止拿來當支持理由。
- **防「沒查所以沒反證」假象**：內建覆蓋率計算、單方來源警告與 **S3 覆蓋帳本**；尚未查證的面向只能做「覆蓋限定式宣稱」，不能偷渡成全案結論。
- **零外部依賴**：核心為純 Markdown 協定＋純 Python 3 標準函式庫計分引擎（`scripts/ach_report.py`），在任何終端或 AI Agent 宿主都能跑出一致結果。

---

## 30 秒實測輸出範例

使用內建範本執行計分引擎：

```bash
python3 scripts/ach_report.py \
  --hypotheses templates/hypotheses.csv \
  --evaluations templates/evaluations.csv
```

實際輸出（節錄）：

```markdown
# ACH 假設×證據矩陣（C=相容 CC=刻意 N=中性 I=不相容 II=反證）

| 證據 | H1 | H2 | H3 | H4 | H0 |
|---|---|---|---|---|---|
| E1 | C | C | · | · | · |
| E2 | C | II | · | · | · |
| E3 | C | C | · | · | · |

## 排名（Heuer：反駁負荷 REF-sum 最輕者領先；(ii,i)/加權分僅輔助）

1. **H1** （結構性）環境/制度力量導致的系統性結果 — 反駁負荷 0｜覆蓋 3/3｜反證II:0 不相容I:0 相容C:3 ...
   - 鑑別性證據（只有它分得開假設）：E2
2. **H3** （動機）主體想要某結果而行動 — 反駁負荷 0｜覆蓋 0/3｜...

## 鑑別性證據
- 1.0：E2
- 無訊號（對所有已評假設同級；報告中勿當支援理由）：E3, E1

⚠ 單方來源證據（補第二來源前，勿當強 support）：E2
```

---

## 安裝方式（依使用環境自由選擇）

### 方式一：通用 Agent Skills CLI（推薦，跨工具一行安裝）

支援 Claude Code、Codex CLI、Cursor、Antigravity、OpenCode 等支援開放 Agent Skills 規格的工具：

```bash
npx skills add Chiakai-Chang/ach-analyst
```

### 方式二：一句話交給你的 AI Agent 自動安裝

直接複製以下指令貼給任何具備終端或檔案工具的 Agent（Claude Code／Codex／Antigravity 等）：

```text
請幫我檢視並安裝 https://github.com/Chiakai-Chang/ach-analyst 這個 Skill：
1. 將倉庫（排除 .git 與 __pycache__）安裝到我的全域技能目錄（例如 ~/.agents/skills/ach-analyst/，或依你所在環境的預設 skills 路徑）。
2. 執行 python3 -B -m unittest discover -s tests -v 確認測試全數通過。
3. 回報實際安裝路徑與測試結果。
```

### 方式三：Plugin Marketplace（Claude Code／Codex CLI／Antigravity）

本倉庫已內附 `.claude-plugin/`、`.codex-plugin/` 與 `.agents/plugins/` 清單，亦可作為 Plugin 安裝：

**Claude Code**
```bash
claude plugin marketplace add Chiakai-Chang/ach-analyst
claude plugin install ach-analyst@ach-analyst
```

**OpenAI Codex CLI**
```bash
codex plugin marketplace add Chiakai-Chang/ach-analyst
codex plugin add ach-analyst@ach-analyst
```

**Antigravity CLI**
```bash
agy plugin install https://github.com/Chiakai-Chang/ach-analyst
```

*(安裝 Plugin 後，請開一個新的對話工作階段以載入。)*

### 方式四：純手動複製／無技能機制環境

```bash
git clone --depth 1 https://github.com/Chiakai-Chang/ach-analyst.git ~/.agents/skills/ach-analyst
```

若宿主環境不支援自動探索 Skill，只需讓 Agent 讀取 `SKILL.md` 並搭配 `python3 scripts/ach_report.py` 即可運作。

---

## 適用情境與三種重量

| 重量 | 適用問題 | 做法 |
|---|---|---|
| **Light** | 日常疑問、單純真偽快篩 | 單代理分鐘級收斂，列 3–5 假設＋1–2 項鑑別性檢查（可免開 CSV） |
| **Standard** | 軟體根因除錯、技術選型爭議、事實查核 | 派 2–4 個獨立子代理生成競合假設＋CSV 矩陣＋`ach_report.py` 計分 |
| **Heavy** | 複雜偵查（OSINT）、跨週疑難排查、多方歸因 | 完整 S1–S4＋**覆蓋帳本**（`coverage.csv`）＋多輪推進＋窮盡閘門 |

### 核心四段（S1–S4）

| 階段 | 做什麼 | 核心防呆紀律 |
|---|---|---|
| **S1 假設生成** | 盤點已知事實 → 產出互斥競合假設（含巧合 null）→ 寫出「若為真的指紋預測」 | 只有 1 個假設＝沒做 ACH |
| **S2 證據矩陣** | 逐條證據對各假設評五級一致性（`CC`/`C`/`N`/`I`/`II`）＋可信度（1–5） | 看**反駁負荷最輕**，不看相容數；全相容證據＝無訊號 |
| **S3 窮盡查證** | 依指紋預測列採集向量 → 依鑑別性×成本排序查證 → 寫入覆蓋帳本 | 「工具回 0」必跑反駁；部分覆蓋不得宣稱全案完成 |
| **S4 收斂敘事** | 反駁負荷最輕者勝 → 因果鏈＋逐環信心（Noisy-OR）→ 矛盾進未決清單 | 不得靜默丟棄矛盾（silently dropping contradictions） |

### 領域介面卡（`adapters/`）

核心四段凍結不變，各領域只抽換工具庫、紀律與指紋範例：

- [`adapters/investigation.md`](adapters/investigation.md) — 偵查／OSINT（不主動接觸偵查對象、permalink＋截圖＋全文存證）
- [`adapters/engineering.md`](adapters/engineering.md) — 工程除錯（`git bisect`／log／metrics／最小重現）
- [`adapters/fact-check.md`](adapters/fact-check.md) — 事實查核與訊息真偽（來源鏈／誰受益對抗槽）
- [`adapters/research.md`](adapters/research.md) — 研究與實驗競合解釋
- [`adapters/daily.md`](adapters/daily.md) — 日常生活與輕量判斷

---

## 結構與測試

```text
ach-analyst/
├── SKILL.md                  # Skill 核心入口（開放 Agent Skills 規格）
├── adapters/                 # 領域介面卡（偵查／除錯／查核／研究／日常）
├── scripts/
│   └── ach_report.py         # 計分引擎（純 Python 3 stdlib）
├── templates/                # 假設／證據矩陣／覆蓋帳本／交付報告範本
├── tests/                    # 單元測試（計分邏輯 + 正體中文 lint）
├── references/               # 設計決策（DESIGN.md）、實測紀錄與路線圖
├── .claude-plugin/           # Claude Code Plugin 清單
├── .codex-plugin/            # Codex CLI Plugin 清單
├── .agents/plugins/          # Antigravity / .agents Marketplace 清單
└── PORTING.md                # 跨宿主相容性與移植細節
```

執行完整測試（15 項單元測試＋正體中文防簡體回歸檢查）：

```bash
python3 -B -m unittest discover -s tests -v
```

---

## 延伸閱讀與授權

- 設計哲學與數學公式（REF-sum / 變異數鑑別性 / Noisy-OR）：[`references/DESIGN.md`](references/DESIGN.md)
- 跨環境實測狀態與移植細節：[`PORTING.md`](PORTING.md)
- 貢獻指南：[`CONTRIBUTING.md`](CONTRIBUTING.md)

MIT License — 詳見 [`LICENSE`](LICENSE)。
