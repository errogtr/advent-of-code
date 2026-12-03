from itertools import combinations
import click
from aoc.utils import read_data, timer


def parse(data):
    Lx, Ly = 0, 0
    trees = set()
    for y, row in enumerate(data.splitlines()):
        Ly = max(Ly, y)
        for x, val in enumerate(row):
            Lx = max(Lx, x)
            if val == "#":
                trees.add((x, y))
    return trees, Lx, Ly


@timer
def part1(data):
    trees, Lx, Ly = parse(data)
    squares = 0
    for x, y in trees:
        for k in range(1, min(Lx - x + 1, Ly - y + 1)):
            vx, vy = x + k, y + k
            if (vx, vy) in trees and (x, vy) in trees and (vx, y) in trees:
                squares += 1
    
    return squares


@timer
def part2(data):
    trees, Lx, Ly = parse(data)
    for (x, y), (vx, vy) in combinations(trees, r=2):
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

