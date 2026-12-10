import pathlib

import util

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

grid = util.parse_padded_grid(lines)
repaired_grid = util.repair_mainboard(grid, fully_resolve=True)
result = util.print_time(repaired_grid)

# answer: 8724107804
print(result)
