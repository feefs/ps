import collections
import pathlib

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

graph = collections.defaultdict(set)
for line in lines:
    light, neighbors = line.split("-")
    for neb in neighbors.split(","):
        graph[light].add(neb)
        graph[neb].add(light)


def distance_mappings(corner: str) -> dict[int, list[str]]:
    dist = {corner: 0}
    q = collections.deque([corner])
    while q:
        curr = q.popleft()
        for neb in graph[curr]:
            if neb not in dist:
                dist[neb] = dist[curr] + 1
                q.append(neb)

    result = collections.defaultdict(list)
    for k, v in dist.items():
        result[v].append(k)
    return result


corners = [k for k, v in graph.items() if len(v) == 2]
mappings = [distance_mappings(c) for c in corners]

# find the light where the distance from each corner is the same
result = None
distance = 1
while True:
    sets = [set(rm[distance]) for rm in mappings]
    if intersection := set.intersection(*sets):
        result = next(iter(intersection))
        break
    distance += 1

# answer: 1533
print(result)
