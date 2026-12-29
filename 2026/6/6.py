import sys

from collections import defaultdict

filename = sys.argv[1]

with open(filename, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f]

adj_list = defaultdict(list)
nodes = set()
for l in lines:
    idx = l.find('-')
    first, rest = l[:idx], l[idx+1:]
    for node in rest.split(','):
        adj_list[first].append(node)
        adj_list[node].append(first)

sys.setrecursionlimit(2000)

visited = set()
def unexplored(node):
    count = 0
    for neighbor in adj_list[node]:
        if neighbor not in visited:
            count += 1
    return count
def dfs(node):
    visited.add(node)
    if len(visited) == len(adj_list):
        print(f"Found path ending at {node}")
        return True
    options = sorted(
        (n for n in adj_list[node] if n not in visited),
        key=unexplored
    )
    for neighbor in options:
        if dfs(neighbor):
            return True
    visited.remove(node)
    return False

for node in adj_list:
    if len(adj_list[node]) == 2:
        dfs(node)
        break


"""
xxxxxxxxx
xxxxxxxxx
xxxxxxxxx
xxxxxxxxx
xxxxXxxxx
xxxxxxxxx
xxxxxxxxx
xxxxxxxxx
xxxxxxxxx



1: 3,4,6
2: 5,9
3: 1,8
4: 1,9
5: 2,6,7
6: 1,5,8,9
7: 5,8
8: 3,6,7
9: 2,4,6

1--2--3
|  |  |
4--5--6
|  |  |
7--8--9
"""