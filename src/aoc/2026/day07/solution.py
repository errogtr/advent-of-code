import re

import click
import numpy as np

from aoc.utils import read_data, timer


def parse(loc: str, instructions: dict[str, str], locations: set[tuple[int, int]]):
    instruction = instructions.get(loc)

    if instruction is None:
        return None

    if instruction.startswith("is at"):
        coords = tuple(int(x) for x in instruction.replace("is at ", "").split(","))

    elif instruction.startswith("is between"):
        loc_i, loc_j = instruction.replace("is between ", "").split(" and ")
        coords_i = parse(loc_i, instructions, locations)
        if coords_i is None:
            return None
        x_i, y_i = parse(loc_i, instructions, locations)

        coords_j = parse(loc_j, instructions, locations)
        if coords_j is None:
            return None
        x_j, y_j = coords_j

        coords = ((x_i + x_j) // 2, (y_i + y_j) // 2)

    else:  # X is a,b from Y
        parts = instruction.split()
        coords = parse(parts[-1], instructions, locations)
        if coords is None:
            return None
        x, y = coords
        dx, dy = map(int, parts[1].split(","))
        coords = (x + dx, y + dy)

    locations.add(coords)
    return coords


@timer
def part1(data):
    instructions = {}
    for line in data.splitlines():
        loc, instr = line.split(" ", 1)
        instructions[loc] = instr

    return ",".join(str(x) for x in parse("SHOVEL", instructions, locations=set()))


@timer
def part2(data):
    locs = {loc: i for i, loc in enumerate(sorted(set(re.findall(r"[A-Z]+", data))))}
    instructions = data.splitlines()
    M = np.zeros(shape=(2 * len(instructions), 2 * len(locs)))
    b = np.zeros(shape=(2 * len(instructions)))
    for i, instruction in enumerate(instructions):
        parts = instruction.split()
        if "is at" in instruction:
            x, y = map(int, parts[-1].split(","))
            j = locs[parts[0]]

            # Ax = x
            M[2 * i, 2 * j], b[2 * i] = 1, x

            # Ay = y
            M[2 * i + 1, 2 * j + 1], b[2 * i + 1] = 1, y

        elif "is between" in instruction:
            parts = instruction.split()
            j1, j2, j3 = locs[parts[0]], locs[parts[-3]], locs[parts[-1]]

            # Ax - (Bx + Cx) / 2 = 0
            M[2 * i, 2 * j1], M[2 * i, 2 * j2], M[2 * i, 2 * j3] = 1, -0.5, -0.5

            # Ay - (By + Cy) / 2 = 0
            (
                M[2 * i + 1, 2 * j1 + 1],
                M[2 * i + 1, 2 * j2 + 1],
                M[2 * i + 1, 2 * j3 + 1],
            ) = 1, -0.5, -0.5

        else:
            j1, j2 = locs[parts[0]], locs[parts[-1]]
            x, y = map(int, parts[2].split(","))

            # Ax - Bx = x
            M[2 * i, 2 * j1], M[2 * i, 2 * j2], b[2 * i] = 1, -1, x

            # Ay - By = y
            M[2 * i + 1, 2 * j1 + 1], M[2 * i + 1, 2 * j2 + 1], b[2 * i + 1] = 1, -1, y

    sol, *_ = np.linalg.lstsq(M, b)
    X_idx = 2 * locs["X"]
    return ",".join(str(int(n.round())) for n in sol[X_idx : X_idx + 2])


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
