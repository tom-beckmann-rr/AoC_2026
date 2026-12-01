
# day 1

import os
script_dir = os.path.dirname(__file__)
input_rel_path = "\\inputs\\day01.txt"
input_abs_path = script_dir + "\\.." + input_rel_path

# parse input
input = []
with open(input_abs_path, "r", encoding="utf-8") as file:
    for line in file:
        clean_line = line.strip()
        input.append(int(clean_line))

# find counts per type using dictionary
count_by_input = {}
for id in input:
    if id in count_by_input:
        count_by_input[id] += 1
    else:
        count_by_input[id] = 1


count_by_input_list = count_by_input.items()

# reverse sort list of tuples by values so it's biggest first
sorted_list = sorted(count_by_input_list, key=lambda x: x[1], reverse=True)

# part 1 is the product of the IDs for the first 3 elements
part_1_result = sorted_list[0][0] * sorted_list[1][0] * sorted_list[2][0]
print("part 1: " + str(part_1_result))

# part 2 is the product of the IDs for the last 3 elements
list_count = len(sorted_list)
part_2_result = sorted_list[list_count - 1][0] * sorted_list[list_count - 2][0] * sorted_list[list_count - 3][0]
print("part 2: " + str(part_2_result))