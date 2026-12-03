from collections import Counter
import click
from aoc.utils import read_data, timer


COLORS = "roygbv"
WAYPOINTS = dict(zip(COLORS, range(len(COLORS))))


@timer
def part1(data):
    dist = 0
    curr_i = 0
    for c in data:
        next_i = WAYPOINTS[c]
        dist += (next_i - curr_i - 1) % 6 + 1
        curr_i = next_i
    return dist


@timer
def part2(data):
    counts = Counter(data)
    prev = "r"
    dist = 6 * counts[prev]
    for color in COLORS[-1:0:-1]:
        if color not in counts:
            continue

        diff = (WAYPOINTS[color] - WAYPOINTS[prev]) % 6
        dist += diff + 6 * (counts[color] - 1)
        prev = color

    return dist
    
    # v=[i for i in map("rvbgyo".find, data) if ~i]
    # res = 6*len(v)-max(v)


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
