#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ach_report.py 測試——驗證五級計分／Heuer 排名／無訊號偵測／邊界情況。

跑法：python3 tests/test_ach_report.py
這些測試守護 skill 的核心計分正確性；改 engine 時必須全綠。
"""
import csv, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, os.pardir, "scripts", "ach_report.py")


def run(hyps, evals, top=3):
    """寫兩份 CSV 到暫態目錄、跑 ach_report.py，回 (returncode, stdout)。"""
    d = tempfile.mkdtemp()
    hp = os.path.join(d, "h.csv")
    ep = os.path.join(d, "e.csv")
    with open(hp, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["假設ID", "假設名稱", "狀態"])
        w.writerows(hyps)
    with open(ep, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["證據UID", "證據摘要", "假設ID", "一致性", "權重"])
        w.writerows(evals)
    r = subprocess.run(
        [sys.executable, SCRIPT, "--hypotheses", hp, "--evaluations", ep, "--top", str(top)],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    return r.returncode, r.stdout


class TestAchReport(unittest.TestCase):
    def test_ranking_fewest_disconfirmations_first(self):
        """Heuer 核心：反證（II）最少者領先，不是支援最多者。"""
        hyps = [["H1", "單因說", "active"], ["H2", "結構說", "active"]]
        evals = [
            ["E1", "關鍵證據", "H1", "II", 3],  # 反證 H1
            ["E1", "關鍵證據", "H2", "C", 3],   # 相容 H2
            ["E2", "次要證據", "H1", "C", 3],
            ["E2", "次要證據", "H2", "N", 3],
        ]
        rc, out = run(hyps, evals)
        self.assertEqual(rc, 0)
        # H2 反證 0 < H1 反證 1 → H2 應排在前
        self.assertLess(out.index("**H2**"), out.index("**H1**"))

    def test_ranking_refsum_beats_ii_count(self):
        """F1 迴歸：一條 II（REF-sum −2）應領先三條 I（REF-sum −3），
        而非舊 (ii,i) 字典序因 H2 沒有 II 就把 H2 排前面。"""
        hyps = [["H1", "a", "active"], ["H2", "b", "active"]]
        evals = [
            ["E1", "x", "H1", "II", 3],   # H1：一條 II → REF-sum −2
            ["E2", "x", "H2", "I", 3],    # H2：三條 I → REF-sum −3
            ["E3", "x", "H2", "I", 3],
            ["E4", "x", "H2", "I", 3],
        ]
        rc, out = run(hyps, evals)
        self.assertEqual(rc, 0)
        # H1 REF-sum −2 > H2 −3 → H1 應領先（舊 bug 會把 H2 排前）
        self.assertLess(out.index("**H1**"), out.index("**H2**"))

    def test_no_signal_evidence_flagged(self):
        """對所有假設都相容（變異數 0）的證據＝無訊號，不得當支持理由。"""
        hyps = [["H1", "a", "active"], ["H2", "b", "active"]]
        evals = [
            ["E1", "全相容證據", "H1", "C", 3],
            ["E1", "全相容證據", "H2", "C", 3],
            ["E2", "分歧證據", "H1", "II", 3],
            ["E2", "分歧證據", "H2", "C", 3],
        ]
        rc, out = run(hyps, evals)
        self.assertEqual(rc, 0)
        self.assertIn("無訊號", out)
        # E1（全相容）應被標為無訊號
        self.assertIn("E1", out)

    def test_empty_input_message(self):
        """空輸入不應該崩，給友善提示。"""
        rc, out = run([["H1", "a", "active"]], [])
        self.assertEqual(rc, 0)
        self.assertIn("空", out)

    def test_matrix_and_sections_rendered(self):
        """矩陣＋排名＋判讀守則三個區塊都要渲染。"""
        hyps = [["H1", "a", "active"], ["H2", "b", "active"]]
        evals = [["E1", "x", "H1", "C", 3], ["E1", "x", "H2", "I", 3]]
        rc, out = run(hyps, evals)
        self.assertEqual(rc, 0)
        self.assertIn("ACH 假設×證據矩陣", out)
        self.assertIn("排名", out)
        self.assertIn("判讀守則", out)

    def test_weight_clamped(self):
        """權重超出 1-5 範圍時 clamp，不崩潰。"""
        hyps = [["H1", "a", "active"], ["H2", "b", "active"]]
        evals = [["E1", "x", "H1", "C", 99], ["E1", "x", "H2", "I", 3]]
        rc, out = run(hyps, evals)
        self.assertEqual(rc, 0)

    def test_consistency_chinese_mapping(self):
        """中文一致性標籤（反證→II、相容→C）正確對應並影響排名。"""
        hyps = [["H1", "a", "active"], ["H2", "b", "active"]]
        evals = [["E1", "x", "H1", "反證", 3], ["E1", "x", "H2", "相容", 3]]
        rc, out = run(hyps, evals)
        self.assertEqual(rc, 0)
        # H1 有反證 → 排 H2 之後
        self.assertLess(out.index("**H2**"), out.index("**H1**"))

    def test_single_hypothesis_hint(self):
        """單一假設時提示「再列備選」（Heuer 反確認紀律）。"""
        hyps = [["H1", "a", "active"]]
        evals = [["E1", "x", "H1", "C", 3]]
        rc, out = run(hyps, evals)
        self.assertEqual(rc, 0)
        self.assertIn("單一假設", out)

    def test_orphan_hypothesis_warning(self):
        """證據引用未登記的假設ID（H99）→ 孤兒警告，不靜默遺失（操作員 F3）。"""
        hyps = [["H1", "a", "active"], ["H2", "b", "active"]]
        evals = [["E1", "x", "H1", "C", 3], ["E2", "孤兒", "H99", "C", 3]]
        rc, out = run(hyps, evals)
        self.assertEqual(rc, 0)
        self.assertIn("孤兒假設ID", out)
        self.assertIn("H99", out)

    def test_ruled_out_excluded_from_ranking(self):
        """ruled-out 假設進「已排除區」、不參與領先競爭（操作員 F4）。"""
        hyps = [["H1", "a", "active"], ["H2", "b", "ruled-out"], ["H3", "c", "active"]]
        evals = [
            ["E1", "x", "H1", "II", 3],
            ["E2", "x", "H3", "C", 3],
            # H2 只有一條弱反證，若參與排名會因 ref 輕而領先——但它是 ruled-out
            ["E3", "x", "H2", "I", 3],
        ]
        rc, out = run(hyps, evals)
        self.assertEqual(rc, 0)
        self.assertIn("已排除區", out)
        # H2 出現在已排除區，不在主要排名行（主要排名以「1. **」開頭）
        rank_section = out.split("## 已排除區")[0]
        self.assertNotIn("**H2**", rank_section.split("## 排名")[1])

    def test_incomplete_evaluation_not_called_no_signal(self):
        """只對 1 個假設評過的證據＝評值不全，不得標無訊號也不標鑑別性（操作員 F6／Devil F4）。"""
        hyps = [["H1", "a", "active"], ["H2", "b", "active"]]
        evals = [
            ["E1", "只評H1", "H1", "C", 3],   # 只有 H1 → 評值不全
            ["E2", "分歧", "H1", "II", 3], ["E2", "分歧", "H2", "C", 3],
        ]
        rc, out = run(hyps, evals)
        self.assertEqual(rc, 0)
        self.assertIn("評值不全", out)
        self.assertIn("E1", out)

    def test_single_source_warning(self):
        """佐證狀態＝單方的證據 → 提示補第二來源（open-synthesis 證據≠來源）。"""
        hyps = [["H1", "a", "active"], ["H2", "b", "active"]]
        evals = [["E1", "x", "H1", "C", 3], ["E1", "x", "H2", "I", 3]]
        # 用含佐證欄的 CSV 直接測（run() 預設欄沒有佐證狀態）
        d = tempfile.mkdtemp()
        hp = os.path.join(d, "h.csv"); ep = os.path.join(d, "e.csv")
        with open(hp, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerow(["假設ID", "假設名稱", "狀態"]); w.writerows(hyps)
        with open(ep, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["證據UID", "證據摘要", "假設ID", "一致性", "權重", "佐證狀態"])
            w.writerow(["E1", "單方傳聞", "H1", "I", 4, "單方"])
            w.writerow(["E1", "單方傳聞", "H2", "C", 4, "已佐證"])
        r = subprocess.run([sys.executable, SCRIPT, "--hypotheses", hp, "--evaluations", ep],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        self.assertEqual(r.returncode, 0)
        self.assertIn("單方來源", r.stdout)
        self.assertIn("E1", r.stdout)

    def test_zero_coverage_leader_warning(self):
        """零證據假設排領先時 → 覆蓋警告「可能只是最沒被查」（Devil F2）。"""
        hyps = [["H1", "a", "active"], ["H2", "b", "active"], ["H3", "c", "active"]]
        evals = [["E1", "x", "H1", "II", 3], ["E1", "x", "H2", "II", 3]]
        # H1/H2 都有反證（ref −2）；H3 零證據（ref 0）→ H3 領先但覆蓋 0
        rc, out = run(hyps, evals)
        self.assertEqual(rc, 0)
        self.assertIn("最沒被查", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
