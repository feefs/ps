import dataclasses

type Location = str


@dataclasses.dataclass(frozen=True)
class At:
    x: int
    y: int


@dataclasses.dataclass(frozen=True)
class From:
    dx: int
    dy: int
    location: Location


@dataclasses.dataclass(frozen=True)
class Between:
    left: Location
    right: Location


type Instruction = At | From | Between


def parse_instruction(line: str) -> tuple[Location, Instruction]:
    match line.split():
        case [loc, "is", "at", coordinates]:
            x, y = coordinates.split(",")
            return loc, At(x=int(x), y=int(y))
        case [loc, "is", "between", left, "and", right]:
            return loc, Between(left=left, right=right)
        case [loc, "is", delta, "from", location]:
            dx, dy = delta.split(",")
            return loc, From(dx=int(dx), dy=int(dy), location=location)
        case _:
            raise ValueError(f"invalid instruction: {line!r}")


def parse_instructions(lines: list[str]) -> list[tuple[Location, Instruction]]:
    return [parse_instruction(line) for line in lines]
