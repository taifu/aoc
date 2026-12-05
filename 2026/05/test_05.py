import os
import unittest
day = __import__('day_' + __file__[-5:-3])


class TestDay(unittest.TestCase):
    def setUp(self) -> None:
        self.data = open(os.path.dirname(__file__) + "/input.txt").read()
        self.data_example = "[9] [*9] [/2] [1->9] [oct] [bksp]\n"

    def test_part_1(self) -> None:
        self.assertEqual(4268, day.solve1(self.data_example))

    def test_part_2(self) -> None:
        self.assertEqual(35332647, day.solve2(self.data_example))

    def test_solutions(self) -> None:
        self.assertEqual(day.solve1(self.data), 23141)
        self.assertEqual(day.solve2(self.data), 40354128)
