#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""正體中文 lint——簡體污染回歸 guard。

跑法：python3 tests/test_traditional_lint.py
公開 repo 自稱「正體中文」——本測試掃描 prose（.md/.csv），確認高頻簡體-only 字
（繁簡字形不同者）沒有溜進內文。

為什麼不掃 .py：`scripts/ach_report.py` 的 `is_single_source` 刻意做繁簡雙形比對
（"單" in c or "单" in c、"已佐證"/"已佐证"），那是程式邏輯不是污染；.py 的
正體性由維護時的 opencc 全面掃描把關，不進本 unit test。

字表＝精選高頻簡體-only 字，已排除繁簡同形字（量/解/行/制/估/所/息——這些在正體
內文本來就出現，列进去會誤報）。
"""
import glob
import os
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# 簡體-only 字（繁簡字形不同）。排除繁簡同形：量/解/行/制/估/所/息。
SIMPLIFIED_ONLY = set(
    "门们来个动机构实证据发让说读谁误记录调试运还进连适应选择编写译评价质"
    "风险规则视图释计论讨设验过递复诊断该档齐补东车问题关闭际陆难杂业产导"
    "层简单变错讯资统数类别与书买卖乐众优体当为结场语页显愿护赢爱气学观见触儿权"
)


def _prose_files():
    pats = [os.path.join(ROOT, "**", "*.md"), os.path.join(ROOT, "**", "*.csv")]
    for pat in pats:
        for f in glob.glob(pat, recursive=True):
            rel = os.path.relpath(f, ROOT).replace(os.sep, "/")
            if rel.startswith(".git/") or "/.git/" in rel:
                continue
            yield f, rel


class TestTraditionalLint(unittest.TestCase):
    def test_no_simplified_in_prose(self):
        """prose（.md/.csv）不得含精選簡體-only 字。"""
        bad = {}
        for f, rel in _prose_files():
            with open(f, encoding="utf-8") as fh:
                txt = fh.read()
            found = sorted({c for c in txt if c in SIMPLIFIED_ONLY})
            if found:
                bad[rel] = found
        self.assertEqual(bad, {}, f"偵測到簡體-only 字（應轉正體）：{bad}")

    def test_lint_list_sanity(self):
        """負對照：字表真能抓簡體、且不把繁簡同形字當污染（防 lint 自己壞掉）。"""
        # 這些簡體字必須在表內（抓得到）
        for c in "门们来个动机证说读误记录调试还进选择写译评价质风险规则图释设计验过递诊断该档东车问题关际陆难杂业产导层简单变错讯资统数类与书买卖乐众优体当为结场语页显愿护赢爱气学观见触儿权":
            self.assertIn(c, SIMPLIFIED_ONLY, f"字表漏了簡體字 {c}")
        # 這些繁簡同形字必須不在表內（不誤報）
        for c in "量解行制估所息":
            self.assertNotIn(c, SIMPLIFIED_ONLY, f"字表誤收繁簡同形字 {c}（會誤報正體內文）")


if __name__ == "__main__":
    unittest.main(verbosity=2)