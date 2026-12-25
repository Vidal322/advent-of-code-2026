import math
from collections import defaultdict


def get_center(map, size):
    corners = []
    for key in map:
        if len(map[key]) == 2:
            corners.append(key)
        if len(corners) == 3:
            break
    result1 = bfs(map, corners[0], size - 1)
    result2 = bfs(map, corners[1], size - 1)
    result3 = bfs(map, corners[2], size - 1)

    for e in result1:
        if e in result2 and e in result3:
            return e


def bfs(adj, start, distance):
    seen = set()
    level = [start]
    seen.add(start)

    for _ in range(distance):
        next_level = []
        for val in level:
            for neighbor in adj[val]:
                if not neighbor in seen:
                    next_level.append(neighbor)
                    seen.add(neighbor)
        level = next_level
    return set(level)


def parse(path):
    graph = defaultdict(list)
    with open(path) as f:
        for line in f:
            light, neighbours = line.strip().split("-")
            for n in neighbours.split(","):
                graph[int(light)].append(int(n))
                graph[int(n)].append(int(light))
    return graph


def main():
    map = parse("input.txt")
    size = len(map)
    val = get_center(map, int(math.sqrt(size)))
    print(val)


if __name__ == "__main__":
    main()
