import pathlib

import util

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

instructions = dict(util.parse_instructions(lines))


def evaluate(loc: util.Location) -> tuple[int, int]:
    match instructions[loc]:
        case util.At(x, y):
            return (x, y)
        case util.From(dx, dy, location):
            x, y = evaluate(location)
            return (x + dx, y + dy)
        case util.Between(left, right):
            lx, ly = evaluate(left)
            rx, ry = evaluate(right)
            return ((lx + rx) // 2, (ly + ry) // 2)


x, y = evaluate("SHOVEL")

# answer: 14260,19169
print(f"{x},{y}")
