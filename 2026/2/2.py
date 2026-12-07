import sys

from collections import defaultdict

filename = sys.argv[1]

with open(filename, "r", encoding="utf-8") as f:
    line = f.readline().strip()

map = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}


def part_one():
    total, cur = 0, 0
    for i in range(len(line)):
        nxt = map[line[i]]
        if nxt > cur:
            total += nxt - cur
        elif nxt == cur:
            total += 6
        else:
            total += 6 - (cur - nxt)
        cur = nxt

    return total


def part_two():
    # count of r's * 6 
    # transition to v = ? 
    # (count of v's - 1) * 6
    # transition to b = ?
    # (count of b's - 1) * 6
    # ...
    # transition to o = ?
    # (count of o's - 1) * 6
    counts = defaultdict(int)
    for char in line:
        counts[char] += 1

    total, cur = 0, 0
    for char in list('rvbgyo'):
        if counts[char] == 0:
            continue

        nxt = map[char]
        if nxt > cur:
            # transition forward
            total += nxt - cur
            # (count of not r's - 1) * 6
            total += (counts[char] - 1) * 6
        elif nxt == cur:
            # count of r's * 6 
            total += counts[char] * 6
        else:
            # transition backward
            total += 6 - (cur - nxt)
            # (count of not r's - 1) * 6
            total += (counts[char] - 1) * 6
        cur = nxt

    return total


print("1)", part_one())
print("2)", part_two())


