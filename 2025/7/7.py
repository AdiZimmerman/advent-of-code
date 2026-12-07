filename = 'test.txt'
grid = [list(line.strip()) for line in open(filename)]

R, C = len(grid), len(grid[0])
splits = 0
visited = set()

def dfs(r, c):
	global splits
	if (r, c) in visited:
		return
	visited.add((r, c))

	if r == len(grid) - 1:
		return

	if grid[r+1][c] == '.':
		dfs(r+1, c)
	else:
		dfs(r+1, c-1)
		dfs(r+1, c+1)
		splits += 1

dfs(0, grid[0].index('S'))
part_one = splits


dp = [[0 for column in range(C)] for row in range(R)]
dp[0][grid[0].index('S')] = 1
for r in range(1, R):
	for c in range(C):
		if grid[r][c] == '.':
			dp[r][c] += dp[r-1][c]
		if grid[r][c] == '^':
			dp[r][c-1] += dp[r-1][c]
			dp[r][c+1] += dp[r-1][c]

part_two = sum(dp[R-1])
print(dp) #[1, 0, 2, 0, 10, 0, 11, 0, 11, 0, 2, 1, 1, 0, 1]

print(part_one, part_two)