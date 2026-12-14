import dataclasses
import enum
import itertools
import re

type Pos = tuple[int, int]
type Dir = tuple[int, int]
type Grid = list[list[str]]


class Side(enum.StrEnum):
    NORTH = "N"
    EAST = "E"
    SOUTH = "S"
    WEST = "W"


@dataclasses.dataclass(frozen=True)
class RawRoom:
    recursive: Grid
    mundane: Grid


@dataclasses.dataclass(frozen=True)
class Room:
    # maps the shortest path from a Side to another Side
    distances: dict[Side, dict[Side, int]]


def parse_raw_rooms(lines: list[str]) -> dict[str, RawRoom]:
    rooms = {}
    chunks = [
        list(group)
        for non_empty, group in itertools.groupby(lines, key=lambda line: line != "")
        if non_empty
    ]
    for batch in itertools.batched(chunks, 3):
        if name_match := re.search(r'.*"(\w)"', batch[0][0]):
            name = name_match.group(1)
        else:
            raise ValueError(f"unable to find room name from {batch[0][0]}")
        recursive = [list(row) for row in batch[1]]
        mundane = [list(row) for row in batch[2]]
        rooms[name] = RawRoom(recursive=recursive, mundane=mundane)
    return rooms


cardinal_dirs: dict[Side, Dir] = {
    Side.NORTH: (-1, 0),
    Side.EAST: (0, 1),
    Side.SOUTH: (1, 0),
    Side.WEST: (0, -1),
}


def doorway_pos(side: Side, side_length: int) -> Pos:
    mid = side_length // 2
    last = side_length - 1
    match side:
        case Side.NORTH:
            return (0, mid)
        case Side.EAST:
            return (mid, last)
        case Side.SOUTH:
            return (last, mid)
        case Side.WEST:
            return (mid, 0)


def opposite_side(side: Side) -> Side:
    match side:
        case Side.NORTH:
            return Side.SOUTH
        case Side.EAST:
            return Side.WEST
        case Side.SOUTH:
            return Side.NORTH
        case Side.WEST:
            return Side.EAST
