from pathlib import Path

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
lines_parsed = {}

for l in ipt.splitlines():
    words = l.split()
    match words[-2]:
        case "from":
            lines_parsed[words[0]] = (
                "from",
                words[-1],
                tuple(map(int, words[-3].split(","))),
            )
        case "and":
            lines_parsed[words[0]] = ("between", words[-1], words[-3])
        case "at":
            lines_parsed[words[0]] = ("at", tuple(map(int, words[-1].split(","))))


def findCoord(label: str) -> Point:
    l = lines_parsed[label]
    match l[0]:
        case "at":
            return l[-1]
        case "from":
            P_orig = findCoord(l[1])
            return (P_orig[0] + l[-1][0], P_orig[1] + l[-1][1])
        case "between":
            P1 = findCoord(l[1])
            P2 = findCoord(l[2])
            return ((P1[0] + P2[0]) // 2, (P1[1] + P2[1]) // 2)


print(f"Q1: {findCoord('SHOVEL')}")
