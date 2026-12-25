def parse(path):
    instructions = {}
    with open(path) as f:
        for line in f:
            words = line.split()
            instructions[words[0]] = words
    return instructions


instructions = parse("input.txt")

instructions["X"] = ["X", "is", "-7,+216", "from", "NP"]


def find_object(name):
    instruction = instructions[name]
    if "at" in instruction:
        values = instruction[3].split(",")
        return int(values[0]), int(values[1])

    elif "between" in instruction:
        return between(instruction[3], instruction[5])

    else:
        reference_x, reference_y = find_object(instruction[4])
        x, y = instruction[2].split(",")
        return reference_x + int(x), reference_y + int(y)


def between(object1, object2):
    x1, y1 = find_object(object1)
    x2, y2 = find_object(object2)

    return (x1 + x2) / 2, (y1 + y2) / 2


def main():

    print(find_object("SHOVEL"))
    print(find_object("X"))


if __name__ == "__main__":
    main()
