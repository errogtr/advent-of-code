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
        for u, v in trees:
            dx, dy = u - x, v - y

            # retain only candidates for which (x, y) is a 'top-left' corner
            if dx <= 0 or dy < 0:
                continue

            # skip if we're looking for straight squares and candidate has a non-straight edge
            if dy and not tilted:
                continue

            # build the other two corners and check if they're actual trees
            if (u - dy, v + dx) in trees and (x - dy, y + dx) in trees:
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
