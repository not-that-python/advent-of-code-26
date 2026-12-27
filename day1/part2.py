from pathlib import Path

f = open(Path(__file__).parent / "input.txt")
test_input = [int(line) for line in f]

# test_input = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]

count_dict = {id:0 for id in list(set(test_input))}

for id in test_input:
    count_dict[id] += 1

result = 1

print(count_dict)

for _ in range(3):
    min_key = min(count_dict, key=count_dict.get)
    result *= min_key
    del count_dict[min_key]

print(result)