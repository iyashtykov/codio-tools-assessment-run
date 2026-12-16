# Advanced Code Test "test-unittest-text" (Python Unit Test, tests in .guides/secure).
#
# As shipped: 50 points (2 of 4 unit tests pass).
# 100 points: fix reverse and is_palindrome.
# 0 points:   uncomment the next line.
# raise Exception("broken on purpose")


def word_count(text):
    return len(text.split())


def shout(text):
    return text.upper() + "!"


def reverse(text):
    return text  # bug: should be text[::-1]


def is_palindrome(text):
    return False  # bug: should be text == text[::-1]
