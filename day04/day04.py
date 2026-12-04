import sys

#colors = ['r', 'o', 'y', 'g', 'b', 'v']

with open(sys.argv[1], "r") as file:
    codes = file.read().splitlines()
    codes2 = "".join(codes)

def has_collision(seq_len, col_pos):
    seq_hash = dict()
    for pos, color in col_pos:
        if pos % seq_len in seq_hash.keys() and seq_hash[pos % seq_len] != color:
            return True
        seq_hash[pos % seq_len] = color
    return False

def get_min_instr_window(code: str) -> int:
    col_pos = []
    colors = set()
    for i, bc in enumerate(code):
        if bc == '?':
            continue
        colors.add(bc)
        col_pos.append((i, bc))
    if len(colors) <= 1:
        return 1
    for seq_len in range(len(colors), len(code)):
        if not has_collision(seq_len, col_pos):
            return seq_len
    return len(code)

instructions = sum(get_min_instr_window(code) for code in codes)
print(f"part1: {instructions}")
print(f"part2: {get_min_instr_window(codes2)}")

