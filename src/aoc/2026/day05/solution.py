from itertools import product
import re
import click
from aoc.utils import read_data, timer


def append(n):
    def _op(m):
        return 10 * m + n

    return _op


def mult(n):
    def _op(m):
        return n * m

    return _op


def div(n):
    def _op(m):
        return m // n

    return _op


def sub(n, q):
    def _op(m):
        return int(str(m).replace(n, q))

    return _op


def octal():
    def _op(m):
        return int(oct(m)[2:])

    return _op


def bksp():
    def _op(m):
        return m // 10

    return _op


def parse_op(op_raw):
    if m := re.match(r"\[(\d+)\]", op_raw):
        op = append(int(m.group(1)))
    elif m := re.match(r"\[\*(\d+)\]", op_raw):
        op = mult(int(m.group(1)))
    elif m := re.match(r"\[/(\d+)\]", op_raw):
        op = div(int(m.group(1)))
    elif m := re.match(r"\[(\d+)->(\d+)\]", op_raw):
        op = sub(*m.groups())
    elif m := re.match(r"\[oct\]", op_raw):
        op = octal()
    elif m := re.match(r"\[bksp\]", op_raw):
        op = bksp()
    else:
        raise ValueError("Operation not found.")

    return op


@timer
def part1(data):
    ops = [parse_op(op) for op in data.split()]
    reachable = set()
    for n in range(1, 4):
        for op_subset in product(ops, repeat=n):
            res = 0
            for op in op_subset:
                res = op(res)
            reachable.add(res)
    return sum(reachable)


@timer
def part2(data):
    ops = [parse_op(op) for op in data.split()]

    reachable = {0}
    queue = [0]
    while queue:
        curr = queue.pop()
        for op in ops:
            node = op(curr)
            if node < 10_000 and node not in reachable:
                reachable.add(node)
                queue.append(node)
    return sum(reachable)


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
