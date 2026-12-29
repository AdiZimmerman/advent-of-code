import sys

from collections import defaultdict

filename = sys.argv[1]

with open(filename, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f]

"""
Seed: gwcsktvn
Password start: 1573
Password length: 16
"""
seed = lines[0][6:]
start = int(lines[1][16:])
length = int(lines[2][17:])

def algorithm(seed, start, length):
    cur, end = 0, len(seed)
    buf = list(seed)
    while end - length < start:
        buf.extend(list(reversed(buf[cur:cur+cur+1])))
        cur += 1
        end = len(buf)
    return ''.join(buf[start-1:start-1+length])

def part_one():
    return algorithm(seed,start,length)

def part_two():
    return 'TODO'

print("1)", part_one())
print("2)", part_two())

