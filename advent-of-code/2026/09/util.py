import collections

type Pos = tuple[int, int]
type Dir = tuple[int, int]
type Grid = list[list[str]]


# parses the grid and adds a 1-tile border of obstructions
def parse_padded_grid(lines: list[str]) -> Grid:
    n = len(lines[0])
    middle_lines = [["#", *line, "#"] for line in lines]
    return [["#"] * (n + 2), *middle_lines, ["#"] * (n + 2)]


cardinal_dirs: dict[str, Dir] = {"N": (-1, 0), "E": (0, 1), "S": (1, 0), "W": (0, -1)}
trace_flows: dict[str, set[Dir]] = {
    "|": {cardinal_dirs["N"], cardinal_dirs["S"]},
    "-": {cardinal_dirs["W"], cardinal_dirs["E"]},
    "F": {cardinal_dirs["E"], cardinal_dirs["S"]},
    "7": {cardinal_dirs["W"], cardinal_dirs["S"]},
    "L": {cardinal_dirs["N"], cardinal_dirs["E"]},
    "J": {cardinal_dirs["N"], cardinal_dirs["W"]},
}
base_times: dict[str, int] = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def follow_wire(grid: Grid, start: Pos, start_dir: Dir) -> Pos:
    prev = start
    curr = (start[0] + start_dir[0], start[1] + start_dir[1])
    while curr != start and (trace := grid[curr[0]][curr[1]]) in trace_flows:
        pi, pj = prev
        ci, cj = curr
        back_dir = (pi - ci, pj - cj)
        di, dj = next(iter(trace_flows[trace] - {back_dir}))
        prev, curr = curr, (ci + di, cj + dj)
    return curr


def deduce_trace(grid: Grid, pos: Pos, fully_resolve: bool = False) -> str | None:
    i, j = pos
    must_connect_towards: set[Dir] = set()
    possible_connect_towards: set[Dir] = set()

    for di, dj in cardinal_dirs.values():
        neb = grid[i + di][j + dj]
        # check if neighboring trace flows into (i, j)
        if (-di, -dj) in trace_flows.get(neb, set()):
            must_connect_towards.add((di, dj))
            possible_connect_towards.add((di, dj))
        elif neb == ".":
            possible_connect_towards.add((di, dj))

    # avoid closing a premature sub-loop with the other end of this wire
    if (
        fully_resolve
        and len(must_connect_towards) == 1
        and len(possible_connect_towards) > 2
    ):
        other_end_i, other_end_j = follow_wire(
            grid, pos, next(iter(must_connect_towards))
        )
        offset = (other_end_i - i, other_end_j - j)
        possible_connect_towards.discard(offset)

    candidates = []
    for trace, flows in trace_flows.items():
        # must_connect_towards is a subset of the trace's flows => trace connects to all required neighbors
        # trace's flows are a subset of possible_connect_towards => trace avoids obstructed directions
        if must_connect_towards <= flows <= possible_connect_towards:
            candidates.append(trace)

    return candidates[0] if len(candidates) == 1 else None


def repair_mainboard(grid: Grid, fully_resolve: bool = False) -> Grid:
    grid = [row.copy() for row in grid]
    damaged_traces = [
        (i, j) for i, row in enumerate(grid) for j, c in enumerate(row) if c == "."
    ]

    q = collections.deque(damaged_traces)
    while q:
        pos = q.popleft()
        i, j = pos
        # prevent unnecessary deducing
        if grid[i][j] != ".":
            continue
        trace = deduce_trace(grid, pos, fully_resolve=fully_resolve)
        if trace is not None:
            grid[i][j] = trace
            for di, dj in cardinal_dirs.values():
                ni, nj = i + di, j + dj
                if grid[ni][nj] == ".":
                    q.append((ni, nj))
            if fully_resolve:
                # push wire ends in addition to neighbors
                for dir in trace_flows[trace]:
                    end_i, end_j = follow_wire(grid, pos, dir)
                    if grid[end_i][end_j] == ".":
                        q.append((end_i, end_j))

    if fully_resolve and any("." in row for row in grid):
        raise RuntimeError("could not deduce all traces")

    return grid


# assumes grid is padded with a 1-tile border of obstructions
def print_time(padded_grid: Grid) -> int:
    result = 0
    for i, row in enumerate(padded_grid[1:-1]):
        for j, trace in enumerate(row[1:-1]):
            if trace in base_times:
                position_factor = 1 + i + (j * 1000)
                result += base_times[trace] * position_factor
    return result


# assumes grid is padded with a 1-tile border of obstructions
def print_grid(padded_grid: Grid) -> None:
    table = str.maketrans("F7LJ|-", "┌┐└┘│─")
    for row in padded_grid[1:-1]:
        print("".join(row[1:-1]).translate(table))
