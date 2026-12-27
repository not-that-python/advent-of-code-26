from pathlib import Path

f = open(Path(__file__).parent / "input.txt")

test_input = f.read()
# test_input = "vbgyor"

repeat_string = list("roygbv")
cur_char = 'r'

result = 0
for i, next_char in enumerate(list(test_input)):
    cur_char_pos = repeat_string.index(cur_char)
    next_char_pos = repeat_string.index(next_char)

    dist = next_char_pos - cur_char_pos
    print(f"distance between {cur_char} and {next_char}: {dist}")
    if dist <= 0:
        dist = 6 + dist
        print(f"required updating: dist is now {dist}")

    result += dist

    cur_char = next_char

print(result)