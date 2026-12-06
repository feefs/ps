import pathlib

lines = pathlib.Path(__file__).with_name("input.txt").read_text().splitlines()


def min_instruction_length(barcode: str) -> int:
    n = len(barcode)
    for sequence_length in range(1, n + 1):
        if all(
            # every "column" of characters has at most 1 color (minus question marks)
            # means the instruction sequence works
            len(set(barcode[offset:n:sequence_length]) - {"?"}) <= 1
            for offset in range(sequence_length)
        ):
            return sequence_length
    return n


result = 0
for barcode in lines:
    result += min_instruction_length(barcode)

# answer: 8124
print(result)
