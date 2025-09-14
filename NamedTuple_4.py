import sys
from typing import NamedTuple

# NamedTuple létrehozása
RollerCoaster = NamedTuple('RollerCoaster', [('name', str), ('world', str), ('height', int), ('time', int)])

# 'from_line()' függvény
def from_line(line:str)->RollerCoaster:
    tokens = line.strip('\n').split(';')
    return RollerCoaster(tokens[0], tokens[1], int(tokens[2]), int(tokens[3]))

# 'to_line()' függvény
def to_line(coaster:RollerCoaster)->str:
    return f"{coaster.name} ({coaster.world}): {coaster.time}"

# 'order()' függvény
def order(coasters:list[RollerCoaster])->list[RollerCoaster]:
    r = sorted(coasters, key=lambda coaster: (coaster.time, -coaster.height, coaster.name))
    return r

# 'query()' függvény
def query(coasters:list[RollerCoaster])->dict[str, list[str]]:
    szotar = {}
    for i in coasters:
        if i.world not in szotar:
            szotar[i.world] = [i.name]
        else:
            szotar[i.world].append(i.name)
    return szotar

# 'main()' függvény
def main()->None:
    # 1.
    try:
        file_name = sys.argv[1]
    except IndexError:
        print(f"Nem adott meg parancssori argumentumot!", file=sys.stderr)
        exit(1)

    # 2.
    try:
        fin = open(file_name)
        tarolo_list = []
        for line in fin:
            tarolo_list.append(from_line(line))
        fin.close()
    except FileNotFoundError:
        print(f"A megadott fájl nem található!", file=sys.stderr)
        exit(2)

    # 3.
    try:
        feladat = sys.argv[2]
    except IndexError:
        print(f"Nem adott meg feladatot!", file=sys.stderr)
        exit(3)

    # 3/1.
    if feladat == "order":
        for i in order(tarolo_list):
            print(to_line(i))

    # 3/2.
    elif feladat == "query":
        szotar = query(tarolo_list)
        for i in szotar:
            print(i.upper())
            for name in szotar[i]:
                print(name)

    # 3/3.
    else:
        print(f"Ismeretlen feladat!", file=sys.stderr)
        exit(4)

# Belépési pont a 'main()' függvényhez
if __name__ == '__main__':
    main()