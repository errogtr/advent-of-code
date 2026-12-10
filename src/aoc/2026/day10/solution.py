import heapq
from itertools import pairwise

import click
from tqdm import tqdm
from aoc.utils import read_data, timer


@timer
def part1(data):
    min_instructions = 1
    for region_map in data.split("\n\n"):
        robots = []
        region = []
        for y, line in enumerate(region_map.splitlines()):
            row = []
            for x, c in enumerate(line):
                if c == "@":
                    robots.append((x, y))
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
    min_instructions = 1
    for region_map in tqdm(data.split("\n\n")):
        Ly = 0
        robots = []
        region = []
        for y, line in enumerate(region_map.splitlines()):
            Ly = max(y + 1, Ly)
            row = []
            for x, c in enumerate(line):
                if c == "@":
                    robots.append((x, y))
                row.append(c)
            region.append(row)
            
        separators = [j for j, column in enumerate(zip(*region)) if column.count("#") == Ly]
        blocks = [[row[si:sj+1] for row in region] for si, sj in pairwise(separators)]
        
        state = tuple((x, y) for (x, y) in robots)
        steps = 0
        visited = {state}
        queue = [(steps, state)]
        while queue:
            steps, state = heapq.heappop(queue)
            
            if all(region[y][x] == "S" for x, y in state):
                break
            
            for dx, dy in [(0, -1), (1, 0), (0, 1), (-1,0)]:
                state_new = []
                for rx, ry in state:
                    u, v = rx + dx, ry + dy
                    if region[v][u] == "#":
                        u, v = rx, ry
                    state_new.append((u, v))
                state_new = tuple(state_new)
                
                if state_new not in visited:
                    visited.add(state_new)
                    heapq.heappush(queue, (steps + 1, state_new))
        min_instructions *= steps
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

