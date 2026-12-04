class Maze:
    def __init__(self, data):
        self.height = 0
        self.map = set()
        for self.width, line in enumerate(data.strip().splitlines()):
            self.map.update(complex(x, self.width) for x, char in enumerate(line) if char == "#")
            self.height += 1
        self.width += 1


def load(data):
    return Maze(data)


def count(maze):
    tot = 0
    for xy in maze.map:
        x = int(xy.real)
        y = int(xy.imag)
        for size in range(1, min(maze.width - x, maze.height - y)):
            if not complex(x, y + size) in maze.map:
                continue
            if not complex(x + size, y) in maze.map:
                continue
            if not complex(x + size, y + size) in maze.map:
                continue
            tot += 1
    return tot


def count2(maze):
    tot = 0
    print("=========")
    found = set()
    for xy in maze.map:
        x = int(xy.real)
        y = int(xy.imag)
        for size in range(1, min(maze.width - x, maze.height - y)):
            for size2 in range(0, max((maze.width - x), (maze.height - y))):
                if size2 == size == 0:
                    continue
                if not complex(x + size, y + size2) in maze.map:
                    continue
                if not complex(x - size2, y + size) in maze.map:
                    continue
                if not complex(x + size - size2, y + size + size2) in maze.map:
                    continue
                square = frozenset((complex(x, y), complex(x + size, y + size2),
                                    complex(x - size2, y + size), complex(x + size +  size2, y + size + size2)))
                if square in found:
                    continue
                found.add(square)
                tot += 1
    return tot


def solve1(data: str) -> int:
    return count(load(data))


def solve2(data: str) -> int:
    return count2(load(data))


if __name__ == "__main__":
    import os, sys  # noqa: E401
    data = open((sys.argv + [os.path.dirname(__file__) + "/input.txt"])[1]).read()
    print(solve1(data))
    print(solve2(data))
