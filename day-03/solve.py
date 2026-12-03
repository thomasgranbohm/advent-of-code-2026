adj_map = []

m = open("input", "r").readlines()
SIZE = len(m)

s = 0
r = 0

for y, line in enumerate(m):
    for x, c in enumerate(line):
        if c != "#":
            continue

        for i in range(1, SIZE):
            if x + i >= SIZE or y + i >= SIZE:
                break

            if m[y + i][x] == "#" and m[y][x + i] == "#" and m[y + i][x + i] == "#":
                s += 1

            for l in range(1, SIZE):
                if x - l < 0 or y + i + l >= SIZE:
                    break

                if (
                    m[y + l][x + i] == "#"
                    and m[y + i][x - l] == "#"
                    and m[y + i + l][x + i - l] == "#"
                ):
                    r += 1


print("part 1:", s)
print("part 2:", s + r)
