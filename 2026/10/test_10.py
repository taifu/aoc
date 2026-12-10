import os
import unittest
day = __import__('day_' + __file__[-5:-3])


class TestDay(unittest.TestCase):
    def setUp(self) -> None:
        self.data = open(os.path.dirname(__file__) + "/input.txt").read()
        self.data_example = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""

    def test_part_1(self) -> None:
        self.assertEqual(48384, day.solve1(self.data_example))

    def test_part_2(self) -> None:
        self.assertEqual(21*16*34, day.solve2(self.data_example))

    def test_part2_b(self) -> None:
        self.assertEqual(5, day.solve2("""########
##.#..@#
#@S#S.##
########
"""))

    def _test_solutions(self) -> None:
        self.assertEqual(day.solve1(self.data), 40356020224)
        self.assertEqual(day.solve2(self.data), 775617024)
