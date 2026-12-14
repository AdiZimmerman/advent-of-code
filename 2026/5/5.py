import sys

from collections import defaultdict

filename = sys.argv[1]

with open(filename, "r", encoding="utf-8") as f:
    line = f.readline().strip()

options = line.split(' ')

def dec_to_oct(dec):
	value = int(dec)
	if value == 0:
		return '0'
	oct = ''
	while value:
		quotient, remainder = value // 8, value % 8
		oct += str(remainder)
		value = quotient
	return oct[::-1]


def transform(cur, option):
	stripped = option[1:-1]
	if stripped == 'bksp':
		if len(cur) == 1:
			return '0'
		return cur[:-1]
	elif stripped == 'oct':
		return dec_to_oct(cur)
	elif stripped[0] == '*':
		return str(int(cur)*int(stripped[1:]))
	elif stripped[0] == '/':
		return str(int(cur)//int(stripped[1:]))
	else:
		idx = stripped.find('->')
		if idx != -1:
			return cur.replace(stripped[:idx], stripped[idx+2:])
		return cur + stripped


def part_one():
	numbers: set[int] = set()
	def step(options, cur, n):
		numbers.add(int(cur))
		if n == 0:
			return
		for o in options:
			step(options, transform(cur,o), n-1)
	step(options, '0', 3)
	return sum(numbers)


def part_two():
	pass

print("1)", part_one())
print("2)", part_two())

