import os
import unittest
day = __import__('day_' + __file__[-5:-3])


class TestDay(unittest.TestCase):
    def setUp(self) -> None:
        self.data = open(os.path.dirname(__file__) + "/input.txt").read()
        self.data_example = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

    def test_part_1(self) -> None:
        self.assertEqual("10185,13797", day.solve1(self.data_example))

    def test_solutions(self) -> None:
        self.assertEqual(day.solve1(self.data), "14381,17240")
        self.assertEqual(day.solve2(self.data), "13215,14202")
