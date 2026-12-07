wrong = right = 0

for l in open("input", "r").readlines():
    side = [int(s) for s in l.split()]
    if side[0] >= side[1] + side[2] or side[1] >= side[0] + side[2] or side[2] >= side[1] + side[0]:
        wrong += 1
    else:
        right += 1

print(right)


wrong = right = 0

sides: list[list[int]] = []
for l in open("input", "r").readlines():
    sides.append([int(s) for s in l.split()])
    if len(sides) == 3:
        for n in range(3):
            if sides[0][n] >= sides[1][n] + sides[2][n] or sides[1][n] >= sides[0][n] + sides[2][n] or sides[2][n] >= sides[1][n] + sides[0][n]:
                wrong += 1
            else:
                right += 1
        sides = []

print(right)

