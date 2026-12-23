import unittest
from titles import valid_title

class TitleTests(unittest.TestCase):
    def test_valid_title(self):
        self.assertTrue(valid_title("Hello"))

    def test_empty_title(self):
        self.assertFalse(valid_title(""))

if __name__ == "__main__":
    unittest.main()
