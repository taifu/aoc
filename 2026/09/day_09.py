OBS, DAM, VER, HOR, UPL, UPR, DOL, DOR = tuple("#.|-F7LJ")
TIMES = {
        VER: 2,
        HOR: 3,
        UPL: 5,
        UPR: 7,
        DOL: 11,
        DOR: 13,
        }


class Grid:
    def __init__(self, data):
        self.grid = {}
        for y, line in enumerate(data.strip().splitlines()):
            self.size = len(line)
            for x, char in enumerate(line):
                self.grid[x, y] = char
        self.fill()

    def print(self, grid):
        print()
        for y in range(self.size):
            line = ""
            for x in range(self.size):
                line += grid[x, y]
            print(line)
        print()

    def open(self, grid, x, y, dx, dy, open_dam=True):
        other_pos = grid.get((x + dx, y + dy), OBS)
        # bottom
        if (dx, dy) == (0, 1):
            return other_pos in (VER, DOL, DOR) + ((DAM,) if open_dam else ())
        # top
        elif (dx, dy) == (0, -1):
            return other_pos in (VER, UPL, UPR) + ((DAM,) if open_dam else ())
        # left
        elif (dx, dy) == (-1, 0):
            return other_pos in (HOR, UPL, DOL) + ((DAM,) if open_dam else ())
        # right
        elif (dx, dy) == (1, 0):
            return other_pos in (HOR, UPR, DOR) + ((DAM,) if open_dam else ())
        raise Exception("Error open")

    def fill(self):
        new_grid = self.grid.copy()
        while True:
            filled = 0
            for y in range(self.size):
                for x in range(self.size):
                    #if (x, y) == (1, 5):
                        #import pdb; pdb.set_trace()
                    pos = new_pos = new_grid[x, y]
                    if pos == DAM:
                        for open_dam in (True, False):
                            op_rig = self.open(new_grid, x, y, 1, 0, open_dam)
                            op_lef = self.open(new_grid, x, y, -1, 0, open_dam)
                            op_top = self.open(new_grid, x, y, 0, -1, open_dam)
                            op_bot = self.open(new_grid, x, y, 0, 1, open_dam)
                            if sum(1 for op in (op_rig, op_lef, op_top, op_bot) if op) == 2:
                                new_pos = {
                                        (False, False, True, True): UPR,
                                        (False, True, False, True): HOR,
                                        (False, True, True, False): UPL,
                                        (True, False, False, True): DOR,
                                        (True, False, True, False): VER,
                                        (True, True, False, False): DOL,
                                        }[op_top, op_rig, op_bot, op_lef]
                                break
                    if pos != new_pos:
                        new_grid[x, y] = new_pos
                        filled += 1
            if filled == 0:
                break
        self.new_grid = new_grid

    def time(self):
        total = 0
        for x in range(self.size):
            for y in range(self.size):
                try:
                    total += TIMES[self.new_grid[x, y]] * (1 + x * 1000 + y)
                except KeyError:
                    pass
        return total


SHAPE_DIRS = {
        VER: ((0, -1), (0, 1)),
        HOR: ((-1, 0), (1, 0)),
        UPL: ((1, 0), (0, 1)),
        UPR: ((-1, 0), (0, 1)),
        DOL: ((0, -1), (1, 0)),
        DOR: ((0, -1), (-1, 0)),
        }


class Loop(Grid):
    def __init__(self, data: str):
        self.blocked: set[frozenset[tuple[int, int]]] = set()
        super().__init__(data)
        self.other = {pos: pos for pos, char in self.grid.items() if char != OBS}
        self.joined: set[frozenset[tuple[int, int]]] = set()
        while True:
            blocked = len(self.blocked)
            for (x, y), char in self.new_grid.items():
                for dx, dy in SHAPE_DIRS.get(char, ()):
                    self.join(frozenset(((x, y), (x + dx, y + dy))))
            if len(self.blocked) == blocked:
                break
            self.grid = self.new_grid
            self.fill()

    def open(self, grid, x, y, dx, dy, open_dam=True):
        if frozenset(((x, y), (x + dx, y + dy))) in self.blocked:
            return False
        return super().open(grid, x, y, dx, dy, open_dam)

    def join(self, edge):
        if edge in self.joined:
            return
        self.joined.add(edge)
        a, b = edge
        p, q = self.other[a], self.other[b]
        self.other[p], self.other[q] = q, p
        closing = frozenset((p, q))
        if len(self.joined) < len(self.other) - 1 and closing != edge:
            self.blocked.add(closing)


def solve1(data: str):
    return Grid(data).time()

def solve2(data: str) -> int:
    return Loop(data).time()


if __name__ == "__main__":
    import os, sys  # noqa: E401
    data = open((sys.argv + [os.path.dirname(__file__) + "/input.txt"])[1]).read()
    print(solve1(data))
    print(solve2(data))
