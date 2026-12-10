import pathlib

import util

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

grid = util.parse_padded_grid(lines)
repaired_grid = util.repair_mainboard(grid)
result = util.print_time(repaired_grid)

# answer: 7900614718
print(result)
