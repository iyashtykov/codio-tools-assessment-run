import sys

# Standard Code Test "code-output-compare-sum".
# Prints the sum of the numbers given as arguments, e.g. `python3 python/sum_numbers.py 1 2` -> 3.
#
# As shipped: 50 points (2 of 4 cases pass, negative numbers are skipped).
# 100 points: remove `if n > 0` below.
# 0 points:   uncomment the next line.
# raise SystemExit("broken on purpose")

numbers = [int(a) for a in sys.argv[1:]]
print(sum(n for n in numbers if n > 0))
