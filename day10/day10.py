import sys
import heapq as hq

dirs = [-1, 1, -1j, 1j]

def get_candidates(pos, paths, broadcast):
    res = []
    for d in dirs:
        if not broadcast:
            candidate = pos + d
            if candidate in paths:
                res.append(candidate)
        else:
            parallel_candidates = []
            for p in pos:
                c = p + d
                if c in paths:
                    parallel_candidates.append(c)
                else:
                    parallel_candidates.append(p)
            res.append(parallel_candidates)    

    return res

def find_shelter(robot, paths):
    moves = 0
    queue = [(robot, 0)]
    visited = {robot}
    while queue:
        pos, cost = queue.pop(0)
        if paths[pos] == 'S':
            moves += cost
            break
        for candidate in get_candidates(pos, paths, False):
            if candidate not in visited:
                visited.add(candidate)
                queue.append((candidate, cost+1))
    return moves

def broadcast_shelter(robots, dists, paths):
    f = max(dists[r] for r in robots)
    queue = [(f, 0, robots)]
    visited = {robots: 0}
    while queue:
        f, cost, cur = hq.heappop(queue)
        if f == cost:
            return f
        if cost > visited[cur]:
            continue
        for candidate in get_candidates(cur, paths, True):
            rs = frozenset(candidate)
            if visited.get(rs, cost + 2) > cost + 1:
                visited[rs] = cost + 1
                h = max(dists[r]  for r in rs)
                hq.heappush(queue, (cost+1+h, cost+1, rs))
    return f

with open(sys.argv[1], "r") as file:
    blocks = file.read().split("\n\n")

instructions = broadcast = 1
for i, block in enumerate(blocks):
    region = block.split()
    robots = []
    shelters = []
    paths = dict()
    H, W = len(region), len(region[0])
    for y, line in enumerate(region):
        for x, tile in enumerate(line):
            if tile == '#':
                continue
            if tile == '@':
                robots.append((y+x*1j))
            elif tile == 'S':
                shelters.append((y+x*1j))
            paths[(y+x*1j)] = tile


    move_count = []
    collective_moves = 0
    dists = {s: 0 for s in shelters}
    # do BFS for dists map, would solve part 1 as well
    q = list(dists)
    while q:
        p = q.pop(0)
        for d in dirs:
            n = p + d
            if n in paths and n not in dists:
                dists[n] = dists[p] + 1
                q.append(n)

    for i, robot in enumerate(robots):
        move_count.append(find_shelter(robot, paths))
    
    collective_moves = broadcast_shelter(frozenset(robots), dists, paths)

    instructions *= sum(move_count)
    broadcast *= collective_moves

print(f"part1: {instructions}")
print(f"part2: {broadcast}\n")


