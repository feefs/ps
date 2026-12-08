import math
import pathlib

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

seed = lines[0].split()[1]
password_start_index = int(lines[1].split()[2]) - 1 + (100_000_000_000_000)
password_length = int(lines[2].split()[2])


# inverse triangular number formula: N = (sqrt(8T + 1) - 1) / 2, where
# triangular number T is located at position N
# N = 1, T = 1              [0]
# N = 2, T = 3 (1+2)        [1,2]
# N = 3, T = 6 (1+2+3)      [3,4,5]
# N = 4, T = 10 (1+2+3+4)   [6,7,8,9]
# N = 5, T = 15 (1+2+3+4+5) [10,11,12,13,14]
# ...
def copied_from(i: int) -> str:
    if i < len(seed):
        return seed[i]
    t = i - len(seed)
    n = (math.isqrt((8 * t) + 1) - 1) // 2
    # n is how many triangle numbers are completely behind i (N = n + 1)
    # subtract that to find x, the index in the current triangle number n + 1
    x = t - (n * (n + 1) // 2)

    return copied_from(
        n  # start at Nth letter
        + n  # end of the N letters starting from the Nth letter
        - x  # subtract the index in the current triangle number n + 1
    )


result = []
for i in range(password_start_index, password_start_index + password_length):
    result.append(copied_from(i))

# answer: vbtjwbpnjcjwbpnv
print("".join(result))
