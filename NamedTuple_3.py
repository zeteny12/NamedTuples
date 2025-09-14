import sys
from typing import NamedTuple
from collections import defaultdict

RollerCoaster = NamedTuple('RollerCoaster', [('name', str), ('world', str), ('height', int), ('time', int)])

def from_line(line:str)->RollerCoaster:
    tokens = line.strip('\n').split(';')
    return RollerCoaster(tokens[0], tokens[1], int(tokens[2]), int(tokens[3]))

def to_line(coaster:RollerCoaster)->str:
    return f"{coaster.name} ({coaster.world}): {coaster.time}"

def order(coasters:list[RollerCoaster])->list[RollerCoaster]:
    r = sorted(coasters, key=lambda coaster: (coaster.time, -coaster.height, coaster.name))
    return r

def query(coasters:list[RollerCoaster])->dict[str, list[RollerCoaster]]:
    szotar = {}
    for i in coasters:
        szotar[i.world].append(i)
    return dict(szotar)

def main()->None:
    #print(from_line("Shambhala;China;140;120"))
    #print(to_line(RollerCoaster(name='Shambhala', world='China', height=140, time=120)))

    try:
        file_name = sys.argv[1]
    except IndexError:
        print(f"Nem adott meg paracssori argumentumot!", file=sys.stderr)
        exit(1)

    try:
        fin = open(file_name)
        cases_list = []
        for i in fin:
            cases_list.append(from_line(i))
        fin.close()
    except FileNotFoundError:
        print(f"A megadott fájl nem létezik!", file=sys.stderr)
        exit(2)

    try:
        feladat = sys.argv[2]
    except IndexError:
        print(f"Nem adott meg feladatot!", file=sys.stderr)
        exit(3)

    if feladat == "order":
        for coaster in order(cases_list):
            print(to_line(coaster))
    elif feladat == "query":
        result = query(cases_list)
        for world, coasters in result.items():
            print(f"{world}:")
            for i, coaster in enumerate(coasters):
                print(f"{i}. {coaster}")
    else:
        print(f"Érvénytelen feladat!", file=sys.stderr)
        exit(4)

if __name__ == '__main__':
    main()