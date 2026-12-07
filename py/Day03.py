# day 3

import os
script_dir = os.path.dirname(__file__)
input_rel_path = "\\inputs\\day03.txt"
input_abs_path = script_dir + "\\.." + input_rel_path

# parse input
lines = []
with open(input_abs_path, "r", encoding="utf-8") as file:
    for line in file:
        clean_line = line.strip()
        lines.append(clean_line)

#lines = ["#######",
#         "#######",
#         "#######",
#         "#######",
#         "#######",
#         "#######",
#         "#######"]

#lines = ["..#....",
#        "....#..",
#        ".#....#",
#        "...#...",
#        "#....#.",
#        "..#....",
#        "....#.."]

# create 2x2 list
tree_map = []
for line in lines:
    tree_map.append(list(line))
len_tree_map = len(tree_map)
width_tree_map = len(tree_map[0])

n_squares = 0
for i in range(0, len_tree_map - 1):
    print("starting row # " + str(i))
    for j in range(0, width_tree_map - 1):
        if tree_map[i][j] == "#":
            corner_1 = (i, j) # x, y
            
            for k in range(j + 1, width_tree_map): # horizontal iterator
                # PART 1 look for untilted squares
                if tree_map[i][k] == "#":
                    dist = k - j
                    if i + dist >= len_tree_map:
                        continue
                    if tree_map[i + dist][j] == "#" and tree_map[i + dist][k] == "#":
                        n_squares += 1

                # PART 2 look for tilted squares (comment out for part 1 answer only)
                for l in range(i + 1, len_tree_map): # vertical iterator
                    if tree_map[l][k] == '#':
                        corner_2 = (l, k);
                        horiz_diff = k - j
                        vert_diff = l - i
                        # apply the diffs with 90 deg rotations
                        if l + horiz_diff >= len_tree_map or k - vert_diff < 0:
                            continue
                        if tree_map[l + horiz_diff][k - vert_diff] != "#":
                            continue
                        corner_3 = (l + horiz_diff, k - vert_diff)
                        # we've verified point 3, all that's left is verifying point 4:
                        if i + horiz_diff >= len_tree_map or j - vert_diff < 0:
                            continue
                        if tree_map[i + horiz_diff][j - vert_diff] == "#":
                            n_squares += 1

            
print("n_squares: " + str(n_squares))

        