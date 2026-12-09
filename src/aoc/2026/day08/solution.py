import math

import click

from aoc.utils import read_data, timer


@timer
def part1(data):
    lines = data.splitlines()
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1])
    length = int(lines[2].split()[-1])

    N = 0
    while len(seed) < start + length:
        N += 1
        seed += seed[(N - 1) : 2 * (N - 1) + 1][::-1]

    return seed[start - 1 : start - 1 + length]


@timer
def part2(data):
    lines = data.splitlines()
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1]) + 100_000_000_000_000
    length = int(lines[2].split()[-1])
    L = len(seed)

    pwd = ""
    for i in range(start - 1, start - 1 + length):
        while i > L:
            t = math.floor((1 + math.sqrt(1 + 8 * (i - L))) / 2)
            n = L + t * (t + 1) // 2 - 1 - i
            i = t - 1 + n
        pwd += seed[i - L]

    return pwd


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
