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

# create 2x2 list
tree_rows = []
for line in lines:
    tree_rows.append(list(line))
tree_map_len = len(tree_rows)
tree_edges_by_row = []
#  iterate over each "row" in the map and find tree positions
for tree_row in tree_rows:
    tree_pos_in_row = []
    for i in range(0, len(tree_row)):
        if tree_row[i] == "#":
            tree_pos_in_row.append(i)
    row_tree_edges = []
    len_tree_pos_in_row = len(tree_pos_in_row)
    for i in range(0, len_tree_pos_in_row):
        for j in range(i+1, len_tree_pos_in_row):
            row_tree_edges.append((tree_pos_in_row[i], tree_pos_in_row[j]))
    tree_edges_by_row.append(row_tree_edges)

# iterate over tree edges, calc distance between corners, and jump to the bottom edge if it exists and look for the same tuple
n_squares = 0
len_tree_edges_by_row = len(tree_edges_by_row)
for i in range(0, len_tree_edges_by_row):
    len_tree_edges_for_row = len(tree_edges_by_row[i])
    for j in range(0, len_tree_edges_for_row):
        edge = tree_edges_by_row[i][j]
        dist = edge[1] - edge[0]
        if i + dist >= len_tree_edges_by_row:
            continue
        lower_row_tree_edges = tree_edges_by_row[i + dist];
        for lower_edge in lower_row_tree_edges:
            if edge == lower_edge:
                n_squares += 1
                break

print("n_squares: " + str(n_squares))

# for i in range(0, tree_map_len):
#     row = tree_rows[i]
#     row_len = len(row)
#     # find tree pos
#     row_tree_pos = []
#     for j in range(0, row_len):
#         if row[j] == "#":
#             row_tree_pos.append(j)
#     len_row_tree_pos = len(row_tree_pos)
#     for j in range(0, len_row_tree_pos):
#         left_top_pos = row_tree_pos[j]
#         for k in range(j, len_row_tree_pos):
#             right_top_pos = row_tree_pos[k]
#             dist = k-j
#             if i + dist >= tree_map_len:
#                 continue
#             bottom_row = tree_rows[i + dist]


# n_squares = 0
# # simply iterate over each "row" in the map, and check to see if it's a square

# for i in range(0, tree_map_len):
#     row = tree_rows[i]
#     row_len = len(row)
#     # find tree pos
#     row_tree_pos = []
#     for j in range(0, row_len):
#         if row[j] == "#":
#             row_tree_pos.append(j)
#     len_row_tree_pos = len(row_tree_pos)
#     for j in range(0, len_row_tree_pos):
#         left_top_pos = row_tree_pos[j]
#         for k in range(j, len_row_tree_pos):
#             right_top_pos = row_tree_pos[k]
#             dist = k-j
#             if i + dist >= tree_map_len:
#                 continue
#             bottom_row = tree_rows[i + dist]

        

# # goal is to find each N x N matrix.

# # Boring, brute force...
# len_lines = len(lines)
# for i in range (0, len_lines):
#     top_line = input[i]
#     tree_locs = []
#     for j in range(0, len(line)):
#         if line[j] == '#':
#             tree_locs.append(j)
#     edges = [] # tuples
#     for j in range(0, len(tree_locs)):
#         for k in range(j+1, len(tree_locs)):
#             edges.append((tree_locs[j], tree_locs[k]))
#     for edge in edges:
#         dist = edge[1] - edge[0]
#         if i + dist < len_input:
#             bottom_line = lin

        