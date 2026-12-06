import os
import unittest
day = __import__('day_' + __file__[-5:-3])


class TestDay(unittest.TestCase):
    def setUp(self) -> None:
        self.data = open(os.path.dirname(__file__) + "/input.txt").read()
        self.data_example = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

    def test_part_1(self) -> None:
        self.assertEqual(6, day.solve1(self.data_example))

    def test_part_2(self) -> None:
        self.assertEqual("12,22", day.solve2(self.data_example, {1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7))

    def test_overlap(self) -> None:
        grid = day.Grid(self.data_example)
        with self.assertRaises(day.Overlap):
            grid.place(99, 1, 1)
        with self.assertRaises(day.Overlap):
            grid.place(6, 5, 5)

    def test_solutions(self) -> None:
        self.assertEqual(day.solve1(self.data), 680)
        self.assertEqual(day.solve2(self.data), "31,49")
