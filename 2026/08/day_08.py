from math import isqrt


class Password:
    def __init__(self, data):
        self.seed, s, l = (p.split(' ')[-1] for p in data.strip().splitlines())
        self.start, self.length = int(s), int(l)

    def password(self):
        pwd = self.seed
        pos = 0
        while len(pwd) < self.start + self.length:
            part = pwd[pos:pos+pos+1]
            pwd += part[::-1]
            pos += 1
        return pwd[self.start - 1:self.start - 1 + self.length]

    def password2(self, incr=0):
        def triangolare(n):
            return n * (n + 1) // 2
        def blocco(q):
            # più piccolo n con triangolare(n) >= q
            n = (isqrt(8 * q + 1) - 1) // 2
            if triangolare(n) < q:
                n += 1
            return n
        def lettera(p):            # p conta da 1
            L0 = len(self.seed)
            while p > L0:
                q = p - L0               # posizione oltre il seed
                n = blocco(q)            # passo che l'ha scritta
                k = q - triangolare(n - 1)   # k-esima lettera del blocco
                p = 2 * n - k            # posizione da cui era stata copiata
            return self.seed[p - 1]
        return "".join(lettera(self.start + incr + i) for i in range(self.length))


def solve1(data: str) -> str:
    #return Password(data).password()
    return Password(data).password2()

def solve2(data: str) -> str:
    return Password(data).password2(100000000000000)


if __name__ == "__main__":
    import os, sys  # noqa: E401
    data = open((sys.argv + [os.path.dirname(__file__) + "/input.txt"])[1]).read()
    print(solve1(data))
    print(solve2(data))
