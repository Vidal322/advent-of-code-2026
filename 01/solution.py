import heapq
from collections import Counter
from functools import reduce


def get_3_most_common(file_path):
    with open(file_path) as file:
        counts = Counter(line.strip() for line in file if line.strip())
    return reduce(
        lambda acc, item: acc * int(item[0]),
        heapq.nsmallest(3, counts.items(), key=lambda kv: kv[1]),
        1,
    )


def get_3_least_common(file_path):
    with open(file_path) as file:
        counts = Counter(line.strip() for line in file if line.strip())

    return reduce(
        lambda acc, item: acc * int(item[0]),
        heapq.nsmallest(3, counts.items(), key=lambda kv: kv[1]),
        1,
    )


def main():
    file_path = "input.txt"
    #   print(get_3_most_common(file_path))
    print(get_3_least_common(file_path))


if __name__ == "__main__":
    main()
