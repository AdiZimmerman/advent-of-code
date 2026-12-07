import sys

from collections import defaultdict

filename = sys.argv[1]

# O(n)
with open(filename, "r", encoding="utf-8") as f:
    numbers = [int(line.strip()) for line in f]

# O(n) time + O(n) mem
counts = defaultdict(int)
for n in numbers:
	counts[n] += 1

# O(n lg n) time + O(n) mem
counts_sorted = sorted(counts.items(), key=lambda tup: tup[1])

# O(1)
def part_one():
	return counts_sorted[-1][0] * counts_sorted[-2][0] * counts_sorted[-3][0]

# O(1)
def part_two():
	return counts_sorted[0][0] * counts_sorted[1][0] * counts_sorted[2][0]

print("1)", part_one())
print("2)", part_two())