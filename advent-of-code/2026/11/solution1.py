import pathlib

import util

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

instructions = util.parse_instructions(lines)

register = 2026
for inst in instructions:
    register = util.evaluate(inst, register)

# answer: 144239902
print(register)
