from itertools import product
import click
from aoc.utils import read_data, timer


def append(n: int):
    def _op(m: int):
        return 10 * m + n
    return _op


def mult(n: int):
    def _op(m: int):
        return n * m
    return _op


def div(n: int):
    def _op(m: int):
        return m // n
    return _op


def sub(n: str, q: str):
    def _op(m: int):
        return int(str(m).replace(n, q))
    return _op


def octal(m: int):
    return int(f"{m:o}")


def bksp(m):
    return m // 10


def parse_op(op_raw: str):
    op_body = op_raw.strip("[]")
    if op_body.startswith("*"):
        return mult(int(op_body[1:]))
    elif op_body.startswith("/"):
        return div(int(op_body[1:]))
    elif "->" in op_body:
        return sub(*op_body.split("->"))
    elif op_body == "oct":
        return octal
    elif op_body == "bksp":
        return bksp
    else:  # [A]
        return append(int(op_body))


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

    reachable = set()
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
