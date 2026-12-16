#!/usr/bin/env python3
"""Custom grader for test-r-stats: 25 points per correct function of r/stats.R (runs Rscript)."""
import subprocess
import sys

sys.path.append('/usr/share/codio/assessments')
from lib.grade import send_partial_v2

CHECKS = [
    ('my_sum(c(1, 2, 3, 4))', '10'),
    ('my_max(c(3, 9, 2))', '9'),
    ('my_mean(c(2, 4, 6))', '4'),
    ('my_range(c(3, 9, 2))', '7'),
]


def r_eval(expr):
    code = 'source("/home/codio/workspace/r/stats.R"); cat(%s)' % expr
    p = subprocess.run(['Rscript', '-e', code], capture_output=True, text=True, timeout=60)
    if p.returncode != 0:
        return 'error: %s' % (p.stderr.strip().splitlines() or ['Rscript failed'])[-1]
    return p.stdout.strip()


def main():
    lines = []
    passed = 0
    for expr, expected in CHECKS:
        try:
            got = r_eval(expr)
        except FileNotFoundError:
            got = 'error: Rscript not found (use the RStudio stack)'
        ok = got == expected
        passed += ok
        lines.append('%s %s = %s' % ('PASS' if ok else 'FAIL', expr, got))
    grade = round(100 * passed / len(CHECKS))
    lines.append('%d of %d checks passed' % (passed, len(CHECKS)))
    res = send_partial_v2(grade, '\n'.join(lines))
    sys.exit(0 if res else 1)


main()
