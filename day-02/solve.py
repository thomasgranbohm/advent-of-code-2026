line = open("input", "r").readline()

order = {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def travel(inst):
    a = "r"
    dist = 0

    for c in inst:
        if a == c:
            dist += 6
            continue

        dist += (order[c] - order[a]) % 6
        a = c

    return dist


print("part 1:", travel(line))
print(
    "part 2:", travel("".join(sorted([c for c in line], key=order.get, reverse=True)))
)
