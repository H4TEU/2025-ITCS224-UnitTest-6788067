import unittest
from age import categorize_by_age

class TestAgeSubtest(unittest.TestCase):
    def test_child(self):
        for age in range(0,9):
            with self.subTest(age=age):
                print(f"\n{age} is considered as a child.")
                self.assertEqual(categorize_by_age(age), "Child")

if __name__ == "__main__":
    unittest.main(verbosity=2)