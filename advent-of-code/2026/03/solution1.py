import os

lines = []
with open(os.path.join(os.path.dirname(__file__), "input.txt")) as f:
    lines = f.read().splitlines()

grid = lines
m, n = len(grid), len(grid[0])

trees = set()
for i in range(m):
    for j in range(n):
        if grid[i][j] == "#":
            trees.add((i, j))

result = 0
for i in range(m):
    for j in range(n):
        if (i, j) not in trees:
            continue
        for nj in range(j + 1, n):
            if (i, nj) not in trees:
                continue
            side_length = nj - j
            ni = i + side_length
            if (ni, nj) in trees and (ni, j) in trees:
                result += 1

# answer: 361
print(result)
