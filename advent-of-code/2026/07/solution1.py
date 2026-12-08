import pathlib

import util

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

instructions: dict[util.Location, util.Instruction] = {}
for line in lines:
    split_line = line.split()
    loc: util.Location = split_line[0]
    if split_line[2] == "at":
        coordinates = split_line[3].split(",")
        instructions[loc] = util.At(
            left=int(coordinates[0]),
            right=int(coordinates[1]),
        )
    elif split_line[2] == "between":
        instructions[loc] = util.Between(left=split_line[3], right=split_line[5])
    else:
        delta_coordinates = split_line[2].split(",")
        instructions[loc] = util.From(
            left=int(delta_coordinates[0]),
            right=int(delta_coordinates[1]),
            location=split_line[4],
        )


def evaluate(loc: util.Location) -> tuple[int, int]:
    match instructions[loc]:
        case util.At(left, right):
            return (left, right)
        case util.From(left, right, location):
            evaluated = evaluate(location)
            return (evaluated[0] + left, evaluated[1] + right)
        case util.Between(left, right):
            l_evaluated = evaluate(left)
            r_evaluated = evaluate(right)
            return (
                (l_evaluated[0] + r_evaluated[0]) // 2,
                (l_evaluated[1] + r_evaluated[1]) // 2,
            )


shovel_coordinates = evaluate("SHOVEL")

# answer: 14260,19169
print(f"{shovel_coordinates[0]},{shovel_coordinates[1]}")
