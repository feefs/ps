import pathlib

import util

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

# inclusive interval [lo, hi]
type Interval = tuple[int, int]


def merge_intervals(intervals: list[Interval]) -> list[Interval]:
    result = []
    sorted_intervals = sorted(intervals, key=lambda i: i[0])
    curr = sorted_intervals[0]
    for interval in sorted_intervals[1:]:
        # curr[1] + 1 instead of curr[1] so we can merge adjacent intervals
        if interval[0] <= curr[1] + 1:
            curr = (curr[0], max(curr[1], interval[1]))
        else:
            result.append(curr)
            curr = interval
    result.append(curr)
    return result


def invert_operation(op: util.Operation, interval: Interval) -> Interval:
    lo, hi = interval
    match op:
        case util.Add(v):
            return (lo - v, hi - v)
        case util.SubFrom(v):
            return (v - hi, v - lo)


def clip_at_most(ceiling: int, interval: Interval) -> Interval | None:
    lo, hi = interval
    new_hi = min(hi, ceiling)
    return (lo, new_hi) if lo <= new_hi else None


def clip_at_least(floor: int, interval: Interval) -> Interval | None:
    lo, hi = interval
    new_lo = max(lo, floor)
    return (new_lo, hi) if new_lo <= hi else None


intervals = [(2026, 2026)]
for instruction in reversed(util.parse_instructions(lines)):
    if instruction.condition is None:
        intervals = [
            invert_operation(instruction.operation, interval) for interval in intervals
        ]
    else:
        new_intervals = []
        for interval in intervals:
            inverted = invert_operation(instruction.operation, interval)
            match instruction.condition:
                case util.LessThan(v):
                    # true branch: acc < v (<= v - 1); false branch: acc >= v
                    condition_true_interval = clip_at_most(v - 1, inverted)
                    condition_false_interval = clip_at_least(v, interval)
                case util.GreaterThan(v):
                    # true branch: acc > v (>= v + 1); false branch: acc <= v
                    condition_true_interval = clip_at_least(v + 1, inverted)
                    condition_false_interval = clip_at_most(v, interval)
            if condition_true_interval is not None:
                new_intervals.append(condition_true_interval)
            if condition_false_interval is not None:
                new_intervals.append(condition_false_interval)
        intervals = merge_intervals(new_intervals)

result = 0
for lo, hi in intervals:
    result += hi - lo + 1

# answer: 169467959830040
print(result)
