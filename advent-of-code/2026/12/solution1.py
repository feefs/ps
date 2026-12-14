import collections
import heapq
import itertools
import pathlib

import util

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

type State = tuple[util.Pos, util.Side]


def build_mundane_room(raw_room: util.RawRoom) -> util.Room:
    grid = raw_room.mundane
    side_length = len(grid)

    pairwise_distances: dict[util.Side, dict[util.Side, int]] = {
        side: {} for side in util.Side
    }

    for start, end in itertools.combinations(util.Side, 2):
        start_pos = util.doorway_pos(start, side_length)
        end_pos = util.doorway_pos(end, side_length)

        seen = {start_pos}
        q = collections.deque([(start_pos, 0)])
        while q:
            (i, j), dist = q.popleft()
            if (i, j) == end_pos:
                pairwise_distances[start][end] = dist
                pairwise_distances[end][start] = dist
                break
            for di, dj in util.cardinal_dirs.values():
                ni, nj = i + di, j + dj
                if not (0 <= ni < side_length and 0 <= nj < side_length):
                    continue
                if grid[ni][nj] != ".":
                    continue
                if (ni, nj) in seen:
                    continue
                seen.add((ni, nj))
                q.append(((ni, nj), dist + 1))

    return util.Room(pairwise_distances)


def build_recursive_room(
    raw_room: util.RawRoom, sub_rooms: dict[str, util.Room]
) -> util.Room:
    grid = raw_room.recursive
    side_length = len(grid)

    pairwise_distances: dict[util.Side, dict[util.Side, int]] = {
        side: {} for side in util.Side
    }

    for start, end in itertools.combinations(util.Side, 2):
        start_state = (util.doorway_pos(start, side_length), start)
        end_state = (util.doorway_pos(end, side_length), end)
        distances: dict[State, int] = {start_state: 0}
        pq: list[tuple[int, State]] = [(0, start_state)]
        while pq:
            dist, state = heapq.heappop(pq)
            pos, side = state
            i, j = pos

            # outdated entry (a shorter path to this state was already found)
            if dist > distances[state]:
                continue

            if state == end_state:
                pairwise_distances[start][end] = dist
                pairwise_distances[end][start] = dist
                break

            neighbors = []
            # move inside the room to another side with a cost
            for other_side, cost in sub_rooms[grid[i][j]].distances[side].items():
                neighbors.append(((pos, other_side), dist + cost))
            # move to the adjacent room with a fixed cost of 1
            di, dj = util.cardinal_dirs[side]
            ni, nj = i + di, j + dj
            if 0 <= ni < side_length and 0 <= nj < side_length:
                neighbors.append((((ni, nj), util.opposite_side(side)), dist + 1))

            for next_state, next_dist in neighbors:
                if next_state not in distances or next_dist < distances[next_state]:
                    distances[next_state] = next_dist
                    heapq.heappush(pq, (next_dist, next_state))

    return util.Room(pairwise_distances)


raw_rooms = util.parse_raw_rooms(lines)
sub_rooms = {
    room_name: build_mundane_room(raw_room) for room_name, raw_room in raw_rooms.items()
}
for _ in range(8):
    sub_rooms = {
        room_name: build_recursive_room(raw_room, sub_rooms)
        for room_name, raw_room in raw_rooms.items()
    }
final_room = build_recursive_room(raw_rooms["T"], sub_rooms)
result = final_room.distances[util.Side.WEST][util.Side.EAST]

# answer: 955035694227354
print(result)
