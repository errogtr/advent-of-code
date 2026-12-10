import heapq

import click
from aoc.utils import read_data, timer


@timer
def part1(data):
    min_instructions = 1
    for region_map in data.split("\n\n"):
        robots = []
        shelters = set()
        region = []
        for y, line in enumerate(region_map.splitlines()):
            row = []
            for x, c in enumerate(line):
                if c == "@":
                    robots.append((x, y))
                if c == "S":
                    shelters.add((x, y))
                row.append(c)
            region.append(row)
        
        
        total_steps = 0
        for x0, y0 in robots:
            visited = {(x0, y0)}
            steps = 0
            queue = [(steps, x0, y0)]
            while queue:
                steps, x, y = heapq.heappop(queue)
                
                if region[y][x] == "S":
                    break
                
                for dx, dy in [(0, -1), (1, 0), (0, 1), (-1,0)]:
                    u, v = x + dx, y + dy
                    if (u, v) not in visited and region[v][u] != "#":
                        visited.add((u, v))
                        heapq.heappush(queue, (steps + 1, u, v))
            total_steps += steps
        min_instructions *= total_steps
    return min_instructions


@timer
def part2(data):
    pass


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

