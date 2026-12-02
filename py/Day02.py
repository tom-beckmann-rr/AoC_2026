
# day 2

import os
script_dir = os.path.dirname(__file__)
input_rel_path = "\\inputs\\day02.txt"
input_abs_path = script_dir + "\\.." + input_rel_path

# parse input
input = []
with open(input_abs_path, "r", encoding="utf-8") as file:
    for line in file:
        clean_line = line.strip()
        input.append(clean_line)

# there is only a single line in this file...
#instructions = ['r','o','y','g','b','v'] # yields 11
#instructions = ['v','b','g','y','o','r']  # yields 30
#instructions = ['v','v','v','v','v','v']  # yields 35
#instructions = ['r', 'y', 'b', 'r', 'y', 'b']
instructions = list(input[0])
waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
curr_pos = 0 #waypoints.index(instructions[0])
dist_traveled = 0
instruction_count = len(instructions)
print("len(instructions):" + str(instruction_count))

# part 1
for i in range(0, instruction_count, 1):
    #print(i)
    next_pos = waypoints.index(instructions[i])
    tmp_dist_traveled = next_pos - curr_pos
    if tmp_dist_traveled <= 0:
        tmp_dist_traveled += 6
    dist_traveled += tmp_dist_traveled
    curr_pos = next_pos
    #print("distance traveled after " + str(i) + ": " + str(dist_traveled))

print("part 1 distance traveled: " + str(dist_traveled))

#part 2

# find the frequency of instructions like IDs for day 1
count_by_instruction = {}
for instruction in instructions:
    if instruction in count_by_instruction:
        count_by_instruction[instruction] += 1
    else:
        count_by_instruction[instruction] = 1

# init position is 'r', so 'r' moves the farthest, followed by the char before 'r', and so forth
new_instructions = []
curr_pos = 0
while len(new_instructions) < instruction_count:
    # find the next farthest instruction
    waypoint = waypoints[curr_pos]
    if waypoint in count_by_instruction:
        for i in range(0, count_by_instruction[waypoint]):
            new_instructions.append(waypoint)
    curr_pos-=1 # the next furthest instruction would be the color before
    if curr_pos < 0:
        curr_pos += 6
    elif curr_pos == 0:
        break

# re-run part 1 to get part 2 answer.
curr_pos = 0
dist_traveled = 0
for i in range(0, instruction_count, 1):
    #print(i)
    next_pos = waypoints.index(new_instructions[i])
    tmp_dist_traveled = next_pos - curr_pos
    if tmp_dist_traveled <= 0:
        tmp_dist_traveled += 6
    dist_traveled += tmp_dist_traveled
    curr_pos = next_pos
    #print("distance traveled after " + str(i) + ": " + str(dist_traveled))

print("part 2 distance traveled: " + str(dist_traveled))