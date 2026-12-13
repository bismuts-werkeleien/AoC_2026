import sys
import heapq as hq
from collections import deque
from functools import cache

# up, down, left, right
dirs = [-1, 1, -1j, 1j]

def BFS(room, pos):
    q = deque([])
    q.append((0, pos))
    seen = dict()
    while q:
        cost, p = q.popleft()
        if p in seen: continue
        seen[p] = cost
        for d in dirs:
            n = p + d
            if n in room:
                q.append((cost+1, n))
    return seen


with open(sys.argv[1], "r") as file:
    rooms = file.read().split("\n\n\n")

recursive_rooms = dict()
mundane_dists = dict()
for i, room in enumerate(rooms):
    block = room.split("\n\n")
    room_name = block[0][6]
    recursive_rooms[room_name] = dict()
    for y, rec_line in enumerate(block[1].split()):
        for x, tile in enumerate(rec_line):
            recursive_rooms[room_name][(y+x*1j)] = tile

    b = block[2].split()
    height, width = len(b), len(b[0])
    assert height == width # rooms need to be quadratic for expansion
    assert height % 2 != 0 # rooms need to have a middle for the opening

    mundane_rooms = dict()
    openings = [0,0,0,0]
    for y, mund_line in enumerate(b):
        for x, tile in enumerate(mund_line):
            if tile == '.':
                mundane_rooms[(y+x*1j)] = tile
                # each side has only one opening
                if y == 0:
                    openings[0] = y+x*1j
                if y == height-1:
                    openings[1] = y+x*1j
                if x == 0:
                    openings[2] = y+x*1j
                if x == width-1:
                    openings[3] = y+x*1j

    mundane_dists[room_name] = dict()
    for i, o in enumerate(openings):
        distance = BFS(mundane_rooms, o)
        for k, p in enumerate(openings):
            # prevent going back
            if i < k:
                d = distance.get(p, None)
                if d is not None:
                    mundane_dists[room_name][(i,k)] = d
                    mundane_dists[room_name][(k,i)] = d

@cache
def warp(room_name, depth, start, end):
    if depth == 0:
        # mundane room dist
        res = mundane_dists[room_name].get((start, end), None)
        return res
    queue = []
    visited = set()
    ends = set()
    # valid openings always need to be in the middle of the room
    steps = {
            0: 0+(width//2)*1j,
            1: height-1+(width//2)*1j,
            2: (height//2)+0j,
            3: (height//2)+(width-1)*1j,
    }
    s = steps[start]
    hq.heappush(queue, (0, s.real, s.imag, start))
    ends.add((steps[end], end))
    while queue:
        cost, pos_r, pos_i, opening = hq.heappop(queue)
        if not (0 <= pos_r < height and 0 <= pos_i < width):
            continue
        pos = pos_r + pos_i*1j
        if (pos, opening) in ends:
            return cost
        if (pos, opening) in visited:
            continue
        visited.add((pos, opening))
        
        # recusivly expand for each opening of current room
        for new_opening in range(4):
            if new_opening != opening:
                c = warp(recursive_rooms[room_name][pos], depth-1, opening, new_opening)
                if c is not None:
                    hq.heappush(queue, (cost+c, pos.real, pos.imag, new_opening))
        
        # change room
        new_opening = {0: 1, 1: 0, 2: 3, 3: 2}[opening]
        n = dirs[opening] + pos
        hq.heappush(queue, (cost+1, n.real, n.imag, new_opening))


num_recursions = 9
#num_recursions = 1

steps = warp('T', num_recursions, 2, 3)
print(f"part1: {steps}")
