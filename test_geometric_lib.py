
import unittest
import circle
import square


class CircleTestCase(unittest.TestCase):

    def test_area(self):
        self.assertAlmostEqual(circle.area(2), 4 * 3.141592653589793)

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(2), 4 * 3.141592653589793)

    def test_zero_radius(self):
        self.assertEqual(circle.area(0), 0)
        self.assertEqual(circle.perimeter(0), 0)


class SquareTestCase(unittest.TestCase):

    def test_area(self):
        self.assertEqual(square.area(3), 9)

    def test_perimeter(self):
        self.assertEqual(square.perimeter(3), 12)

    def test_zero_side(self):
        self.assertEqual(square.area(0), 0)
        self.assertEqual(square.perimeter(0), 0)


if __name__ == "__main__":
    unittest.main()
