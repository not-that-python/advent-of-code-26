from pathlib import Path

f = open(Path(__file__).parent / "input.txt")
test_input = [line for line in f]
# test_input = ["#####",
# "#####",
# "#####",
# "#####",
# "#####"]

"""
iterate over each characgter. if it's a hash:
take the position of this hash to be (i, j).
increment a value k and check that all of (i+k, j), (i, j+k) and (i+k, j+k) are also hashes.
do this until either i+k = the length of the array or j+k = the length of any one line in the array
everytime a hash is found, add 1 to some counter.
"""

result = 0
for i in range(len(test_input)):
    line = list(test_input[i])
    for j in range(len(line)):

        if test_input[i][j] == '#':
            # iterate over some value k until the edges of the array are reached.
            k = 0
            while (i+k < len(test_input)-1 and j+k < len(line)-1):
                k += 1
                if (test_input[i+k][j] == '#' and test_input[i][j+k] == '#' and test_input[i+k][j+k] == '#'):
                    result += 1

print(result)