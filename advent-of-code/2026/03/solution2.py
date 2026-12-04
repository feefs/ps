import itertools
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


# rotate vector by 90 degrees (perpendicular)
# (1, 3)
# (3, -1)
# (-1, -3)
# (-3, 1)
#
# (0, 1)
# (1, 0)
# (0, -1)
# (-1, 0)
#
# => (y, -x)
def rotate(x: int, y: int) -> tuple[int, int]:
    return (y, -x)


def in_bounds(i: int, j: int) -> int:
    return 0 <= i < m and 0 <= j < n


result = 0
for i in range(m):
    for j in range(n):
        if (i, j) not in trees:
            continue
        for tr_i, tr_j in itertools.product(range(i, m), range(j + 1, n)):
            if (tr_i, tr_j) not in trees:
                continue
            di, dj = tr_i - i, tr_j - j
            move_1 = rotate(di, dj)
            move_2 = rotate(move_1[0], move_1[1])
            br_i, br_j = tr_i + move_1[0], tr_j + move_1[1]
            bl_i, bl_j = br_i + move_2[0], br_j + move_2[1]
            if (
                in_bounds(br_i, br_j)
                and in_bounds(bl_i, bl_j)
                and (br_i, br_j) in trees
                and (bl_i, bl_j) in trees
            ):
                result += 1

# answer: 1880
print(result)
