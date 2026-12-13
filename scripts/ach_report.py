#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ach_report.py — 從「AI分析與存證」＋「假設登記」兩表資料生成 ACH 報告（純 stdlib）。

輸入 CSV（兩份，欄名可英可中，見 --help 範例）：
  hypotheses.csv: 假設ID,假設名稱,狀態
  evaluations.csv: 證據UID,證據摘要,假設ID,一致性,權重
    一致性採五級（PARC 基底＋加 contrived 級 CC）：C(相容) CC(相容但刻意) N(中性) I(不相容) II(高度不相容/反證)
    權重=證據可信度 1-5（0b10 語意；預設 3）
    （選填欄）來源連結／來源性質(一手/轉述)／佐證狀態(單方/已佐證)：引擎對「單方＋未佐證」會提示補第二來源。

輸出：stdout markdown——矩陣、Heuer 排除優先排名（反駁負荷 REF-sum 最輕者領先）、加權分、
     鑑別性/無訊號/評值不全偵測、覆蓋警告、判讀守則提醒。
設計來源：Burton/ACH(help 方法文)、0b10 ACH v19(打分與戰術提示)、open-synthesis(資料模型)、eatyeo(反駁分數變異數)。
用法：
  python3 ach_report.py --hypotheses h.csv --evaluations e.csv [--top 3]
"""
import argparse, csv, sys

CONS_MAP = {  # 各家標法 → 標準五級
    "c": "C", "相容": "C", "consistent": "C", "very_consistent": "C", "很相容": "C",
    "cc": "CC", "相容但刻意": "CC", "contrived": "CC",
    "n": "N", "中性": "N", "neutral": "N", "not_applicable": "N", "n/a": "N", "不適用": "N", "": "N",
    "i": "I", "不相容": "I", "inconsistent": "I",
    "ii": "II", "高度不相容": "II", "反證": "II", "very_inconsistent": "II", "very inconsistent": "II",
}
# 0b10 式加權：分值＝等級分 × 可信度（僅輔助與 tiebreak）
GRADE_PTS = {"C": 5, "CC": 2, "N": 0, "I": -3, "II": -6}
# 反駁負荷（Heuer minus）：排名主鍵。II=−2、I=−1、其餘 0。
REF = {"C": 0, "CC": 0, "N": 0, "I": -1, "II": -2}


def norm_keys(row):
    m = {"假設id": "hid", "hypothesis_id": "hid", "hid": "hid",
         "假設名稱": "hname", "hypothesis": "hname", "hname": "hname",
         "狀態": "status", "status": "status",
         "證據uid": "eid", "evidence_uid": "eid", "eid": "eid",
         "證據摘要": "esum", "evidence": "esum", "esum": "esum",
         "一致性": "cons", "consistency": "cons", "cons": "cons",
         "權重": "w", "weight": "w", "w": "w",
         "來源連結": "src", "來源url": "src", "source": "src", "url": "src",
         "來源性質": "srckind", "source_kind": "srckind", "sourcekind": "srckind",
         "佐證狀態": "corrob", "corroboration": "corrob", "corrob": "corrob"}
    out = {}
    for k, v in row.items():
        if k is None:
            continue
        kk = m.get(str(k).strip().lower().replace(" ", ""), None)
        if kk:
            out[kk] = (str(v).strip() if v is not None else "")
    return out


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [norm_keys(r) for r in csv.DictReader(f) if any((v or "").strip() for v in r.values())]


def is_ruled_out(status):
    s = (status or "").strip().lower().replace(" ", "").replace("_", "-")
    return s in ("ruled-out", "excluded", "ruledout") or "排除" in (status or "")


def is_single_source(corrob):
    c = corrob or ""
    return ("單" in c or "单" in c) and "已佐證" not in c and "已佐证" not in c


def main():
    try:  # 非 UTF-8 終端（Windows cp1252／LC_ALL=C 管線）不崩，以取代字元輸出
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    ap = argparse.ArgumentParser(
        description="生成 ACH 假設×證據矩陣與 Heuer 排名（反駁負荷 REF-sum 最輕者領先）。",
        epilog=(
            "欄位規格：\n"
            "  hypotheses.csv：假設ID,假設名稱,狀態（active／ruled-out／leading）\n"
            "  evaluations.csv：證據UID,證據摘要,假設ID,一致性（CC/C/N/I/II）,權重（1-5）\n"
            "    選填：來源連結、來源性質（一手/轉述）、佐證狀態（單方/已佐證）\n"
            "範例：python3 ach_report.py --hypotheses h.csv --evaluations e.csv --top 3\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    ap.add_argument("--hypotheses", required=True, help="假設登記 CSV（欄：假設ID/假設名稱/狀態）")
    ap.add_argument("--evaluations", required=True, help="證據矩陣 CSV（欄：證據UID/證據摘要/假設ID/一致性/權重）")
    ap.add_argument("--top", type=int, default=3, help="排名顯示前幾個假設（預設 3）")
    a = ap.parse_args()
    hyps = [h for h in load(a.hypotheses) if h.get("hid")]
    evs_all = [e for e in load(a.evaluations) if e.get("eid")]
    hids = [h["hid"] for h in hyps]
    hset = set(hids)
    # 孤兒證據：引用了假設登記裡不存在的假設ID → 靜默遺失，明確警告（操作員 F3）
    orphan_hids = sorted({e["hid"] for e in evs_all if e.get("hid") and e["hid"] not in hset})
    evs = [e for e in evs_all if e.get("hid") in hset]
    if orphan_hids:
        print(f"⚠ 孤兒假設ID（證據引用但假設登記裡沒有，該列已忽略——補登記或改 ID）：{', '.join(orphan_hids)}\n")
    if not hyps or not evs:
        print("（假設或證據為空——ACH 無矩陣可構，先登記假設與證據）")
        return
    eids = sorted({e["eid"] for e in evs})
    status_map = {h["hid"]: h.get("status", "") for h in hyps}
    cell = {}  # (eid,hid) -> list of (grade, w)
    single_src = set()
    for e in evs:
        g = CONS_MAP.get(e.get("cons", "").lower(), "N")
        try:
            w = max(1, min(5, int(e.get("w") or 3)))
        except ValueError:
            w = 3
        cell.setdefault((e["eid"], e["hid"]), []).append((g, w))
        if is_single_source(e.get("corrob", "")):
            single_src.add(e["eid"])
    # 鑑別性（eatyeo 反駁分數變異數）：僅當該證據對 ≥2 個假設有「實際評值」才計算，
    # 取每個假設對該證據的最強反駁 REF；缺格不補零（避免填零 artifact，操作員 F6／Devil F4）。
    diag_rank, incomplete_diag = [], []
    for eid in eids:
        rep = []
        for hid in hids:
            vs = cell.get((eid, hid))
            if vs:
                rep.append(min(REF[g] for g, _ in vs))
        if len(rep) < 2:
            incomplete_diag.append(eid)
            continue
        mean = sum(rep) / len(rep)
        var = sum((v - mean) ** 2 for v in rep) / len(rep)
        diag_rank.append((round(var, 3), eid))
    diag_rank.sort(reverse=True)
    # 矩陣
    print("# ACH 假設×證據矩陣（C=相容 CC=刻意 N=中性 I=不相容 II=反證）\n")
    print("| 證據 | " + " | ".join(hids) + " |")
    print("|---" * (len(hids) + 1) + "|")
    for eid in eids:
        row = [eid]
        for hid in hids:
            vs = cell.get((eid, hid))
            row.append("".join(sorted({g for g, _ in vs})) if vs else "·")
        print("| " + " | ".join(row) + " |")
    # 統計（含覆蓋率：每個假設被幾條證據實際評過）
    stats = {}
    for hid in hids:
        ii = i = cc = c = n = 0
        score = 0.0
        ref = 0
        cov = 0
        diag = []
        for eid in eids:
            vs = cell.get((eid, hid))
            if vs:
                cov += 1
            for g, w in vs or []:
                score += GRADE_PTS[g] * w / 3.0
                ref += REF[g]
                if g == "II":
                    ii += 1
                elif g == "I":
                    i += 1
                elif g == "CC":
                    cc += 1
                elif g == "C":
                    c += 1
                else:
                    n += 1
        # diagnosticity：本列一致性與他假設分歧最大的證據（0b10「找 killer」思想）
        for eid in eids:
            mine = cell.get((eid, hid))
            others = [g for oh in hids if oh != hid for g, _ in cell.get((eid, oh), [])]
            if mine and others:
                mset = {g for g, _ in mine}
                oset = set(others)
                if mset & {"II", "I"} and oset & {"C", "CC"}:
                    diag.append(eid)
                elif mset & {"C", "CC"} and oset & {"II", "I"}:
                    diag.append(eid)
        stats[hid] = dict(ii=ii, i=i, cc=cc, c=c, n=n, ref_sum=ref,
                          score=round(score, 1), cov=cov, diag=sorted(set(diag))[:5])
    # ruled-out 分割槽：已排除假設不參與領先競爭（操作員 F4）
    ruled = [h for h in hids if is_ruled_out(status_map.get(h, ""))]
    active = [h for h in hids if not is_ruled_out(status_map.get(h, ""))]
    if not active:  # 全部被排除→退回全列，但提示
        active, ruled = hids, []
    # Heuer 排除優先：REF-sum 反駁負荷最輕者領先；(ii,i)/加權分僅同分 tiebreak
    rank = sorted(active, key=lambda h: (-stats[h]["ref_sum"], stats[h]["ii"], stats[h]["i"], -stats[h]["score"]))
    print("\n## 排名（Heuer：反駁負荷 REF-sum 最輕者領先；(ii,i)/加權分僅輔助）\n")
    for k, hid in enumerate(rank[:a.top], 1):
        s = stats[hid]
        nm = next((h["hname"] for h in hyps if h["hid"] == hid), "")
        print(f"{k}. **{hid}** {nm} — "
              f"反駁負荷 {s['ref_sum']}｜覆蓋 {s['cov']}/{len(eids)}｜"
              f"反證II:{s['ii']} 不相容I:{s['i']} 相容C:{s['c']} 刻意CC:{s['cc']} 中性N:{s['n']}｜加權分 {s['score']}"
              + (f"｜狀態:{status_map[hid]}" if status_map.get(hid) else ""))
        if s["diag"]:
            print(f"   - 鑑別性證據（只有它分得開假設）：{', '.join(s['diag'])}")
    if len(rank) > a.top:
        print(f"   ＋{len(rank) - a.top} 個未顯示（--top 調整）")
    # 領先者覆蓋警告：零/低覆蓋可能只是「最沒被查」而非「最可信」（Devil F2）
    if rank:
        th = rank[0]
        if stats[th]["cov"] < len(eids):
            print(f"\n⚠ 領先假設 **{th}** 僅 {stats[th]['cov']}/{len(eids)} 條證據評過——"
                  f"可能只是「最沒被查」而非「最可信」，先補完矩陣再下結論。")
    if ruled:
        print("\n## 已排除區（ruled-out——不參與領先）\n")
        for hid in ruled:
            s = stats[hid]
            nm = next((h["hname"] for h in hyps if h["hid"] == hid), "")
            print(f"- **{hid}** {nm} — 反駁負荷 {s['ref_sum']}｜狀態:ruled-out")
    # 鑑別性／無訊號／評值不全
    if diag_rank or incomplete_diag:
        print("\n## 鑑別性證據（變異數法 eatyeo：僅對 ≥2 假設有實際評值者計算；數值越高越能分岔假設）\n")
        for e, v in [x for x in diag_rank if x[0] > 0][:5]:
            print(f"- {e}：{v}")
        zero_d = [e for v, e in diag_rank if v == 0]
        if zero_d:
            print(f"- **無訊號**（對所有已評假設同級；報告中勿當支援理由）：{', '.join(zero_d)}")
        if incomplete_diag:
            print(f"- **評值不全**（少於 2 個假設有評值，無法判鑑別性也無法判無訊號——先補矩陣）："
                  f"{', '.join(incomplete_diag)}")
    # 單方來源提示（證據≠來源；open-synthesis）
    if single_src:
        print(f"\n⚠ 單方來源證據（補第二來源前，勿當強 support）：{', '.join(sorted(single_src))}")
    # 0b10 戰術提示
    scores = sorted((stats[h]["score"] for h in active), reverse=True)
    if len(scores) >= 2:
        gap = scores[0] - scores[1]
        if len([s for s in scores if s == scores[0]]) > 1:
            hint = "EMPATE 並頭：去找能『殺死』其中一個領先假設的反證，別加-confirming 證據（Heuer）。"
        elif gap < 3:
            hint = f"領先幅度僅 {round(gap,1)}：一條新證據就可能翻盤，先補鑑別性證據再下結論。"
        else:
            hint = "趨勢明確：但仍以『排除其他假設』為準，confirming 證據幾乎不增加信心（Heuer 核心）。"
    else:
        hint = "只有單一假設：先逼自己再列 2 個備選（Heuer 的反 Confirmation 紀律）。"
    print("\n## 提示\n- " + hint)
    print("\n## 判讀守則（必附）\n- 矩陣是**偵查方向工具**：排名靠後≠排除，可再查；只有 II（實打實反證）才構成排除力。\n- 覆蓋低≠領先：排名靠前可能只是「最沒被查」，對照「覆蓋 N/M」欄確認被查過。\n- 一致性標籤與權重屬 AI/同仁判斷值，引用時標「待人工複核」與判斷人。\n- 單方來源的證據先補第二來源再進矩陣（open-synthesis：證據≠來源，corroborating 要另記）。\n- 同仁彼此評值不同＝意見分歧訊號，寫進報告而非取平均。")


if __name__ == "__main__":
    main()