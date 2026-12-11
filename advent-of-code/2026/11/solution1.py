import pathlib

import util

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()


def evaluate_condition(condition: util.Condition, register: int) -> bool:
    match condition:
        case util.LessThan(v):
            return register < v
        case util.GreaterThan(v):
            return register > v


def evaluate_operation(op: util.Operation, register: int) -> int:
    match op:
        case util.Add(v):
            return register + v
        case util.SubFrom(v):
            return v - register


def evaluate(instruction: util.Instruction, register: int) -> int:
    if instruction.condition is not None and not evaluate_condition(
        instruction.condition, register
    ):
        return register
    return evaluate_operation(instruction.operation, register)


register = 2026
for instruction in util.parse_instructions(lines):
    register = evaluate(instruction, register)

# answer: 144239902
print(register)
