import sys

with open(sys.argv[1], "r") as file:
    buttons = file.read().split()

def microwave(value, press_count, sequence, visited):
    visited.add((value, press_count))
    if press_count == 0:
        sequence.add(value)
    else:
        for instr in buttons:
            new_value = '0'
            if instr[2] == ']':
                new_value = str(int(value + instr[1]))
            elif instr[2] == '-':
                new_value = value.replace(instr[1], instr[4])
            elif instr[1] == '*':
                new_value = str(int(value)*int(instr[2]))
            elif instr[1] == '/':
                new_value = str(int(value)//int(instr[2]))
            elif instr[1] == 'o':
                new_value = oct(int(value))[2:]
            elif instr[1] == 'b':
                if len(value) > 1:
                    new_value = value[:-1]
            press = press_count - 1
            if int(new_value) <= 9999 and (new_value, press) not in visited:
                sequence, _ = microwave(new_value, press, sequence, visited)
    return sequence, visited

press_count = 3
numbers, visited = microwave('0', press_count, set(), set())
print(f"part1: {sum(int(n) for n in numbers)}")

len_sequence = 0
while len_sequence < len(numbers):
    len_sequence = len(numbers)
    press_count += 1
    numbers, visited = microwave('0', press_count, numbers, visited)
print(f"part2: {sum(int(n) for n in numbers)}")
