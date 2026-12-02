s = {}

with open("input", "r") as f:
    for line in f.readlines():
        a = int(line)

        if a not in s:
            s[a] = 0

        s[a] += 1

    f.close()

b = 1
for key in sorted(s, key=s.get, reverse=True)[:3]:
    b *= key

print("part 1:", b)

c = 1
for key in sorted(s, key=s.get)[:3]:
    c *= key

print("part 2:", c)
