from operator import gt, lt

import click
from tqdm import tqdm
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
    ids = {2026}
    for instruction in tqdm(data.splitlines()[::-1]):
        if "if" in instruction:
            operation, condition = instruction.split(" = ")[-1].split(" if ")
            parts = operation.split()
            if parts[0] == "acc":  # acc = acc + a
                b = 1
                a = int(parts[-1])
            else:  # acc = a - acc
                b = -1
                a = int(parts[0])
            
            parts = condition.split()
            operator = lt if parts[1] == "<" else gt
            k = int(parts[-1])
            
            preimage = set()
            for id in ids:
                if not operator(id, k):
                    preimage.add(id)
                
                x = b * (id - a)
                if operator(x, k):
                    preimage.add(x)
            
        else:
            operation = instruction.split(" = ")[-1]
            parts = operation.split()
            if parts[0] == "acc":  # acc = acc + a
                b = 1
                a = int(parts[-1])
            else:  # acc = a - acc
                b = -1
                a = int(parts[0])  
            
            preimage = {b*(y - a) for y in ids}
        
        ids = preimage
    return len(ids)
        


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

