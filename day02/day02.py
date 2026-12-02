import sys

waypoints = ['r', 'o', 'y', 'g', 'b', 'v']

with open(sys.argv[1], "r") as file:
    program = list(file.read().strip())

way_pos = 1
distance = 0
for prog in program:
    for i in range(6):
        if prog == waypoints[way_pos%6]:
            distance += (way_pos - distance)
            way_pos += 1
            break
        way_pos += 1

print(f"part1: {distance}")

# rearrange program for part2
# (this only holds for inputs with at least 1 r)
# first, all r's, then v's, then b's, then g's, y's and o's
rc = program.count('r')
vc = program.count('v')
bc = program.count('b')
gc = program.count('g')
yc = program.count('y')
oc = program.count('o')

dists = [6*rc, 6*(vc-1), 6*(bc-1), 6*(gc-1), 6*(yc-1), 6*(oc-1)]

dist2 = -5
p_change = 5
for i, dist in enumerate(dists):
    if dist < 0:
        p_change -= 1
    if dist >= 0:
        dist2 += dist + p_change
        p_change = 5

print(f"part2: {dist2}")
