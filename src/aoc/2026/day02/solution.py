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
        if next_i > curr_i:
            dist += next_i - curr_i
        else:
            dist += 6 - (curr_i - next_i)
        curr_i = next_i
    return dist


@timer
def part2(data):
    c = Counter(data)
    dist = 6 * c["r"]
    curr_i = 0
    for color in COLORS[-1:0:-1]:
        if color not in c:
            continue
        next_i = WAYPOINTS[color]
        diff = 6 - (curr_i - next_i)
        dist += diff + 6 * (c[color]-1)
        curr_i = next_i
    return dist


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

