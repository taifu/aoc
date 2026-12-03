import os
import unittest
day = __import__('day_' + __file__[-5:-3])


class TestDay(unittest.TestCase):
    def setUp(self) -> None:
        self.data = open(os.path.dirname(__file__) + "/input.txt").read()
        self.data_example = "obbvb"

    def test_part_1(self) -> None:
        self.assertEqual(11, day.solve1("roygbv"))
        self.assertEqual(30, day.solve1("vbgyor"))
        self.assertEqual(35, day.solve1("vvvvvv"))

    def test_part_2(self) -> None:
        self.assertEqual(32, day.solve2("rybryb"))
        self.assertEqual(33, day.solve2("vrvbvg"))
        self.assertEqual(55, day.solve2("groovyyoyo"))
        self.assertEqual(103, day.solve2("roygbvroygbvroygbv"))


    def test_solutions(self) -> None:
        self.assertEqual(day.solve1(self.data), 3411)
        self.assertEqual(day.solve2(self.data), 5623)
