# Advanced Code Test "test-custom-calc" (custom grading script in .guides/secure).
#
# As shipped: 50 points (add and sub are right, mul and div are wrong).
# 100 points: fix mul and div.
# 0 points:   uncomment the next line.
# raise Exception("broken on purpose")


def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a + b  # bug: should be a * b


def div(a, b):
    return a // b  # bug: should be a / b
