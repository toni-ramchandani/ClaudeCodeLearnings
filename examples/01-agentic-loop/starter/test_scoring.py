import unittest
from scoring import accuracy

class AccuracyTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(accuracy(3, 4), 75.0)

    def test_empty(self):
        self.assertEqual(accuracy(0, 0), 0.0)

if __name__ == "__main__":
    unittest.main()
