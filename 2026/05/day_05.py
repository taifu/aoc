from collections import deque


class Button:
    def __init__(self, data):
        self.part = data[1:-1]
        if self.part.isdigit():
            self.op = lambda x: int(str(x) + self.part)
        elif self.part == 'oct':
            self.op = lambda x: int(oct(x)[2:])
        elif self.part == 'bksp':
            self.op = lambda x: int(str(x)[:-1] or '0')
        else:
            left, right = self.part[0], self.part[1:]
            if left == '*':
                self.op = lambda x: x * int(right)
            elif left == '/':
                self.op = lambda x: x // int(right)
            elif right[:2] == '->':
                self.op = lambda x: int(str(x).replace(left, right[2:]))
            else:
                raise Exception(f"Impossibile {data}")
        self.hash = hash(self.op)

    def __repr__(self):
        return f"<[{self.part}]>"

    def act(self, value):
        return self.op(value)

    def __hash__(self):
        return self.hash

def load(data):
    return tuple(Button(line) for line in data.strip().split(' '))


def explore(buttons, presses, value):
    numbers = set()
    for button in buttons:
        numbers.add(button.act(value))
    return numbers


def count(buttons):
    paths = deque(((3, 0),))
    numbers = set()
    while paths:
        presses, value = paths.popleft()
        new_numbers = explore(buttons, presses, value)
        if presses > 1:
            for value in new_numbers:
                paths.append((presses - 1, value))
        numbers.update(new_numbers)
    return sum(numbers)


def count2(buttons):
    paths = deque(((3, 0),))
    visited = set()
    numbers = set()
    while paths:
        presses, value = paths.popleft()
        if value not in visited:
            visited.add(value)
            new_numbers = explore(buttons, presses, value)
            for value in new_numbers:
                if value < 10000:
                    paths.append((presses + 1, value))
                    numbers.add(value)
    return sum(numbers)


def solve1(data: str) -> int:
    return count(load(data))


def solve2(data: str) -> int:
    return count2(load(data))


if __name__ == "__main__":
    import os, sys  # noqa: E401
    data = open((sys.argv + [os.path.dirname(__file__) + "/input.txt"])[1]).read()
    print(solve1(data))
    print(solve2(data))
