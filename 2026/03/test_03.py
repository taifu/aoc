import os
import unittest
day = __import__('day_' + __file__[-5:-3])


class TestDay(unittest.TestCase):
    def setUp(self) -> None:
        self.data = open(os.path.dirname(__file__) + "/input.txt").read()

    def test_part_1(self) -> None:
        self.assertEqual(5, day.solve1("""#.#.#
.....
#.#.#
.....
#.#.#
"""))
        self.assertEqual(30, day.solve1("""#####
#####
#####
#####
#####
"""))

    def test_part_2(self) -> None:
        self.assertEqual(1, day.solve2("""#...#
.....
.....
.....
#...#
"""))
        self.assertEqual(6, day.solve2("""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""))
        self.assertEqual(5, day.solve2("""#.###
.##.#
##.##
.#.#.
.##.#
"""))
        self.assertEqual(196, day.solve2("""#######
#######
#######
#######
#######
#######
#######
"""))

    def test_solutions(self) -> None:
        self.assertEqual(day.solve1(self.data), 415)
        self.assertEqual(day.solve2(self.data), 2553)
