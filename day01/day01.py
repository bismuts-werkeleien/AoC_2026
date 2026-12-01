import sys
from collections import defaultdict

with open(sys.argv[1], "r") as file:
    inputs = file.read().splitlines()

ids = defaultdict(int)
for inp in inputs:
    ids[int(inp)] += 1

sorted_list = sorted(ids.items(), key=lambda kv: kv[1], reverse=True)
print(f"part1: {sorted_list[0][0]*sorted_list[1][0]*sorted_list[2][0]}")
print(f"part2: {sorted_list[-1][0]*sorted_list[-2][0]*sorted_list[-3][0]}")

