import sys

from collections import defaultdict

filename = sys.argv[1]

with open(filename, "r", encoding="utf-8") as f:
    line = f.readline().strip()

options = line.split(' ')

def parse_options(options):
	parsed_options: list[tuple] = []
	for o in options:
		stripped = o[1:-1]
		if stripped == 'bksp':
			parsed_options.append(('bksp',))
		elif stripped == 'oct':
			parsed_options.append(('oct',))
		elif stripped[0] == '*':
			parsed_options.append(('mul', stripped[1:]))
		elif stripped[0] == '/':
			parsed_options.append(('div', stripped[1:]))
		else:
			# find ->
			idx = stripped.find('->')
			if idx != -1:
				parsed_options.append(('replace', stripped[:idx], stripped[idx+2:]))
			else:
				parsed_options.append(('append', stripped))
	return parsed_options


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
	if option[0] == 'bksp':
		if len(cur) == 1:
			return '0'
		return cur[:-1]
	elif option[0] == 'oct':
		return dec_to_oct(cur)
	elif option[0] == 'mul':
		return str(int(cur)*int(option[1]))
	elif option[0] == 'div':
		return str(int(cur)//int(option[1]))
	elif option[0] == 'append':
		return cur + option[1]
	elif option[0] == 'replace':
		return cur.replace(option[1], option[2])
	sys.exit(f"{option} invalid")



def part_one():
	numbers: set[int] = set()
	def step(options, cur, n):
		num = int(cur) 
		if num not in numbers:
			numbers.add(num)
		if n == 0:
			return
		for o in options:
			step(options, transform(cur,o), n-1)
	step(parse_options(options), '0', 3)
	return sum(numbers)


def part_two():
	pass

print("1)", part_one())
print("2)", part_two())

