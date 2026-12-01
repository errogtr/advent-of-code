from collections import Counter
from math import prod
import click
from aoc.utils import read_data, timer


def multiply_ordered_ids(data: str, order: int = 1):
    ids = map(int, data.splitlines())
    counts = Counter(ids)
    ids_ordered = [val for val, _ in counts.most_common()[::order]]
    ids_mult = prod(ids_ordered[:3])
    return ids_mult


@timer
def part1(data: str):
    return multiply_ordered_ids(data, order=1)


@timer
def part2(data: str):
    return multiply_ordered_ids(data, order=-1)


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

