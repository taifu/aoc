from collections import Counter
from math import prod


type ID = int
type IDs = tuple[ID, ...]


def load(data: str) -> IDs:
    return tuple(int(line) for line in data.splitlines())


def count(ids: IDs, part: int = 1) -> int:
    c = Counter(ids)
    if part == 2:
        return prod(n[0] for n in sorted((n for n in c.most_common()), key=lambda x:x[1])[:3])
    return prod(sorted(n[0] for n in c.most_common()[:3]))


def solve1(data: str) -> int:
    return count(load(data))


def solve2(data: str) -> int:
    return count(load(data), part=2)


if __name__ == "__main__":
    import os, sys  # noqa: E401
    data = open((sys.argv + [os.path.dirname(__file__) + "/input.txt"])[1]).read()
    print(solve1(data))
    print(solve2(data))
