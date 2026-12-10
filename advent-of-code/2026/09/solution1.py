import collections
import itertools
import pathlib

import util

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

cardinal_dirs = {"N": (-1, 0), "E": (0, 1), "S": (1, 0), "W": (0, -1)}
trace_flows = {
    "|": {cardinal_dirs["N"], cardinal_dirs["S"]},
    "-": {cardinal_dirs["W"], cardinal_dirs["E"]},
    "F": {cardinal_dirs["E"], cardinal_dirs["S"]},
    "7": {cardinal_dirs["W"], cardinal_dirs["S"]},
    "L": {cardinal_dirs["N"], cardinal_dirs["E"]},
    "J": {cardinal_dirs["N"], cardinal_dirs["W"]},
}


def deduce_trace(grid: list[list[str]], i: int, j: int) -> str | None:
    must_connect_towards = set()
    possible_connect_towards = set()

    for di, dj in cardinal_dirs.values():
        neb = grid[i + di][j + dj]
        # check if neighboring trace flows into (i, j)
        if (-di, -dj) in trace_flows.get(neb, set()):
            must_connect_towards.add((di, dj))
            possible_connect_towards.add((di, dj))
        elif neb == ".":
            possible_connect_towards.add((di, dj))

    candidates = []
    for trace, flows in trace_flows.items():
        # must_connect_towards is a subset of the trace's flows => trace connects to all required neighbors
        # trace's flows are a subset of possible_connect_towards => trace avoids obstructed directions
        if must_connect_towards <= flows <= possible_connect_towards:
            candidates.append(trace)

    return candidates[0] if len(candidates) == 1 else None


grid = util.parse_padded_grid(lines)
m, n = len(grid), len(grid[0])

damaged_traces = []
for i, j in itertools.product(range(m), range(n)):
    if grid[i][j] == ".":
        damaged_traces.append((i, j))

q = collections.deque(damaged_traces)
while q:
    curr = q.popleft()
    i, j = curr
    # prevent unnecessary deducing
    if grid[i][j] != ".":
        continue
    trace = deduce_trace(grid, i, j)
    if trace is not None:
        grid[i][j] = trace
        for di, dj in cardinal_dirs.values():
            ni, nj = i + di, j + dj
            if grid[ni][nj] == ".":
                q.append((ni, nj))

result = util.print_time(grid)

# answer: 7900614718
print(result)
