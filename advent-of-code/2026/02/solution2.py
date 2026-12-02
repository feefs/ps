import collections
import pathlib

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

counts = collections.defaultdict(int)
for waypoint in lines[0]:
    counts[waypoint] += 1

rearrangement = []
for i in range(0, -6, -1):
    wp = "roygbv"[i]
    while counts[wp] > 0:
        rearrangement.append(wp)
        counts[wp] -= 1

# copied from solution1.py:

# r o y g b v
# 0 1 2 3 4 5
mapping = {v: i for i, v in enumerate("roygbv")}

curr_wp = "r"
result = 0
for wp in rearrangement:
    if wp == curr_wp:
        result += 6
    else:
        result += ((6 - mapping[curr_wp]) + mapping[wp]) % 6
        curr_wp = wp

# answer: 6007
print(result)
