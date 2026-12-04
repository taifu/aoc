class Barcode:
    def __init__(self, data):
        self.code = data

    @property
    def length(self):
        return len(self.code)

    @property
    def instructions(self):
        #if self.code == '??bg?v??':
            #import pdb; pdb.set_trace()
        at_least = len(set(self.code.replace('?', '')))
        if at_least < 2:
            return 1
        if at_least == self.length:
            return self.length
        for check in range(at_least, self.length + 1):
            part = self.code[:check]
            pos = len(part)
            while pos < self.length:
                ok = True
                for same in range(check):
                    if pos + same >= self.length:
                        return len(part)
                    if self.code[pos + same] == '?':
                        continue
                    if part[same] == self.code[pos + same]:
                        continue
                    if part[same] == '?':
                        part = part[:same] + self.code[pos + same] +  part[same + 1:]
                        continue
                    ok = False
                    break
                if not ok:
                    break
                pos += len(part)
            if ok:
                return len(part)
        return len(self.code)

def load(data):
    return [Barcode(line) for line in data.strip().splitlines()]


def count(barcodes):
    return sum(barcode.instructions for barcode in barcodes)


def solve1(data: str) -> int:
    return count(load(data))


def solve2(data: str) -> int:
    return count(load(''.join(data.splitlines())))


if __name__ == "__main__":
    import os, sys  # noqa: E401
    data = open((sys.argv + [os.path.dirname(__file__) + "/input.txt"])[1]).read()
    print(solve1(data))
    print(solve2(data))
