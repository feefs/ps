import collections
import pathlib

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

graph = collections.defaultdict(set)
for line in lines:
    light, neighbors = line.split("-")
    for neb in neighbors.split(","):
        graph[light].add(neb)
        graph[neb].add(light)

edge_lines = []
for u, neighbors in graph.items():
    for v in neighbors:
        if u < v:
            edge_lines.append(f'    "{u}" -- "{v}";')
edges = "\n".join(edge_lines)

# light: (label, fill, font, fixedsize)
node_styles = {
    "1": ("1\\n(47, 30)", "red", "white", False),
    "2": ("2\\n(29, 59)", "green", "black", False),
    "3": ("3\\n(56, 35)", "blue", "white", False),
    "2026": ("2026", "yellow", "black", True),
}

label_lines = []
for light, (label, fill, font, fixed) in node_styles.items():
    fixed_attr = "" if fixed else ", fixedsize=false"
    label_lines.append(
        f'    "{light}" [label="{label}", style=filled, fillcolor="{fill}", fontcolor="{font}"{fixed_attr}];'
    )
labels = "\n".join(label_lines)

print(
    f"""graph lights {{
    layout=neato;
    node [shape=circle, fixedsize=true];

{edges}

{labels}
}}"""
)

# manually look for 2026 yellow
# answer: 44,37
