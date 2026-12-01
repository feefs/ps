import collections
import pathlib

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

ids = collections.defaultdict(int)
for l in lines:
    id = int(l)
    ids[id] += 1

result = 1
for pair in sorted(ids.items(), key=lambda pair: -pair[1])[:3]:
    result *= pair[0]

# answer: 114404778
print(result)
