import itertools
import pathlib

import util

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()

button_strings = [button[1 : len(button) - 1] for button in lines[0].split()]
buttons = [util.parse_button(button_string) for button_string in button_strings]

numbers = set()
for presses in range(1, 4):
    for sequence in itertools.product(buttons, repeat=presses):
        display = "0"
        for button in sequence:
            display = util.press_button(button, display)
        numbers.add(int(display))

# answer: 19096
print(sum(numbers))
