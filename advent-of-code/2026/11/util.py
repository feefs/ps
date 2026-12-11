import dataclasses


@dataclasses.dataclass(frozen=True)
class Add:
    value: int


@dataclasses.dataclass(frozen=True)
class SubFrom:
    value: int


type Operation = Add | SubFrom


@dataclasses.dataclass(frozen=True)
class LessThan:
    value: int


@dataclasses.dataclass(frozen=True)
class GreaterThan:
    value: int


type Condition = LessThan | GreaterThan


@dataclasses.dataclass(frozen=True)
class Instruction:
    operation: Operation
    condition: Condition | None = None


def evaluate_condition(cond: Condition, register: int) -> bool:
    match cond:
        case LessThan(v):
            return register < v
        case GreaterThan(v):
            return register > v


def evaluate_operation(op: Operation, register: int) -> int:
    match op:
        case Add(v):
            return register + v
        case SubFrom(v):
            return v - register


def evaluate(inst: Instruction, register: int) -> int:
    if inst.condition is not None and not evaluate_condition(inst.condition, register):
        return register
    return evaluate_operation(inst.operation, register)


def parse_instruction(line: str) -> Instruction:
    match line.split():
        case ["acc", "=", "acc", "+", x, *rest]:
            operation = Add(int(x))
        case ["acc", "=", x, "-", "acc", *rest]:
            operation = SubFrom(int(x))
        case _:
            raise ValueError(f"invalid instruction: {line!r}")

    match rest:
        case []:
            condition = None
        case ["if", "acc", "<", y]:
            condition = LessThan(int(y))
        case ["if", "acc", ">", y]:
            condition = GreaterThan(int(y))
        case _:
            raise ValueError(f"invalid condition in instruction: {line!r}")

    return Instruction(operation, condition)


def parse_instructions(lines: list[str]) -> list[Instruction]:
    return [parse_instruction(line) for line in lines]
