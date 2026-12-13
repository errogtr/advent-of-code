import click

from aoc.utils import read_data, timer


@timer
def part1(data):
    acc = 415
    for instruction in data.splitlines():
        if "if" in instruction:
            operation, condition = instruction.split(" = ")[-1].split(" if ")
            if eval(condition):
                if "acc +" in operation:
                    num = int(operation.split()[-1])
                    acc += num
                else:  # "- acc"
                    num = int(operation.split()[0])
                    acc = num - acc
        else:
            operation = instruction.split(" = ")[-1]
            if "acc +" in operation:
                num = int(operation.split()[-1])
                acc += num
            else:  # "- acc"
                num = int(operation.split()[0])
                acc = num - acc
    return acc


@timer
def part2(data):
    intervals = [(2026, 2026)]

    for instruction in reversed(data.splitlines()):
        if "if" in instruction:  # acc = (acc + X | X - acc) if acc (<|>) Y
            preimages = []
            match instruction.split(" = ")[-1].split():
                case ["acc", "+", a, "if", "acc", "<", b]:
                    a, b = int(a), int(b)
                    if a > 0:
                        for x, y in intervals:
                            if y < b:
                                preimages.append((x - a, y - a))
                            elif x < b <= y < b + a:
                                preimages.extend([(x - a, y - a), (b, y)])
                            elif x <= b and y >= b + a:
                                preimages.append((x - a, y))
                            elif b <= x <= y < b + a:
                                preimages.extend([(x - a, y - a), (x, y)])
                            elif b <= x < b + a and y >= b + a:
                                preimages.extend([(x - a, b - 1), (x, y)])
                            else:
                                preimages.append((x, y))
                    else:
                        for x, y in intervals:
                            if y < b + a:
                                preimages.append((x - a, y - a))
                            elif x < b + a <= y < b:
                                preimages.append((x - a, b - 1))
                            elif x < b + a and y >= b:
                                preimages.append((x - a, y))
                            elif b + a <= x <= y < b:
                                continue
                            elif b + a <= x < b and y >= b:
                                preimages.append((b, y))
                            else:
                                preimages.append((x, y))
                case ["acc", "+", a, "if", "acc", ">", b]:
                    a, b = int(a), int(b)
                    if a < 0:
                        for x, y in intervals:
                            if y < b + a:
                                preimages.append((x, y))
                            elif x <= b + a <= y < b:
                                preimages.extend([(x, y), (b + 1, y - a)])
                            elif x <= b + a and y >= b:
                                preimages.append((x, y - a))
                            elif b + a <= x <= y < b:
                                preimages.extend([(x, y), (max(x - a, b + 1), y - a)])
                            elif b + a <= x < b and y >= b:
                                preimages.extend([(x, b), (max(x - a, b + 1), y - a)])
                            else:
                                preimages.append((x - a, y - a))
                                if x == b:
                                    preimages.append((b, b))
                    else:
                        for x, y in intervals:
                            if y < b:
                                preimages.append((x, y))
                            elif x < b <= y < b + a:
                                preimages.append((x, b))
                            elif x < b and y >= b + a:
                                preimages.append((x, y - a))
                            elif b <= x <= y < b + a:
                                if x == b:
                                    preimages.append((b, b))
                            elif b <= x < b + a and y >= b + a:
                                preimages.append((b if x == b else b + 1, y - a))
                            else:
                                preimages.append((max(x - a, b + 1), y - a))
                case [a, "-", "acc", "if", "acc", "<", b]:
                    a, b = int(a), int(b)
                    if a > 2 * b:
                        for x, y in intervals:
                            if y < b:
                                continue
                            elif x < b <= y < a - b:
                                preimages.append((b, y))
                            elif x < b and y >= a - b:
                                preimages.append((a - y, y))
                            elif b <= x <= y < a - b:
                                preimages.append((x, y))
                            elif b <= x <= a - b and y >= a - b:
                                preimages.extend([(a - y, b - 1), (x, y)])
                            else:
                                preimages.extend([(a - y, a - x), (x, y)])
                    else:
                        for x, y in intervals:
                            if y < a - b:
                                continue
                            elif x < a - b <= y < b:
                                preimages.append((a - y, b - 1))
                            elif x < a - b and y >= b:
                                preimages.append((a - y, y))
                            elif a - b <= x <= y < b:
                                preimages.append((a - y, min(a - x, b - 1)))
                            elif a - b <= x <= b and y >= b:
                                preimages.extend([(a - y, min(a - x, b - 1)), (b, y)])
                            else:
                                preimages.extend([(a - y, a - x), (x, y)])
                case [a, "-", "acc", "if", "acc", ">", b]:
                    a, b = int(a), int(b)
                    if a > 2 * b:
                        for x, y in intervals:
                            if y < b:
                                preimages.extend([(x, y), (a - y, a - x)])
                            elif x < b <= y < a - b:
                                preimages.extend([(x, b), (a - y, a - x)])
                            elif x < b and y >= a - b:
                                preimages.append((x, a - x))
                            elif b <= x <= y < a - b:
                                preimages.append((a - y, a - x))
                                if x == b:
                                    preimages.append((b, b))
                            elif b <= x < a - b and y >= a - b:
                                preimages.append((b if x == b else b + 1, a - x))
                            else:
                                continue
                    else:
                        for x, y in intervals:
                            if y < a - b:
                                preimages.extend([(x, y), (a - y, a - x)])
                            elif x < a - b <= y < b:
                                preimages.extend([(x, y), (b + 1, a - x)])
                            elif x < a - b and y >= b:
                                preimages.append((x, a - x))
                            elif a - b <= x <= y < b:
                                preimages.append((x, y))
                            elif a - b <= x < b and y >= b:
                                preimages.append((x, b))
                            else:
                                if x == b:
                                    preimages.append((b, b))
                case _:
                    raise ValueError(
                        f"Instruction {instruction} didn't match any case."
                    )
        else:
            match instruction.split(" = ")[-1].split():
                case ["acc", "+", a]:
                    preimages = [(x - int(a), y - int(a)) for x, y in intervals]
                case [a, "-", "acc"]:
                    preimages = [(int(a) - y, int(a) - x) for x, y in intervals]
                case _:
                    raise ValueError(
                        f"Instruction {instruction} didn't match any case."
                    )

        intervals = []
        for x, y in sorted(preimages):
            if x > y:
                continue

            if len(intervals) == 0:
                intervals.append((x, y))
            else:
                r, s = intervals[-1]
                if r <= x <= y <= s:
                    continue

                if r <= x <= s + 1 <= y:
                    intervals[-1] = (r, y)
                else:
                    intervals.append((x, y))
    return sum(y - x + 1 for x, y in intervals)


# @timer
# def part2(data):
#     ids = {2026}
#     for instruction in tqdm(data.splitlines()[::-1]):
#         if "if" in instruction:
#             operation, condition = instruction.split(" = ")[-1].split(" if ")
#             parts = operation.split()
#             if parts[0] == "acc":  # acc = acc + a
#                 b = 1
#                 a = int(parts[-1])
#             else:  # acc = a - acc
#                 b = -1
#                 a = int(parts[0])

#             parts = condition.split()
#             operator = lt if parts[1] == "<" else gt
#             k = int(parts[-1])

#             preimage = set()
#             for id in ids:
#                 if not operator(id, k):
#                     preimage.add(id)

#                 x = b * (id - a)
#                 if operator(x, k):
#                     preimage.add(x)

#         else:
#             operation = instruction.split(" = ")[-1]
#             parts = operation.split()
#             if parts[0] == "acc":  # acc = acc + a
#                 b = 1
#                 a = int(parts[-1])
#             else:  # acc = a - acc
#                 b = -1
#                 a = int(parts[0])

#             preimage = {b*(y - a) for y in ids}

#         ids = preimage
#     return len(ids)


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
