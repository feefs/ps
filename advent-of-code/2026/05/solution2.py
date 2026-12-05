import collections
import pathlib

import util

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

button_strings = [button[1 : len(button) - 1] for button in lines[0].split()]
buttons = [util.parse_button(button_string) for button_string in button_strings]

seen = {0}
q = collections.deque([0])
while q:
    curr = q.popleft()
    for b in buttons:
        next_display_int = int(util.press_button(b, str(curr)))
        next_display_int = min(next_display_int, 9999)
        if next_display_int in seen:
            continue
        seen.add(next_display_int)
        q.append(next_display_int)

# answer: 40829482
print(sum(seen))
