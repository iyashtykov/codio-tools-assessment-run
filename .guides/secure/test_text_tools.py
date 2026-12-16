"""Unit tests for test-unittest-text: one test per function of python/text_tools.py."""
import sys
import unittest

sys.path.insert(0, '/home/codio/workspace/python')
import text_tools  # noqa: E402


class TextToolsTest(unittest.TestCase):
    def test_word_count(self):
        self.assertEqual(text_tools.word_count('one two three'), 3)

    def test_shout(self):
        self.assertEqual(text_tools.shout('hi'), 'HI!')

    def test_reverse(self):
        self.assertEqual(text_tools.reverse('abc'), 'cba')

    def test_is_palindrome(self):
        self.assertTrue(text_tools.is_palindrome('level'))


if __name__ == '__main__':
    unittest.main()
