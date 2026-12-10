# creates a border of obstructions around the grid
def parse_padded_grid(lines: list[str]) -> list[list[str]]:
    n = len(lines[0])
    middle_lines = [["#", *line, "#"] for line in lines]
    return [["#"] * (n + 2), *middle_lines, ["#"] * (n + 2)]


def print_grid(grid: list[list[str]]) -> None:
    table = str.maketrans("F7LJ", "┌┐└┘")
    for row in grid:
        print("".join(row).translate(table))


def print_time(grid: list[list[str]]) -> int:
    m, n = len(grid), len(grid[0])
    result = 0
    base_times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    for i in range(1, m - 1):
        for j in range(1, n - 1):
            trace = grid[i][j]
            if trace in base_times:
                position_factor = 1 + (i - 1) + ((j - 1) * 1000)
                result += base_times[trace] * position_factor
    return result
