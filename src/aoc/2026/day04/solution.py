from itertools import batched, zip_longest
import click
from aoc.utils import read_data, timer


def min_instructions(barcode):
    # Split a barcode in batches of length 'size' and put them in columns, e.g.
    #    
    #    ??bg?v?? , size=3
    #    
    #    ? ? b
    #    g ? v
    #    ? ?
    #
    # Compare the elements of each column, if they're all equal except at most
    # for the presence of some "?", then count the column as valid. If all columns
    # are valid, then a batch of length "size" is sufficient to produce a barcode.

    for size in range(1, len(barcode) + 1):
        batches = zip_longest(*batched(barcode, size))
        for batch in batches:
            matches = set(c for c in batch if c is not None and c != "?")
            if len(matches) > 1:
                break
        else:
            return size


@timer
def part1(data):
    return sum(min_instructions(barcode) for barcode in data.splitlines())


@timer
def part2(data):
    return min_instructions(data.replace("\n", ""))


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
