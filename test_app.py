import unittest
from app import greet, farewell

class TestApp(unittest.TestCase):
    def test_greet(self):
        result = greet("Chinna Anjaneyulu Unnam")
        self.assertIn("Chinna Anjaneyulu Unnam", result)
        self.assertIn("AIDI 2004", result)

    def test_farewell(self):
        result = farewell("Chinna Anjaneyulu Unnam")
        self.assertIn("Chinna Anjaneyulu Unnam", result)

if __name__ == "__main__":
    unittest.main()
