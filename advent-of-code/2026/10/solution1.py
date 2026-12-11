import collections
import pathlib

import util

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()


def closest_shelter(grid: util.Region, robot: util.Pos) -> int | None:
    m, n = len(grid), len(grid[0])
    enqueued = {robot}
    q = collections.deque([(robot, 0)])
    while q:
        (i, j), dist = q.popleft()
        for di, dj in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            ni, nj = i + di, j + dj
            if 0 <= ni < m and 0 <= nj < n:
                if (ni, nj) in enqueued:
                    continue
                enqueued.add((ni, nj))
                match grid[ni][nj]:
                    case "S":
                        return dist + 1
                    case ".":
                        q.append(((ni, nj), dist + 1))
                    case _:
                        pass
    return None


result = 1
for region in util.parse_regions(lines):
    robots = [
        (i, j) for i, row in enumerate(region) for j, c in enumerate(row) if c == "@"
    ]
    total_steps = 0
    for robot in robots:
        steps = closest_shelter(region, robot)
        if steps is not None:
            total_steps += steps
        else:
            raise RuntimeError(f"robot {robot} cannot reach any shelter")
    result *= total_steps

# answer: 41844940800
print(result)
