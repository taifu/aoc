import os
import unittest
day = __import__('day_' + __file__[-5:-3])


class TestDay(unittest.TestCase):
    def setUp(self) -> None:
        self.data = open(os.path.dirname(__file__) + "/input.txt").read()
        self.data_example = """Seed: abcde
Password start: 60
Password length: 8
"""

    def test_part_1(self) -> None:
        self.assertEqual("dceacbed", day.solve1(self.data_example))

    def test_part_2(self) -> None:
        self.assertEqual("edebcaac", day.solve2(self.data_example))

    def test_solutions(self) -> None:
        self.assertEqual(day.solve1(self.data), "tpnvcjwbjtbvcjtp")
        self.assertEqual(day.solve2(self.data), "vbtjwbpnjcjwbpnv")
