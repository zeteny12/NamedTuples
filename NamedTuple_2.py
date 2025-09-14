import sys
from collections import Counter
from typing import NamedTuple

RollerCoaster = NamedTuple('RollerCoaster', [('name', str), ('world', str), ('height', int), ('time', int)])

def from_line(line:str)->RollerCoaster:
    tokens = line.strip('\n').split(';')
    return RollerCoaster(tokens[0], tokens[1], int(tokens[2]), int(tokens[3]))

def to_line(coaster:RollerCoaster)->str:
    return f"{coaster.name} ({coaster.world}): {coaster.time}"

def order(coasters:list[RollerCoaster])->list[RollerCoaster]:
    r = sorted(coasters, key=lambda coaster: (coaster.time, -coaster.height, coaster.name))
    return r

def query(coasters:list[RollerCoaster])->dict[str, int]:
    #world_counts = {}
    #for i in coasters:
    #    world = i.world
    #    if world in world_counts:
    #        world_counts[world] += 1
    #    else:
    #         world_counts[world] = 1
    #return world_counts
    # ---- VAGY ----
    return Counter(coaster.world for coaster in coasters)

def main()->None:
    #print(from_line("Shambhala;China;140;120"))
    #print(to_line(RollerCoaster(name='Shambhala', world='China', height=140, time=120)))
    try:
        file_name = sys.argv[1]
    except IndexError:
        print(f"Nem adott meg parancssori argumentumot!", file=sys.stderr)
        exit(1)

    try:
        fin = open(file_name)
        tarolo_lista = []
        for i in fin:
            tarolo_lista.append(from_line(i))
        fin.close()
    except FileNotFoundError:
        print(f"A fájl nem található!", file=sys.stderr)
        exit(2)

    try:
        feladat = sys.argv[2]
    except IndexError:
        print(f"Nem adott meg feladatot!", file=sys.stderr)
        exit(3)

    if feladat == "order":
        for i in order(tarolo_lista):
            print(to_line(i))
    elif feladat == "query":
        result = query(tarolo_lista)
        for world, count in result.items():
            print(f"{world}: {count}")
    else:
        print(f"Nem érévényes feladat!", file=sys.stderr)
        exit(4)

if __name__ == '__main__':
    main()