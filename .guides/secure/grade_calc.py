#!/usr/bin/env python3
"""Custom grader for test-custom-calc: 25 points per correct function of python/calc.py."""
import sys

sys.path.append('/usr/share/codio/assessments')
sys.path.insert(0, '/home/codio/workspace/python')
from lib.grade import send_partial_v2

CHECKS = [
    ('add', (2, 3), 5),
    ('sub', (7, 4), 3),
    ('mul', (3, 4), 12),
    ('div', (7, 2), 3.5),
]


def main():
    lines = []
    passed = 0
    try:
        import calc
    except BaseException as e:  # SystemExit included: the 0-points case
        lines.append('calc.py failed to load: %s' % e)
        calc = None
    if calc:
        for name, args, expected in CHECKS:
            try:
                got = getattr(calc, name)(*args)
            except Exception as e:
                got = 'error: %s' % e
            ok = got == expected
            passed += ok
            lines.append('%s %s%s = %s' % ('PASS' if ok else 'FAIL', name, args, got))
    grade = round(100 * passed / len(CHECKS))
    lines.append('%d of %d checks passed' % (passed, len(CHECKS)))
    res = send_partial_v2(grade, '\n'.join(lines))
    sys.exit(0 if res else 1)


main()
