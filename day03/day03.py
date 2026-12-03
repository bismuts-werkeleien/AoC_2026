import sys

with open(sys.argv[1], "r") as file:
    inputs = file.read().splitlines()

    trees = []
    for l, line in enumerate(inputs):
        for p in range(len(line)):
            if line[p] == '#':
                trees.append((l, p))

def calcSquares(trees):
    squares = 0
    
    for i, cur_pos in enumerate(trees):
        if i == len(trees)-1:
            break
        for tree in trees[i+1:]:
            # tree shall be in current row, right from cur_pos.
            # as soon as first tree isn't in same row, no other tree will be.
            if (tree[0] != cur_pos[0]):
                break
            dist = tree[1] - cur_pos[1]
            diag = (cur_pos[0] + dist, cur_pos[1] + dist)
            bottom = (cur_pos[0] + dist, cur_pos[1])
            if diag in trees and bottom in trees:
                squares += 1
    return squares

def calcRotSquares(trees):
    rots = 0
    for cur in trees:
        topRightCandidates = {
            x for x in trees if x[0] < cur[0] and x[1] > cur[1]
        }
        for x in topRightCandidates:
            # bottom left
            dist = tuple(map(lambda i, j: i-j, x, cur))
            bl = (cur[0] + dist[1], cur[1] - dist[0])
            if bl not in trees:
                continue
            else:
                # bottom right
                br = (x[0] + dist[1], x[1] - dist[0])
                if br in trees:
                    rots += 1
    return rots

squares = calcSquares(trees)
print(f"part1: {squares}")
print(f"part2: {squares + calcRotSquares(trees)}")

