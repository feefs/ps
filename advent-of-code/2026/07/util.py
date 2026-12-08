import dataclasses

type Location = str


@dataclasses.dataclass(frozen=True)
class At:
    left: int
    right: int


@dataclasses.dataclass(frozen=True)
class From:
    left: int
    right: int
    location: Location


@dataclasses.dataclass(frozen=True)
class Between:
    left: Location
    right: Location


type Instruction = At | From | Between
