# day 4
# answer 8010 is too high
# answer 7556 is too low

import os
import math

def find_min_inst_for_line(line):
    chars = list(line)
    len_chars = len(chars)
    tmp_chars = ""
    for i in range(0, len_chars):
        tmp_chars += (chars[i]) # append str
        tmp_line = ""
        len_tmp_line = 0
        while len_tmp_line < len_line:
            tmp_line += tmp_chars
            len_tmp_line = len(tmp_line)
        if line in tmp_line:
            print(" n_ins + " + str(len(tmp_chars)))
            return len(tmp_chars)

script_dir = os.path.dirname(__file__)
input_rel_path = "\\inputs\\day04.txt"
input_abs_path = script_dir + "\\.." + input_rel_path

# parse input
lines = []
with open(input_abs_path, "r", encoding="utf-8") as file:
    for line in file:
        clean_line = line.strip()
        lines.append(clean_line)

# part 2 - join lines.
lines = ["".join(lines)]

# example
#lines = ["?g?oy?v"] # requires 4
#lines = ["rgbrgbrgbr",
#         "?rv",
#         "o??v???y",
#         "??bg?v??",
#         "??b?????",
#         "???"]

# find fewest instructions per line
len_lines = len(lines)
n_ins = 0
for i_line in range(0, len_lines):
    # the problem is upper bounded by the length of the line.
    line = lines[i_line]
    len_line = len(line)
    print("processing line " + str(i_line + 1) + ": " + line)
    
    chars = list(line)
    smallest_ins_set = -1
    for j in range(1, len_line): # j is the number of elements per div, or instructions if valid answer found
        div_lines = []
        curr_pos = 0
        while curr_pos < len_line:
            div_lines.append(line[curr_pos:curr_pos+j])
            curr_pos += j

        print("   div: " + str(div_lines))

        len_div = len(div_lines[0])
        n_divs = len(div_lines)
        all_matching = True
        for k in range(0, len_div):
            first_letter = div_lines[0][k]
            all_matching = True
            for l in range(1, n_divs):
                next_letter = "?"
                if k < len(div_lines[l]):
                    next_letter = div_lines[l][k]
                if first_letter != next_letter and first_letter != "?" and next_letter != "?":
                    all_matching = False
                    break
                if first_letter == "?": # only update first letter if it's a ?
                    first_letter = next_letter
            if all_matching == False:
                break

        if all_matching:
            smallest_ins_set = j
            break
    
    if smallest_ins_set == -1:
        smallest_ins_set = len_line

    print(" n_ins + " + str(smallest_ins_set))
    n_ins += smallest_ins_set


print("n_ins: " + str(n_ins))
    


# All my horrible, close-ish attempts kept below as a funny historical record...
# Overall lessons learned:
# 1. Recognized the upper limit of the problem (length of each line), but was too greedy in implementation
# 2. Transitive property. No need to continually update the comparison character if it's already not a "?". 
#    Doing so leaves the implementation vulnerable to bar codes like '?r?g?b?v?i?", where the answer suggested
#    would say you only need a single character because you've introduced a moving target.
# 3. 


        #stop = 0
        #n_divs_req = math.ceil(len_line/8)
        #curr_pos = 0
        #for k in range(0, n_divs_req):
        #    div_lines.append([])
        #    for l in range(0, j):
        #        div_lines[k] = 
        #        curr_pos += 1

        #stop = 0

    #unique_chars = set(chars)
    #if len(unique_chars) == 1:
    #    print(" n_ins + " + str(1))
    #    n_ins += 1
    #    continue
    #unique_char_count = len(unique_chars)
    #if chars.count("?") > 0 and unique_char_count > 0:
    #    unique_char_count -= 1
    #for j in range(unique_char_count - 1, len_line):
    #    divisor = j+1
    #    print(line[0:divisor])
    #    print(line[divisor:len_line])
    #    issue_found = False
    #    for k in range(0, len_line - divisor):
    #        if chars[k] != "?" and k + divisor < len_line and chars[k + divisor] != "?" and chars[k] != chars[k + divisor]:
    #            issue_found = True
    #            break
    #    if issue_found:
    #        continue
    #    else:
    #        print(" n_ins + " + str(divisor))
    #        n_ins += divisor
    #        break

# BACKUP
#for i_line in range(0, len_lines):
#    # the problem is upper bounded by the length of the line.
#    line = lines[i_line]
#    len_line = len(line)
#    print("processing line " + str(i_line + 1) + ": " + line)
    
#    chars = list(line)
#    unique_chars = set(chars)
#    if len(unique_chars) == 1:
#        print(" n_ins + " + str(1))
#        n_ins += 1
#        continue
#    unique_char_count = len(unique_chars)
#    if chars.count("?") > 0 and unique_char_count > 0:
#        unique_char_count -= 1
#    for j in range(unique_char_count - 1, len_line):
#        divisor = j+1
#        issue_found = False
#        for k in range(0, len_line - divisor):
#            if chars[k] != "?" and k + divisor < len_line and chars[k + divisor] != "?" and chars[k] != chars[k + divisor]:
#                issue_found = True
#                break
#        if issue_found:
#            continue
#        else:
#            print(" n_ins + " + str(divisor))
#            n_ins += divisor
#            break 

    #ques_count = line.count("?")
    ## easy case number 1: all characters are ? - pick any letter, only 1 inst required.
    ## easy case number 2: all but 1 character are ? - assume you pick the right letter
    #if ques_count + 1 >= len_line:
    #    print(" n_ins + 1")
    #    n_ins += 1
    #    continue

    #chars = list(line)
    ## easy case number 3: if no characters are ?, find the shortest repeatable sequence.
    #if ques_count == 0:
    #    n_ins += find_min_inst_for_line(line)
    #    continue

    #    #tmp_chars = ""
    #    #easy_case_found = False
    #    #for i in range(0, len_line):
    #    #    tmp_chars += (chars[i]) # append str
    #    #    tmp_line = ""
    #    #    len_tmp_line = 0
    #    #    while len_tmp_line < len_line:
    #    #        tmp_line += tmp_chars
    #    #        len_tmp_line = len(tmp_line)
    #    #    if line in tmp_line:
    #    #        print(" n_ins + " + str(len(tmp_chars)))
    #    #        n_ins += len(tmp_chars)
    #    #        easy_case_found = True
    #    #        break
    #    #if easy_case_found:
    #    #    continue
   
    ## base work for other cases
    #ques_char_loc = []
    #letter_loc = []
    #letter_set = set()
    #for i in range(0, len(chars)):
    #    if chars[i] == "?":
    #        ques_char_loc.append(i)
    #    else:
    #        letter_set.add(chars[i])
    #        letter_loc.append(i)

    #len_ques_char_loc = len(ques_char_loc)
    #len_letter_loc = len(letter_loc)
    #len_letter_set = len(letter_set)
    
    #if len_ques_char_loc > 0 and ques_char_loc[0] == 0 and ques_char_loc[len_ques_char_loc-1] == len_line - 1:
    #    # embedded letters - find the longest span
    #    ins = letter_loc[len_letter_loc - 1] - letter_loc[0] + 1
    #    print(" n_ins + " + str(ins))
    #    n_ins += ins
    #    continue

    ## all leading 
    #if (len_ques_char_loc > 0 and len_letter_loc > 0 and ques_char_loc[0] == 0 and ques_char_loc[len_ques_char_loc-1] == letter_loc[0] - 1):
    #    # find the shortest instruction set to reflect the characters
    #    print("condition found...")
    #    continue

    #if len_letter_loc > 1 and letter_loc[0] == 0 and letter_loc[len_letter_loc - 1] == len_line - 1:
    #    print("found...")


    # easy case #4 - if trailing ? only, just repeat the non-? at the beginning.
    # FALSE, consider rvr????? -> this should be rv
    #len_ques_char_loc = len(ques_char_loc)
    #if len_ques_char_loc > 0 and ques_char_loc[0] + len_ques_char_loc == len_line:

    #    print(" n_ins + " + str(ques_char_loc[0]))
    #    n_ins += ques_char_loc[0]
    #    continue

    # easy case #5 - if leading ? only, ju

    ## hard case: find positions of ? characters
    #ques_char_loc = []
    #char_set = set()
    #curr_ques_start = -1
    #for i in range(0, len(chars)):
    #    if chars[i] == "?":
    #        ques_char_loc.append(i)
    #    else:
    #        char_set.add(chars[i])
    #ques_start_and_len = []
    #for i in range(0, len ques_char_loc):






        