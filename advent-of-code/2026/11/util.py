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
    condition: Condition | None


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
