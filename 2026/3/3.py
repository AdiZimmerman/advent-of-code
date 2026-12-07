import sys

from collections import defaultdict

filename = sys.argv[1]

with open(filename, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f]


def part_one():
    total = 0
    n = len(lines)
    for i in range(n):
        for j in range(n):
            if lines[i][j] == '#':
                for k in range(1, min(n-i,n-j)):
                    if lines[i+k][j] == '#' and lines[i][j+k] == '#' and lines[i+k][j+k] == '#':
                        total += 1
    return total


def part_two():
    total = 0
    n = len(lines)
    for i in range(n):
        for j in range(n):
            if lines[i][j] == '#':
                for k in range(n):
                    for l in range(1,n):
                        c1 = 0 <= (i+k) < n and 0 <= (j+l) < n and lines[i+k][j+l] == '#'
                        c2  = 0 <= (i+l) < n and 0 <= (j-k) < n and lines[i+l][j-k] == '#'
                        c3 = 0 <= (i+k+l) < n and 0 <= (j+l-k) < n and lines[i+k+l][j+l-k] == '#'
                        if c1 and c2 and c3:
                            total += 1
    return total


print("1)", part_one())
print("2)", part_two())
