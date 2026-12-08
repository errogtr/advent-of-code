import click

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
