import os
import unittest
day = __import__('day_' + __file__[-5:-3])


class TestDay(unittest.TestCase):
    def setUp(self) -> None:
        self.data = open(os.path.dirname(__file__) + "/input.txt").read()
        self.data_example = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

    def test_part_1(self) -> None:
        self.assertEqual(186276, day.solve1(self.data_example))

    def test_part_2(self) -> None:
        self.assertEqual(193050, day.solve2(self.data_example))


    def test_solutions(self) -> None:
        self.assertEqual(day.solve1(self.data), 558775350)
        self.assertEqual(day.solve2(self.data), 85599756)
