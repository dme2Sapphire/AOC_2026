# OK I surrender
from pathlib import Path

from z3 import *

type Point = tuple[int, int]

defaultInput = Path("input7.txt").read_text()

testInput = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

ipt = defaultInput

s = Solver()

for line in ipt.splitlines():
    words = line.split()
    match words[-2]:
        case "from":
            des = words[0]
            source = words[-1]
            xshift, yshift = (int(s) for s in words[-3].split(","))
            vars_x = [Real(f"{source}_x"), Real(f"{des}_x")]
            vars_y = [Real(f"{source}_y"), Real(f"{des}_y")]
            constraint_x = vars_x[0] + xshift == vars_x[1]
            constraint_y = vars_y[0] + yshift == vars_y[1]
            s.add(constraint_x, constraint_y)

        case "and":
            p1 = words[-1]
            p2 = words[-3]
            des = words[0]
            vars_x = [Real(f"{p1}_x"), Real(f"{p2}_x"), Real(f"{des}_x")]
            vars_y = [Real(f"{p1}_y"), Real(f"{p2}_y"), Real(f"{des}_y")]
            constraint_x = vars_x[0] + vars_x[1] == 2 * vars_x[2]
            constraint_y = vars_y[0] + vars_y[1] == 2 * vars_y[2]
            s.add(constraint_x, constraint_y)

        case "at":
            p = words[0]
            x, y = (int(s) for s in words[-1].split(","))
            var_x, var_y = Real(f"{p}_x"), Real(f"{p}_y")
            constraint = [And(var_x == x, var_y == y)]
            s.add(constraint)


assert s.check() == sat
print(f'Q2: {s.model().eval(Real("X_x"))}, {s.model().eval(Real("X_y"))}')