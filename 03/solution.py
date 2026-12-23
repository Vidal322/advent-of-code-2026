def get_number_of_squares(forest):
    total = 0
    m = len(forest[0])
    n = len(forest)
    for i in range(m):
        for j in range(n):
            if forest[j][i] != "#":
                continue
            max_d = min(m - i, n - j)
            for d in range(1, max_d):
                if (
                    forest[j + d][i] == "#"
                    and forest[j + d][i] == forest[j + d][i + d]
                    and forest[j + d][i] == forest[j][i + d]
                ):
                    total += 1

    return total


def get_number_of_squares2(forest):
    total = 0
    m = len(forest[0])
    n = len(forest)
    for i in range(m):
        for j in range(n):
            if forest[j][i] != "#":
                continue
            for dx in range(1, m - i):
                for dy in range(n - j):
                    if (j + dy + dx >= n) or (i - dy < 0):
                        continue
                    if (
                        forest[j + dy][i + dx] == "#"
                        and forest[j + dy + dx][i + dx - dy] == "#"
                        and forest[j + dx][i - dy] == "#"
                    ):
                        total += 1

    return total


def main():
    forest = [[]]

    with open("input.txt") as f:
        forest = [list(line) for line in f.read().splitlines()]

    print(get_number_of_squares2(forest))


if __name__ == "__main__":
    main()
