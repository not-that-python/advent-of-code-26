from pathlib import Path

f = open(Path(__file__).parent / "input.txt")

test_input = f.read()
# test_input = "rybryb"
new_input = ""

repeat_string = list("roygbv")

def find_dist(cur_char, next_char):
    cur_char_pos = repeat_string.index(cur_char)
    next_char_pos = repeat_string.index(next_char)
    dist = next_char_pos - cur_char_pos
    if dist <= 0:
        dist = 6 + dist
    return dist


cur_char = 'r'
result = 0
while True:
    cur_char_pos = repeat_string.index(cur_char)

    next_char_pos = cur_char_pos + 0
    next_char = repeat_string[next_char_pos]
    print(f"current characer: {cur_char}\nnext character: {next_char}")

    while not next_char in test_input:
        print("going to change next_char")
        next_char_pos -= 1
        next_char = repeat_string[next_char_pos]

    new_input += next_char
    test_input = test_input.replace(next_char, '', 1)
    print(test_input)
    result += find_dist(cur_char, next_char)
    cur_char = next_char

    print()
    if len(test_input) == 0:
        break
print(new_input)
print(result)
    