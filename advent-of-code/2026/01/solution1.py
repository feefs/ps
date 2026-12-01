import collections
import os

lines = []
with open(os.path.join(os.path.dirname(__file__), "input.txt")) as f:
    lines = f.read().splitlines()

ids = collections.defaultdict(int)
for l in lines:
    id = int(l)
    ids[id] += 1

result = 1
for pair in sorted(ids.items(), key=lambda pair: -pair[1])[:3]:
    result *= pair[0]

# answer: 114404778
print(result)
