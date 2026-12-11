import heapq

import click
from tqdm import tqdm

from aoc.utils import read_data, timer


def parse(region_map):
    region, robots, shelters = [], [], []
    for y, line in enumerate(region_map.splitlines()):
        row = []
        for x, c in enumerate(line):
            if c == "@":
                robots.append((x, y))
            if c == "S":
                shelters.append((x, y))
            row.append(c)
        region.append(row)
    return region, robots, shelters


@timer
def part1(data):
    min_instructions = 1
    for region_map in data.split("\n\n"):
        region, robots, _ = parse(region_map)

        total_steps = 0
        for x0, y0 in robots:
            visited = {(x0, y0)}
            steps = 0
            queue = [(steps, x0, y0)]
            while queue:
                steps, x, y = heapq.heappop(queue)

                if region[y][x] == "S":
                    break

                for dx, dy in [(0, -1), (1, 0), (0, 1), (-1, 0)]:
                    u, v = x + dx, y + dy
                    if (u, v) not in visited and region[v][u] != "#":
                        visited.add((u, v))
                        heapq.heappush(queue, (steps + 1, u, v))
            total_steps += steps
        min_instructions *= total_steps
    return min_instructions


def heuristic(state, goal):
    return max(abs(x - u) + abs(y - v) for (x, y), (u, v) in zip(state, goal))


@timer
def part2(data):
    min_instructions = 1
    for region_map in tqdm(data.split("\n\n")):
        region, robots, shelters = parse(region_map)

        start = tuple(robots)
        goal = tuple(shelters)
        cost_so_far = {start: 0}
        queue = [(0, start)]
        while queue:
            priority, curr_state = heapq.heappop(queue)

            if curr_state == goal:
                break

            for dx, dy in [(0, -1), (1, 0), (0, 1), (-1, 0)]:
                new_state = tuple(
                    (x, y) if region[y + dy][x + dx] == "#" else (x + dx, y + dy)
                    for x, y in curr_state
                )
                new_cost = cost_so_far[curr_state] + 1
                if new_state not in cost_so_far or new_cost < cost_so_far[new_state]:
                    cost_so_far[new_state] = new_cost
                    priority = new_cost + heuristic(new_state, shelters)
                    heapq.heappush(queue, (priority, new_state))

        min_instructions *= cost_so_far[goal]
    return min_instructions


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
