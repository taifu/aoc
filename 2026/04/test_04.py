import os
import unittest
day = __import__('day_' + __file__[-5:-3])


class TestDay(unittest.TestCase):
    def setUp(self) -> None:
        self.data = open(os.path.dirname(__file__) + "/input.txt").read()
        self.data_example = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""
        self.data_example_2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""


    def test_part_1(self) -> None:
        self.assertEqual(16, day.solve1(self.data_example))

    def _test_part_2(self) -> None:
        self.assertEqual(16, day.solve2(self.data_example_2))

    def test_solutions(self) -> None:
        self.assertEqual(day.solve1(self.data), 8221)
        self.assertEqual(day.solve2(self.data), 1837)
