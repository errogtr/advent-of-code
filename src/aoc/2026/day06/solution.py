import math
import re
from collections import defaultdict

import click

from aoc.utils import read_data, timer


@timer
def part1(data):
    # parse lights connections list
    lights = defaultdict(list)
    for line in data.splitlines():
        node, *links = map(int, re.findall(r"\d+", line))
        lights[node] += links
        for link in links:
            lights[link].append(node)

    # start with any light connected to only two other lights, i.e. a corner
    start = next(node for node, links in lights.items() if len(links) == 2)
    right, down = lights[start]
    grid = {start: (0, 0), right: (1, 0), down: (0, 1)}
    frontier = [right, down]
    while frontier:
        curr = frontier.pop(0)

        nodes = lights[curr]
        for node in nodes:
            if node in grid:
                continue

            frontier.append(node)
            node_links = lights[node]
            visited = [l for l in node_links if l in grid]
            if len(visited) == 1:
                x, y = grid[visited[0]]
                if x == 0:
                    grid[node] = (0, y + 1)
                else:  # y == 0
                    grid[node] = (x + 1, 0)
            else:
                max_x = max(grid[l][0] for l in visited)
                max_y = max(grid[l][1] for l in visited)
                grid[node] = (max_x, max_y)

    L = math.sqrt(len(lights))
    return next(l for l, (x, y) in grid.items() if (x, y) == (L // 2, L // 2))


@timer
def part2(data):
    # parse lights connections list
    lights = defaultdict(list)
    for line in data.splitlines():
        node, *links = map(int, re.findall(r"\d+", line))
        lights[node] += links
        for link in links:
            lights[link].append(node)

    # start with any light connected to only two other lights, i.e. a corner
    start = next(node for node, links in lights.items() if len(links) == 2)
    right, down = lights[start]
    grid = {start: (0, 0), right: (1, 0), down: (0, 1)}
    frontier = [right, down]
    while frontier:
        curr = frontier.pop(0)

        nodes = lights[curr]
        for node in nodes:
            if node in grid:
                continue

            frontier.append(node)
            node_links = lights[node]
            visited = [l for l in node_links if l in grid]
            if len(visited) == 1:
                x, y = grid[visited[0]]
                if x == 0:
                    grid[node] = (0, y + 1)
                else:  # y == 0
                    grid[node] = (x + 1, 0)
            else:
                max_x = max(grid[l][0] for l in visited)
                max_y = max(grid[l][1] for l in visited)
                grid[node] = (max_x, max_y)

    # for my input, I found that rotating clockwise around ID[1] once gave me the
    # correct positions for ID[2] and ID[3]
    x1, y1 = grid[1]
    a, b = 47 - x1, 30 - y1
    grid_translated = {n: (x + a, y + b) for n, (x, y) in grid.items()}
    grid_rotated = {n: (y + 17, -x + 77) for n, (x, y) in grid_translated.items()}
    return ",".join(str(x) for x in grid_rotated[2026])


@click.command()
@click.option("--example", is_flag=True)
def main(example: bool):
    data = read_data(__file__, example)

    # ==== PART 1 ====
    print(part1(data))

    # ==== PART 2 ====
    print(part2(data))


if __name__ == "__main__":
    main()
