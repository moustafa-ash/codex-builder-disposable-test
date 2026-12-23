import unittest
from titles import valid_title


class TitleTests(unittest.TestCase):
    def test_valid_title(self):
        self.assertTrue(valid_title("Hello"))
        self.assertTrue(valid_title("  Hello  "))

    def test_empty_title(self):
        self.assertFalse(valid_title(""))

    def test_whitespace_only_title(self):
        for value in (" ", "\t", "\n", " \t\n "):
            with self.subTest(value=value):
                self.assertFalse(valid_title(value))


if __name__ == "__main__":
    unittest.main()
