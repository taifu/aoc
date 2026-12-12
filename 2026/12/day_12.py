from collections import defaultdict
from heapq import heappop, heappush
from math import inf


OVEST, NORD, EST, SUD = 'O', 'N', 'E', 'S'


class Room:
    def __init__(self, part):
        label_raw, recursive_raw, mundane_raw = part.split('\n\n')
        self.label = label_raw[1]
        self.recursive, self.mundane = recursive_raw.split('\n'), mundane_raw.split('\n')
        self.size = len(self.mundane[0])
        self.ways = self.explore(self.size, self.mundane)

    def explore(self, size, mundane):
        middle = size // 2
        ports = {OVEST: (0, middle),
                 NORD: (middle, 0),
                 EST: (size - 1, middle),
                 SUD: (middle, size - 1),
                 }
        ways = {}
        for port_start, (x, y) in ports.items():
            seen = {(x, y): 0}
            to_see = [(x, y)]
            while to_see:
                next_to_see = []
                for x, y in to_see:
                    for x1, y1 in ((x + 1, y), (x, y + 1), (x - 1, y), (x, y - 1)):
                        if (x1, y1) in seen:
                            continue
                        if 0 <= x1 < size and 0 <= y1 < size and mundane[y1][x1] == '.':
                            seen[x1, y1] = seen[x, y] + 1
                            next_to_see.append((x1, y1))
                to_see = next_to_see
            for port, xy in ports.items():
                if port != port_start and xy in seen:
                    ways[(port_start, port)] = seen[xy]
        return ways


class Workshop:
    def __init__(self, data):
        self.rooms = {}
        for part in data.strip().split("Room "):
            if part.strip():
                room = Room(part.strip())
                self.rooms[room.label] = room

    def ways(self, label, level, distances={}):
        key = (self, label, level)
        try:
            return distances[key]
        except KeyError:
            pass
        room = self.rooms[label]
        if level == 0:
            result = {((port1, 0), (port2, 0)): dist for (port1, port2), dist in room.ways.items()}
        else:
            m = room.size ** (level - 1)
            figli = {(x, y): self.ways(room.recursive[y][x], level - 1, distances)
                    for y in range(room.size) for x in range(room.size)}
            live = {xy: {a for a, _ in figlio} for xy, figlio in figli.items()}
            graph = defaultdict(list)             # nodo -> [(vicino, costo)]
            border = {}                           # nodo -> porta del blocco padre
            for (x, y), figlio in figli.items():
                for (a, b), d in figlio.items():     # tratti dentro il figlio
                    graph[x, y, a].append(((x, y, b), d))
                for port in live[x, y]:
                    side, i = port
                    node = (x, y, port)
                    # passaggi verso il vicino a est e a sud: 1 passo
                    if side == EST and x + 1 < room.size and (OVEST, i) in live[x + 1, y]:
                        other = (x + 1, y, (OVEST, i))
                        graph[node].append((other, 1))
                        graph[other].append((node, 1))
                    if side == SUD and y + 1 < room.size and (NORD, i) in live[x, y + 1]:
                        other = (x, y + 1, (NORD, i))
                        graph[node].append((other, 1))
                        graph[other].append((node, 1))
                    # porte sul bordo del padre, rinumerate
                    if side == OVEST and x == 0:
                        border[node] = (OVEST, y * m + i)
                    if side == EST and x == room.size - 1:
                        border[node] = (EST, y * m + i)
                    if side == NORD and y == 0:
                        border[node] = (NORD, x * m + i)
                    if side == SUD and y == room.size - 1:
                        border[node] = (SUD, x * m + i)
            result = {}
            # Dijkstra
            for start, port_start in border.items():
                best = {start: 0}
                heap = [(0, start)]
                while heap:
                    d, node = heappop(heap)
                    if d > best[node]:
                        continue
                    for other, w in graph[node]:
                        if d + w < best.get(other, inf):
                            best[other] = d + w
                            heappush(heap, (d + w, other))
                for end, port_end in border.items():
                    if end != start and end in best:
                        result[port_start, port_end] = best[end]
        distances[key] = result
        return result

    def steps(self, expansions=8):
        ways = self.ways('T', expansions + 1)
        return min(d for ((a, _), (b, _)), d in ways.items() if a == OVEST and b == EST)


def solve1(data: str):
    return Workshop(data).steps()


if __name__ == "__main__":
    import os, sys  # noqa: E401
    data = open((sys.argv + [os.path.dirname(__file__) + "/input.txt"])[1]).read()
    print(solve1(data))
