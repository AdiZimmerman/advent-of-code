filename = 'test.txt'
lines = [line.strip().split(',') for line in open(filename)]
pairs = []
for i in range(len(lines)):
	for j in range(i+1, len(lines)):
		pairs.append((i, j))

pair_distances = []
for pair in pairs:
	x1, y1, z1 = lines[pair[0]]
	x2, y2, z2 = lines[pair[1]]
	dist = (int(x1) - int(x2))**2 + (int(y1) - int(y2))**2 + (int(z1) - int(z2))**2
	pair_distances.append((pair[0], pair[1], dist))

pair_distances.sort(key=lambda pair_dist: pair_dist[2])


# use hash sets 
# 0 -> {1, 2, 3, ...}
# 1 -> {}
# 2 -> {}
#
# (0, 19)
# sets (0, 19)
# 
sets = []
for pair_dist in pair_distances[:10]:
	found = False
	n1, n2, _ = pair_dist
	for s in sets:
		if n1 in s or n2 in s:
			s.add(n1)
			s.add(n2)
			found = True
			break
	if not found:
		new = set()
		new.add(n1)
		new.add(n2)
		sets.append(new)
	print(sets)

print(sets)