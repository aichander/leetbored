from collections import Counter
import math

with open('inputs/aoc_d1.txt', 'r') as file:
    int_list = [int(x) for x in file.read().splitlines()]

counted_list = Counter(int_list)
keys = []
for key, value in counted_list.most_common(3):
    keys.append(key)

## Part 2
# for key, value in counted_list.most_common()[:-4:-1]:
#     keys.append(key)

print(math.prod(keys))
