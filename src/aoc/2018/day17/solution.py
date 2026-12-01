from collections import deque
from itertools import count
import re
import click
from aoc.utils import read_data, timer


def print_grid(clay, fallen, flooded, y_limit):
    x_min = int(min(z.real for z in clay)) - 1
    x_max = int(max(z.real for z in clay)) + 1

    rows = []
    for y in range(y_limit + 1):
        row = []
        for x in range(x_min, x_max + 1):
            z = x + 1j * y
            if z == 500:
                row.append("+")
            elif z in clay:
                row.append("#")
            elif z in fallen:
                row.append("|")
            elif z in flooded:
                row.append("~") 
            else:
                row.append(".")
        rows.append(row)

    print()
    print("\n".join("".join(row) for row in rows))


@timer
def part1(data):
    y_limit = 0
    clay = set()
    for line in data.splitlines():
        if m := re.match(r"^x=(-?\d+), y=(-?\d+)..(-?\d+)", line):
            x, y_min, y_max = map(int, m.groups())
            clay |= {x + 1j * t for t in range(y_min, y_max+1)}
            y_limit = max(y_limit, y_max)
        else:
            m = re.match(r"^y=(-?\d+), x=(-?\d+)..(-?\d+)", line)
            y, x_min, x_max = map(int, m.groups())
            clay |= {t + 1j * y for t in range(x_min, x_max+1)}
            y_limit = max(y_limit, y)

    
    spring = 500 + 0 * 1j
    v_queue = deque([spring + 1j])
    fallen = set()
    flooded = set()
    print_grid(clay, fallen, flooded, y_limit)
    while True:
        z = v_queue.pop()

        if z.imag > y_limit:
            continue
        
        fallen.add(z)
        print_grid(clay, fallen, flooded, y_limit)

        w = z + 1j
        if w not in clay:
            v_queue.append(w)
        else:
            ...


        
    return         
    

@timer
def part2(data):
    pass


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
