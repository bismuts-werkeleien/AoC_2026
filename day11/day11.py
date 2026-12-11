import sys

plus = lambda a, b: a + b
plus_lt = lambda a, b, c, d, e: a + b if c < d else e
plus_gt = lambda a, b, c, d, e: a + b if c > d else e
minus = lambda a, b: a - b
minus_lt = lambda a, b, c, d, e: a - b if c < d else e
minus_gt = lambda a, b, c, d, e: a - b if c > d else e

with open(sys.argv[1], "r") as file:
    rules = [line.split() for line in file.read().splitlines()]


def get_item_location(init_val):
    acc = init_val
    for rule in rules:
        #cc = acc|int op acc|int [if acc comp int]
        a = b = c = d = 0
        a = int(rule[2]) if rule[2] != 'acc' else acc
        b = int(rule[4]) if rule[4] != 'acc' else acc
        if len(rule) > 5:
            c = int(rule[6]) if rule[6] != 'acc' else acc
            d = int(rule[8]) if rule[8] != 'acc' else acc

        if rule[3] == '+':
            if len(rule) > 5:
                acc = plus_lt(a,b,c,d,acc) if rule[7] == '<' else plus_gt(a,b,c,d,acc)
            else:
                acc = plus(a,b)
        else:
            if len(rule) > 5:
                acc = minus_lt(a,b,c,d,acc) if rule[7] == '<' else minus_gt(a,b,c,d,acc)
            else:
                acc = minus(a,b)

    return acc

def get_interval_locations(target):
    intervals = [target, target + 1]
    for rule in reversed(rules):
        # acc = acc|int op acc|int [if acc comp int]
        if rule[3] == '+':
            # new_acc = acc|int + acc|int
            # -> prev_acc = acc - int
            previous = [val - int(rule[4]) for val in intervals]
        else:
            # new_acc = acc|int - acc|int
            # -> prev_acc = int - acc
            # +1 for interval borders
            previous = [int(rule[2]) - val + 1 for val in intervals[::-1]]
        
        # no conditional, so simply apply arithmetic
        if len(rule) == 5:
            intervals = previous
            continue
        
        # conditional adds new intervals -> order and merge them
        # acc = new_acc if acc comp int
        # -> '>' means acc > int to accept new_acc. acc == previous -> R
        # -> '<' means acc < int to accept new_acc. acc == previous -> L
        L, R = (intervals, previous) if rule[7] == '>' else (previous, intervals)
        # cutoff is the comp value. To not overlap, +1 for cases '>'
        cutoff = int(rule[8]) + 1 if rule[7] == '>' else int(rule[8])

        # prune the intervals to fulfil comparison 
        # -> for '<': L := previous < int-1 and R := intervals > int-1
        # -> for '>': L := intervals < int+1 and R := previous > int+1
        L = [l for l in L if l < cutoff]
        R = [r for r in R if r > cutoff]
        # intervals need to be pairs, so include comp value/cutoff if necessary
        is_even = (len(L) + len(R)) % 2
        intervals = L + [cutoff] * is_even + R

    return intervals

target = 2026
print(f"part1 - misremembered location for item {target}: {get_item_location(target)}")

locations = get_interval_locations(target)
num_locations = 0
for l, r in zip(locations[::2], locations[1::2]):
    #num_locations += len(range(l,r))
    num_locations += r - l

print(f"part 2 - num locations for item {target}: {num_locations}")
