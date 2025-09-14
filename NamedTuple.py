import sys
from typing import NamedTuple

RollerCoaster = NamedTuple('RollerCoaster', [('name', str), ('world', str), ('height', int), ('time', int)])

def from_line(line:str)->RollerCoaster:
     tokens = line.strip('\n').split(';')
     return RollerCoaster(tokens[0], tokens[1], int(tokens[2]), int(tokens[3]))

def to_line(coaster:RollerCoaster)->str:
    return f"{coaster.name} ({coaster.world}): {coaster.time}"

def order(coasters:list[RollerCoaster])->list[RollerCoaster]:
    r = sorted(coasters, key=lambda adat: (adat.time, -adat.height, adat.name))
    return r

def query(coasters:list[RollerCoaster])->set[str]:
    return {coaster.world for coaster in coasters}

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
        for i in order(cases_list):
            print(to_line(i))
    elif feladat == "query":
        barmi = query(cases_list)
        for i in barmi:
            print(i)
    else:
        print(f"Érvénytelen feladat!", file=sys.stderr)
        exit(4)

if __name__ == '__main__':
    main()