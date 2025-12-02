import unittest
from calculator import add, subtract, multiply, divide, square
 
class TestCalculator(unittest.TestCase):
 
    def test_add(self):
        self.assertEqual(add(5, 3), 8)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(-5, -3), -8)
 
    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(3, 5), -2)
        self.assertEqual(subtract(-5, -3), -2)
 
    def test_multiply(self):
        self.assertEqual(multiply(5, 3), 15)
        self.assertEqual(multiply(-5, 3), -15)
        self.assertEqual(multiply(-5, -3), 15)
 
    def test_divide(self):
        self.assertEqual(divide(6, 3), 2)
        self.assertAlmostEqual(divide(7, 2), 3.5)
        with self.assertRaises(ValueError):
            divide(5, 0)

    def test_square(self):
        self.assertEqual(square(5), 25)
        self.assertEqual(square(-5), 25)
        self.assertEqual(square(0), 0)

if __name__ == '__main__':
    unittest.main()
