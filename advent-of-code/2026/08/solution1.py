import pathlib

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

seed = lines[0].split()[1]
password_start_index = int(lines[1].split()[2]) - 1
password_length = int(lines[2].split()[2])

result = list(seed)
i = 0
while len(result) < password_start_index + password_length:
    result.extend(reversed(result[i : i + (i + 1)]))
    i += 1

# answer: tpnvcjwbjtbvcjtp
print("".join(result[password_start_index : password_start_index + password_length]))
