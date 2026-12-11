import sys

costs = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
        '#': 0,
        '.': 0,
        }

position_cost = lambda y, x: (1 + y + 1000*x)

class DisjointSet:
    def __init__(self, pos):
        self.parent = {p: p for p in pos}
        self.rank = {p: 0 for p in pos}

    def find(self, item):
        if self.parent[item] == item:
            return item
        else:
            res = self.find(self.parent[item])
            self.parent[item] = res
            return res

    def union(self, set1, set2):
        root1 = self.find(set1)
        root2 = self.find(set2)
        if self.rank[root1] < self.rank[root2]:
            root1, root2 = root2, root1
        elif self.rank[root1] == self.rank[root2] and root1 != root2:
            self.rank[root1] += 1
        self.parent[root1] = root2

def check_surroundings(y, x, y_max, x_max, board):
    top, bottom, left, right = '', '', '', ''
    if y == 0:
        top = '#'
        bottom = board[(y+1,x)]
    elif y == y_max:
        bottom = '#'
        top = board[(y-1,x)]
    else:
        top = board[(y-1,x)]
        bottom = board[(y+1,x)]
    if x == 0:
        left = '#'
        right = board[(y,x+1)]
    elif x == x_max:
        right = '#'
        left = board[(y,x-1)]
    else:
        left = board[(y,x-1)]
        right = board[(y,x+1)]
    return [top, bottom, left, right]

def calc_cost(board):
    cost = 0
    for (y, x), tile in board.items():
        cost += costs[tile]*position_cost(y,x)
    return cost

def trace(board, max_vals, paths=None, loop=False):
    y_max, x_max = max_vals
    changed = True
    while changed:
        changed = False
        for (y, x), tile in board.items():
            if tile != '.':
                continue
            top, bottom, left, right = check_surroundings(y, x, y_max, x_max, board)
            c = None
            borders = [p in s for p,s in zip([top, bottom, left, right], ['#LJ-','#F7-','#J7|','#FL|'])]
            connected = [p in s for p,s in zip([top, bottom, left, right], ['F7|','LJ|','FL-','J7-'])]
            free = [p in s for p,s in zip([top, bottom, left, right], ['.F7|','.LJ|','.FL-','.J7-'])]

            if loop:
                if top in '.' and paths.find((y,x)) == paths.find((y-1,x)): borders[0] = True
                if bottom in '.' and paths.find((y,x)) == paths.find((y+1,x)): borders[1] = True
                if left in '.' and paths.find((y,x)) == paths.find((y,x-1)): borders[2] = True
                if right in '.' and paths.find((y,x)) == paths.find((y,x+1)): borders[3] = True

            if borders[0] and borders[1]: c = '-'
            if borders[2] and borders[3]: c = '|'

            if borders[0] and free[1] and borders[2] and free[3]: c = 'F'
            if borders[0] and free[1] and borders[3] and free[2]: c = '7'
            if borders[1] and free[0] and borders[2] and free[3]: c = 'L'
            if borders[1] and free[0] and borders[3] and free[2]: c = 'J'

            if connected[0] and connected[2]: c = 'J'
            if connected[0] and connected[3]: c = 'L'
            if connected[1] and connected[2]: c = '7'
            if connected[1] and connected[3]: c = 'F'
           
            if connected[0] and connected[1]: c = '|'
            if connected[2] and connected[3]: c = '-'

            if c is not None:
                changed = True
                board[(y,x)] = c
                if loop:
                    # union merge newly connected positions
                    if c in "LJ|" and (y-1, x) in board: paths.union((y,x),(y-1,x))
                    if c in "F7|" and (y+1, x) in board: paths.union((y,x),(y+1, x))
                    if c in "J7-" and (y, x-1) in board: paths.union((y,x),(y,x-1))
                    if c in "FL-" and (y, x+1) in board: paths.union((y,x),(y, x+1))

    return board

with open(sys.argv[1], "r") as file:
    lines = [list(line) for line in file.read().splitlines()]
    y_max, x_max = len(lines)-1, len(lines[0])-1

board = dict()
for y, line in enumerate(lines):
    for x, tile in enumerate(line):
        board[(y, x)] = tile

deduced = trace(board, (y_max, x_max))
print(f"part 1 (partially repaired board): {calc_cost(deduced)}")

# --------------- part 2
paths = DisjointSet(board.keys())
for (y, x), con in board.items():
    # union merge connections which are already known
    if con in "LJ|" and (y-1, x) in board: paths.union((y,x),(y-1,x))
    if con in "F7|" and (y+1, x) in board: paths.union((y,x),(y+1, x))
    if con in "J7-" and (y, x-1) in board: paths.union((y,x),(y,x-1))
    if con in "FL-" and (y, x+1) in board: paths.union((y,x),(y, x+1))

repaired = trace(board, (y_max, x_max), paths, True)
print(f"part 2 (fully repaired board): {calc_cost(repaired)}")

