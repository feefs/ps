import pathlib

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

# r o y g b v
# 0 1 2 3 4 5
mapping = {v: i for i, v in enumerate("roygbv")}

curr_wp = "r"
result = 0
for wp in lines[0]:
    if wp == curr_wp:
        result += 6
    else:
        result += ((6 - mapping[curr_wp]) + mapping[wp]) % 6
        curr_wp = wp

# answer: 3625
print(result)
