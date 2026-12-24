import sys


def calculate_number(button, number):
    result = number

    if "/" in button:
        result = number // int(button[1:])
    elif "*" in button:
        result = number * int(button[1:])
    elif "->" in button:
        result = int(str(number).replace(button[0], button[3]))
    elif button == "bksp":
        if number / 10 < 1:
            result = 0
        else:
            result = int(str(number)[:-1])
    elif button == "oct":
        result = int(oct(number)[2:])
    else:
        if number == 0:
            result = int(button)
        else:
            result = int(str(number) + button)
    return result


numbers = set()


def get_all_possible_numbers(number, buttons):
    if number > 9999:
        return
    if number in numbers:
        return

    numbers.add(number)

    for b in buttons:
        result = calculate_number(b, number)

        get_all_possible_numbers(result, buttons)


def main():
    sys.setrecursionlimit(20000)
    with open("input.txt") as f:
        buttons = [button.strip("[]") for button in f.read().split()]

    get_all_possible_numbers(0, buttons)
    total = 0
    for e in numbers:
        total += e
    print(f"result1: {total}")


if __name__ == "__main__":
    main()
