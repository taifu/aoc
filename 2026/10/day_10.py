import heapq
from collections import deque
from math import prod


class Zone:
    def __init__(self, lines, pos0, pos1):
        self.grid = {}
        for y, line in enumerate(lines):
            for x, char in enumerate(line[pos0:pos1]):
                self.grid[x, y] = char
                if char == '@':
                    self.robot = (x, y)
                elif char == 'S':
                    self.shelter = (x, y)


class Region:
    def __init__(self, lines):
        lines = lines.split('\n')
        splits = [0]
        for pos in range(len(lines[0]) - 1):
            if all(line[pos + 1] == '#' for line in lines):
                splits.append(pos + 1)
        self.zones = [Zone(lines, pos0, pos1) for pos0, pos1 in zip(splits, splits[1:])]

    @staticmethod
    def calcola_distanze_da_shelter(zone):
        coda = deque((zone.shelter,))
        dist = {p: 0 for p in coda}
        while coda:
            x, y = coda.popleft()
            for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
                v = (x + dx, y + dy)
                if v not in dist and zone.grid.get(v, '#') != '#':
                    dist[v] = dist[(x, y)] + 1
                    coda.append(v)
        return dist

    def all_steps(self) -> int:
        distanze_da_shelter = [self.calcola_distanze_da_shelter(zone) for zone in self.zones]

        def h(stato):
            return max(distanze_da_shelter[n][p] for n, p in enumerate(stato))

        start = tuple(zone.robot for zone in self.zones)

        coda = [(h(start), 0, start)]
        migliore = {start: 0}

        while coda:
            _, dist, robot = heapq.heappop(coda)
            if dist > migliore[robot]:
                continue  # voce vecchia: questo stato l'ho già raggiunto con meno passi
            if all(self.zones[n].shelter == p for n, p in enumerate(robot)):
                return dist
            for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
                nuovo = tuple(
                    (x + dx, y + dy) if self.zones[n].grid.get((x + dx, y + dy), '#') != '#' else (x, y)
                    for n, (x, y) in enumerate(robot)
                )
                if dist + 1 < migliore.get(nuovo, float('inf')):
                # test_part2_b così fallisce
                # if nuovo not in migliore:
                    migliore[nuovo] = dist + 1
                    heapq.heappush(coda, (dist + 1 + h(nuovo), dist + 1, nuovo))
        return -1

    def steps(self, zone):
        coda = deque([(zone.robot,) + (0,)])
        visitati = {zone.robot}

        while coda:
            (x, y), dist = coda.popleft()
            if zone.shelter == (x, y):
                return dist
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                vicino = (x + dx, y + dy)
                if vicino not in visitati and zone.grid.get(vicino, '#') != '#':
                    visitati.add(vicino)
                    coda.append((vicino, dist + 1))
        return 0

    def instructions(self, part2=False):
        if part2:
            return self.all_steps()
        return sum(self.steps(zone) for zone in self.zones)


class Regions:
    def __init__(self, data):
        self.regions = [Region(lines) for lines in data.strip().split('\n\n')]

    def instructions(self, part2=False):
        return prod(region.instructions(part2) for region in self.regions)


def solve1(data: str):
    return Regions(data).instructions()

def solve2(data: str) -> int:
    return Regions(data).instructions(part2=True)


if __name__ == "__main__":
    import os, sys  # noqa: E401
    data = open((sys.argv + [os.path.dirname(__file__) + "/input.txt"])[1]).read()
    print(solve1(data))
    print(solve2(data))
