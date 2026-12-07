from collections import Counter


type Step = str
type Steps = tuple[Step, ...]


WAYPOINTS = "roygbv"
LENGTH = len(WAYPOINTS)
MAPS = {}
MAXS = {}


for waypoint1 in WAYPOINTS:
    pos1 = WAYPOINTS.index(waypoint1)
    for waypoint2 in WAYPOINTS:
        if waypoint1 == waypoint2:
            length = LENGTH
        else:
            pos2 = WAYPOINTS.index(waypoint2)
            if pos2 > pos1:
                length = pos2 - pos1
            else:
                length = LENGTH - pos1 + pos2
        MAPS[waypoint1, waypoint2] = length
    MAXS[waypoint1] = (waypoint1,) + tuple(WAYPOINTS[:pos1][::-1] + WAYPOINTS[pos1 + 1:][::-1])


def load(data: str) -> Steps:
    return tuple(data.strip())


def count_steps(steps: Steps) -> int:
    length: int = 0
    start = WAYPOINTS[0]
    for step in steps:
        length += MAPS[start, step]
        start = step
    return length


def count_steps2(steps: Steps) -> int:
    steps_count = dict(Counter(steps))
    length = 0
    start = step = WAYPOINTS[0]
    while steps_count:
        for step in MAXS[start]:
            try:
                count = steps_count[step]
                if count == 1:
                    del steps_count[step]
                else:
                    steps_count[step] = count - 1
                break
            except KeyError:
                pass
        length += MAPS[start, step]
        start = step
    return length


def solve1(data: str) -> int:
    return count_steps(load(data))


def solve2(data: str) -> int:
    return count_steps2(load(data))


if __name__ == "__main__":
    import os, sys  # noqa: E401
    data = open((sys.argv + [os.path.dirname(__file__) + "/input.txt"])[1]).read()
    print(solve1(data))
    print(solve2(data))
