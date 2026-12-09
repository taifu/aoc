import os
import unittest
day = __import__('day_' + __file__[-5:-3])


class TestDay(unittest.TestCase):
    def setUp(self) -> None:
        self.data = open(os.path.dirname(__file__) + "/input.txt").read()
        self.data_example = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""
        self.data_example_2 = """...#..
......
F...F.
L..7..
......
...#..
"""

    def test_part_1(self) -> None:
        self.assertEqual(1853455, day.solve1(self.data_example))

    def test_part_2(self) -> None:
        self.assertEqual(2663193, day.solve2(self.data_example))

    def test_solutions(self) -> None:
        self.assertEqual(day.solve1(self.data), 8037864807)
        self.assertEqual(day.solve2(self.data), 8717485859)
