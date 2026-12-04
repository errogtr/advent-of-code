from itertools import batched, zip_longest
import click
from aoc.utils import read_data, timer


@timer
def part1(data):
    min_l = 0
    for barcode in data.splitlines():
        for size in range(1, len(barcode) + 1):
            batches = zip_longest(*batched(barcode, size))
            for batch in batches:
                m_set = set(c for c in batch if c is not None and c != "?")
                if len(m_set) > 1:
                    break
            else:
                min_l += size
                break
    return min_l


@timer
def part2(data):
    barcode = data.replace("\n", "")
    min_l = 0
    for size in range(1, len(barcode) + 1):
        batches = zip_longest(*batched(barcode, size))
        for batch in batches:
            m_set = set(c for c in batch if c is not None and c != "?")
            if len(m_set) > 1:
                break
        else:
            min_l += size
            break
    return min_l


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

