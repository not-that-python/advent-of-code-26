from pathlib import Path

f = open(Path(__file__).parent / "input.txt")
test_input = [line for line in f]
# test_input = ["#######",
# "#######",
# "#######",
# "#######",
# "#######",
# "#######",
# "#######"]

"""
was originally going to do a search arc from each hash hat i find, but i (my brother) had a better idea

search through every pair of points and check there exists a viable square from that pair of points.

find two points: (x1, y1) and (x2, y2) such that (x2, y2) comes after (x1, y1) via iteration. these points both have a tree at them.

dx = x2 - x1
dy = y2 -  y1

assume this is the top row of a square. find the other row of this square, which shoul dbe the poitns

(x1-dy, y1+dx) and (x2-dy, y2+dx)


i am just kind of going to assume that the negative numbers and cases where dx=0 or dy=0 will work themselves out.
of course, disregard any search co-ords that are out of bounds immediately.

there's only one square to search for for  each pair, and this square should be unique, so hopefully there's no necessary double searching.
"""

result = 0
for i in range(len(test_input)):
    line_search1 = list(test_input[i])
    for j in range(len(line_search1)):
        # find (i1, j1)
        (i1, j1) = (False, False)

        if test_input[i][j] == '#':
            (i1, j1) = (i, j)
            # keep searching for i2, j2
            for i2 in range(i1, len(test_input)):
                line_search2 = list(test_input[i2])
                for j2 in range(j1+1, len(line_search2)):

                    if test_input[i2][j2] == '#':
                        # found (i1, j1) and (i2, j2) now. now find di (dy) and dj (dx)
                        di = i2 - i1
                        dj = j2 - j1

                        # first check if the next two indices are out of bounds, then check if they both contain hashes

                        new_i1 = i1 + dj
                        new_i2 = i2 + dj
                        new_j1 = j1 - di
                        new_j2 = j2 - di

                        new_i1_in_bounds = new_i1 < len(test_input) and new_i1 >= 0
                        new_i2_in_bounds = new_i2 < len(test_input) and new_i2 >= 0
                        new_j1_in_bounds = new_j1 < len(line_search2) and new_j1 >= 0
                        new_j2_in_bounds = new_j2 < len(line_search2) and new_j2 >= 0

                        if (new_i1_in_bounds and new_i2_in_bounds and new_j1_in_bounds and new_j2_in_bounds):
                            if (test_input[new_i1][new_j1] == '#' and test_input[new_i2][new_j2] == '#'):
                                print(f"found square at {(j1, i1)}, {(j2, i2)}, {(new_j1, new_i1)}, {(new_j2, new_i2)}")
                                result += 1

print(result)