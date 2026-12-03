import click
from aoc.utils import read_data, timer


def parse(data):
    trees = set()
    for y, row in enumerate(data.splitlines()):
        for x, val in enumerate(row):
            if val == "#":
                trees.add((x, y))
    return trees


def find_squares(data, tilted=False):
    trees = parse(data)
    squares = 0
    for x, y in trees:
        probes = [(u, v) for u, v in trees if u > x and v > y]

        if not probes:
            continue

        xs, ys = map(set, zip(*probes))
        for u in xs:
            dx = u - x
            if (u, y) in trees and (x, y + dx) in trees and (u, y + dx) in trees:
                squares += 1

            if tilted:
                for v in ys:
                    dy = v - y
                    if (
                        (u, v) in trees
                        and (u - dy, v + dx) in trees
                        and (x - dy, y + dx) in trees
                    ):
                        squares += 1

    return squares


@timer
def part1(data):
    return find_squares(data)


@timer
def part2(data):
    return find_squares(data, tilted=True)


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
