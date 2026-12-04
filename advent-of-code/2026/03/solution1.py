import pathlib

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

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
