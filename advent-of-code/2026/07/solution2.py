import pathlib

import util
import z3

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()


# use z3.Real instead of z3.Int since some midpoints are not integers, and
# `/` on z3.Int truncates the decimals which leads to a wrong answer
def get_coords(loc: util.Location) -> tuple[z3.ArithRef, z3.ArithRef]:
    return (z3.Real(f"{loc}_x"), z3.Real(f"{loc}_y"))


solver = z3.Solver()
for loc, instruction in util.parse_instructions(lines):
    lx, ly = get_coords(loc)
    match instruction:
        case util.At(x, y):
            solver.add(lx == x, ly == y)
        case util.From(dx, dy, location):
            rx, ry = get_coords(location)
            solver.add(lx == rx + dx, ly == ry + dy)
        case util.Between(left, right):
            ax, ay = get_coords(left)
            bx, by = get_coords(right)
            solver.add(lx == (ax + bx) / 2, ly == (ay + by) / 2)

if solver.check() != z3.sat:
    raise RuntimeError("no solution found")

model = solver.model()
x_coord, y_coord = get_coords("X")

# answer: 14150,13947
print(f"{model[x_coord]},{model[y_coord]}")
