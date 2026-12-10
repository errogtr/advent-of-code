import math

import click

from aoc.utils import read_data, timer


def generate(data, delta=0):
    """
    Loading the full string would need a RAM with 100Tb capacity if delta=10^14. We can instead
    take every target index from start to start + length and trace back where it came from.

    ====
    1) Since at every step N we add a string of length N, the indexes of the string grow like:

    [0...L-1] U [L,L] U [L+1, L+2] U [L+3, L+5] U ... U [L+t(t-1)/2, L+t(t+1)/2-1] U ...

    These intervals create a partition of positive natural numbers, so every index 'i' will belong
    to one and only one of them.

    2) Moreover, by construction an interval [L+t(t-1)/2, L+t(t+1)/2-1] is formed by the same characters
    inside the interval [t-1, 2(t-1)] reversed, i.e. by the mapping

       (*) t - 1 + d ---> L + t(t+1)/2 - 1 - d  for  d=0,...,t-1
    ====

    So for each index 'i' we find the interval that contains 'i', compute the distance 'd' from
    the right extremum of such interval and apply the inverse of the mapping (*) to find the
    index from where 'i' comes from. Iterate until we have traced 'i' back to an index from 0 to L-1
    and get the character from which string[i] comes from.

    N.B. The indices in the input starts from 1 instead of 0, so we need to make some adjustements
    to avoid off-by-one errors.
    """

    lines = data.splitlines()
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1]) + delta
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


@timer
def part1(data):
    return generate(data)


@timer
def part2(data):
    return generate(data, 100_000_000_000_000)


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
