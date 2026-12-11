import operator


INF = float('inf')


class Instruction:
    def __init__(self, line):
        expr, _, cond = line.partition(' if ')
        a, op, b = expr.split(' = ')[1].split(' ')
        if a == 'acc':
            self.sign, self.x = 1, int(b) if op == '+' else -int(b)
        else:
            self.sign, self.x = -1, int(a)
        if cond:
            _, cmp, y = cond.split(' ')
            self.lo, self.hi = (-INF, int(y) - 1) if cmp == '<' else (int(y) + 1, INF)
        else:
            self.lo, self.hi = -INF, INF

    def operate(self, acc):
        if self.lo <= acc <= self.hi:
            return self.sign * acc + self.x
        return acc

    def intersect(self, a, b, c, d):
        low, high = max(a, c), min(b, d)
        return [(low, high)] if low <= high else []

    def inverse(self, intervals):
        result = []
        for a, b in intervals:
            result += self.intersect(a, b, -INF, self.lo - 1)
            result += self.intersect(a, b, self.hi + 1, INF)
            p, q = sorted((self.sign * (a - self.x), self.sign * (b - self.x)))
            result += self.intersect(p, q, self.lo, self.hi)
        return result


class Accumulator:
    def __init__(self, data):
        self.instructions = [Instruction(line) for line in data.strip().splitlines()]

    def calculate(self, start):
        for instruction in self.instructions:
            start = instruction.operate(start)
        return start

    def merge(self, intervals):
        new_intervals = []
        for low, high in sorted(intervals):
            if new_intervals and low <= new_intervals[-1][1] + 1:
                new_intervals[-1][1] = max(new_intervals[-1][1], high)
            else:
                new_intervals.append([low, high])
        return new_intervals

    def inverse(self, end):
        intervals = [[end, end]]
        for instruction in self.instructions[::-1]:
            intervals = self.merge(instruction.inverse(intervals))
        return sum((high - low + 1) for low, high in intervals)


def load(data: str) -> Accumulator:
    return Accumulator(data)


def solve1(data: str) -> int:
    return load(data).calculate(2026)


def solve2(data: str) -> int:
    return load(data).inverse(2026)


if __name__ == "__main__":
    import os, sys  # noqa: E401
    data = open((sys.argv + [os.path.dirname(__file__) + "/input.txt"])[1]).read()
    print(solve1(data))
    print(solve2(data))
