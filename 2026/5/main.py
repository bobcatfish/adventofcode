#!/usr/bin/env python3


from collections import namedtuple


MAX = 3
DIGIT_MAX = 4


Command = namedtuple("Command", ["string", "func"])


def parse_command(c):
    if c == 'bksp':
        return Command(
            c, lambda value: value[:-1] if len(value[:-1]) > 0 else "0")
    elif c == 'oct':
        return Command(
            c, lambda value: oct(int(value))[2:])
    elif "->" in c:
        nums = [str(x) for x in c.split("->")]
        return Command(
            c, lambda value: value.replace(nums[0], nums[1]))
    elif c.startswith("/"):
        denom = int(c[1:])
        return Command(
            c, lambda value: str(int(value) // denom))
    elif c.startswith("*"):
        mult = int(c[1:])
        return Command(
            c, lambda value: str(int(value) * mult))
    else:
        return Command(
            c, lambda value: c if value == "0" else  value + c)


def get_combos(commands, max):
    result = []

    def backtrack(current_combo):
        if len(current_combo) > 0 and (max > 0 and  len(current_combo) <= max):
            result.append(list(current_combo))
        if max > 0 and len(current_combo) == max:
            return
        
        for command in commands:
            current_combo.append(command)
            # include current positoin to allow duplicates
            backtrack(current_combo)
            current_combo.pop()

    backtrack([])
    return result


def do_funcs(combos):
    nums = set()
    for combo in combos:
        value = "0"
        for command in combo:
            new_value = command.func(value)
            if len(new_value) <= DIGIT_MAX:
                value = new_value
        nums.add(int(value))

    print(sorted(nums))
    print(sum(nums))

if __name__ == "__main__":
    command_strs = []
    with open("input.txt") as f:
        line = f.readline()
        for c in line.split(" "):
            command_strs.append(c.strip()[1:-1])

    commands = []
    for command_str in command_strs:
        commands.append(parse_command(command_str))

    do_funcs(get_combos(commands, MAX))
    do_funcs(get_combos(commands, 0))
