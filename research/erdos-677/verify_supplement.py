#!/usr/bin/env python3
"""Consistency and finite arithmetic checks for the addendum; Python 3.10+.

Run alongside the main note and its verifier. These exact tests do not verify
the external analytic theorems or prove an effective threshold.
"""
from fractions import Fraction as Q
from math import ceil, floor
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def require(condition, *context):
    if not condition:
        raise AssertionError(context)


def check_text():
    en, zh = [(ROOT / f"supplement.{language}.md").read_text(encoding="utf-8")
              for language in ("en", "zh-CN")]
    displays = lambda s: re.findall(r"\$\$(.*?)\$\$", s, re.S)
    tags = lambda s: re.findall(r"\\tag\{([^{}]+)\}", s)
    require(displays(en) == displays(zh) and len(displays(en)) == 12, "display mismatch")
    require(tags(en) == tags(zh) == [f"A{i}" for i in range(1, 7)], "equation labels")
    require(en.count("$$") == zh.count("$$") == 24, "display delimiters")
    for text in (en, zh):
        for local_path in re.findall(r"\]\(([^):]+\.md)\)", text):
            require((ROOT / local_path).is_file(), "missing local link", local_path)
    print("PASS: 12 identical bilingual displays, labels A1–A6 and local links.")


def check_arithmetic():
    # Check exact constant relations, not floating-point approximations.
    c0, c1, c2, c3, c4 = Q(1,24), Q(63,64), Q(15,16), Q(3,4), Q(1,64)
    require(0 < c0 < 1 and 0 < c3 < c2 < c2 + c4 < c1 < 1)
    require(1 - Q(1,64) == c1 and 1 - Q(1,12) + Q(1,48) == c2)
    require(Q(1,6) - 1 <= -c3 and Q(3,2)/72 == Q(1,48))
    require(67*c0 <= 3 and 3**3 * 2**2 == 108)
    require(1 - 10 + 5 == -4 and 1 + Q(3,2)*5 == Q(17,2) < Q(40,2))
    # Rational sweep includes critical integer and non-integer rounding cases.
    count = 0
    for i in range(128, 38401):
        w = Q(i, 384)  # 1/3 through 100 in steps of 1/384.
        d, lo, hi = ceil(64*w), ceil(6*w), floor(12*w)
        require(2 <= lo <= hi <= d <= 67*w, w, "orders")
        require(hi - lo + 1 >= 6*w - 1 >= 3*w >= d*c0, w, "count")
        require(w - d - 1 <= -c1*(d+1), w, "highest derivative")
        # Both lower and upper exponent inequalities are affine in j;
        # checking the two endpoints covers every intermediate derivative.
        for j in (lo, hi):
            require(w - j - Q(j+1,72) >= -c2*j, w, j, "lower bound")
            require(w - j <= -c3*j, w, j, "upper bound")
        count += 1
    print(f"PASS: exact exponent comparisons and {count:,} rational rounding cases.")
    print("Finite checks only. The addendum gives the proof for real w and the analytic argument.")


if __name__ == "__main__":
    check_text()
    check_arithmetic()
