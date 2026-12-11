import collections
import heapq
import pathlib

import util

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

type State = tuple[util.Pos, ...]


def distances_to_closest_shelter(grid: util.Region) -> dict[util.Pos, int]:
    m, n = len(grid), len(grid[0])

    distances: dict[util.Pos, int] = {}
    shelters = []
    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            if c == "S":
                distances[(i, j)] = 0
                shelters.append((i, j))

    q = collections.deque(shelters)
    while q:
        i, j = q.popleft()
        for di, dj in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            ni, nj = i + di, j + dj
            if (
                (0 <= ni < m and 0 <= nj < n)
                and grid[ni][nj] != "#"
                and (ni, nj) not in distances
            ):
                distances[(ni, nj)] = distances[(i, j)] + 1
                q.append((ni, nj))

    return distances


def astar(grid: util.Region, robots: list[util.Pos]) -> int:
    m, n = len(grid), len(grid[0])
    dists_to_closest_shelter = distances_to_closest_shelter(grid)

    def heuristic(state: State) -> int:
        return max(dists_to_closest_shelter[robot] for robot in state)

    start_state = tuple(robots)
    distances: dict[State, int] = {start_state: 0}
    pq: list[tuple[int, int, State]] = [(heuristic(start_state), 0, start_state)]

    while pq:
        priority, dist, state = heapq.heappop(pq)

        # outdated entry (a shorter path to this state was already found)
        if dist > distances[state]:
            continue

        # priority - dist (heuristic value) == 0 => all robots are in shelters
        if priority - dist == 0:
            return dist

        for di, dj in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            next_robots = []
            for i, j in state:
                ni, nj = i + di, j + dj
                if (0 <= ni < m and 0 <= nj < n) and grid[ni][nj] != "#":
                    next_robots.append((ni, nj))
                else:
                    next_robots.append((i, j))
            next_state = tuple(next_robots)
            next_dist = dist + 1
            if next_state not in distances or next_dist < distances[next_state]:
                distances[next_state] = next_dist
                heapq.heappush(
                    pq, (next_dist + heuristic(next_state), next_dist, next_state)
                )

    raise RuntimeError("no solution found for region")


result = 1
for region in util.parse_regions(lines):
    robots = [
        (i, j) for i, row in enumerate(region) for j, c in enumerate(row) if c == "@"
    ]
    result *= astar(region, robots)

# answer: 837496800
print(result)
