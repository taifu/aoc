from math import isqrt


class Overlap(Exception):
    pass


class Grid:
    def __init__(self, data):
        self.links = {}
        for item in data.split():
            light, others = item.split('-')
            for other in others.split(','):
                self.links.setdefault(int(light), set()).add(int(other))
                self.links.setdefault(int(other), set()).add(int(light))
        self.size = isqrt(len(self.links))
        if self.size * self.size != len(self.links):
            raise Exception(f"{len(self.links)} luci non formano un quadrato")
        self.cells = {}
        self.positions = {}
        self.unfold()
        self.check()

    def place(self, light, row, col):
        if (row, col) in self.cells:
            raise Overlap(f"Luce {light} sovrapposta a {self.cells[row, col]} in {row},{col}")
        if light in self.positions:
            raise Overlap(f"Luce {light} già in {self.positions[light]}, non può andare in {row},{col}")
        self.cells[row, col] = light
        self.positions[light] = (row, col)

    def border_next(self, light):
        candidates = [other for other in self.links[light]
                      if other not in self.positions and len(self.links[other]) < 4]
        if len(candidates) != 1:
            raise Exception(f"Bordo ambiguo dopo la luce {light}: {candidates}")
        return candidates[0]

    def unfold(self):
        corner = min(light for light, others in self.links.items() if len(others) == 2)
        self.place(corner, 0, 0)
        right, down = sorted(self.links[corner])
        self.place(right, 0, 1)
        self.place(down, 1, 0)
        for pos in range(2, self.size):
            self.place(self.border_next(self.cells[0, pos - 1]), 0, pos)
            self.place(self.border_next(self.cells[pos - 1, 0]), pos, 0)
        for row in range(1, self.size):
            for col in range(1, self.size):
                up, left = self.cells[row - 1, col], self.cells[row, col - 1]
                candidates = (self.links[up] & self.links[left]) - {self.cells[row - 1, col - 1]}
                if len(candidates) != 1:
                    raise Exception(f"Luce in {row},{col} non determinata: {candidates}")
                self.place(candidates.pop(), row, col)

    def check(self):
        for light, others in self.links.items():
            row, col = self.positions[light]
            for other in others:
                other_row, other_col = self.positions[other]
                if abs(row - other_row) + abs(col - other_col) != 1:
                    raise Exception(f"Luci {light} e {other} non a distanza 1")

    def orient(self, anchors):
        for swap in (False, True):
            for sign_x in (1, -1):
                for sign_y in (1, -1):
                    def turn(light):
                        row, col = self.positions[light]
                        if swap:
                            row, col = col, row
                        return sign_x * row, sign_y * col
                    first, (x, y) = next(iter(anchors.items()))
                    turned_x, turned_y = turn(first)
                    shift_x, shift_y = x - turned_x, y - turned_y
                    def locate(light):
                        turned_x, turned_y = turn(light)
                        return turned_x + shift_x, turned_y + shift_y
                    if all(locate(light) == position for light, position in anchors.items()):
                        return locate
        raise Exception(f"Nessun orientamento per {anchors}")

    @property
    def middle(self):
        return self.cells[self.size // 2, self.size // 2]

    def __str__(self):
        width = len(str(max(self.links)))
        lines = []
        for row in range(self.size):
            if row:
                lines.append(' ' * (width - 1) + '|' + (' ' * (width + 1) + '|') * (self.size - 1))
            lines.append('--'.join(str(self.cells[row, col]).rjust(width) for col in range(self.size)))
        return '\n'.join(lines)


ANCHORS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}


def solve1(data: str) -> int:
    return Grid(data).middle


def solve2(data: str, anchors=ANCHORS, light=2026) -> str:
    return '%d,%d' % Grid(data).orient(anchors)(light)


if __name__ == "__main__":
    import os, sys  # noqa: E401
    data = open((sys.argv + [os.path.dirname(__file__) + "/input.txt"])[1]).read()
    grid = Grid(data)
    print(grid)
    print(grid.middle)
    print(solve2(data))
