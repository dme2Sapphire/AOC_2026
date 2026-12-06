from collections import Counter, defaultdict
from math import sqrt
from pathlib import Path

defaultInput = Path("input6.txt").read_text()

testInput = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

ipt = defaultInput
lightConn = defaultdict(list)

totalconn = Counter(ipt.replace("\n", ""))
totalconn = totalconn["-"] + totalconn[","]
# totalconn = d * (d-1) * 2
# (assume no edge writted twice)
sizeG = int(sqrt((totalconn + 0.5) / 2) + 0.5)
print(sizeG)

for l in ipt.splitlines():
    lightL, lightsR = l.strip().split("-")
    lightL = int(lightL)
    lightsR = map(int, lightsR.split(","))
    for lr in lightsR:
        lightConn[lightL].append(lr)
        lightConn[lr].append(lightL)

searchInit = set()
for l in lightConn:
    if len(lightConn[l]) == 2:
        searchInit.add(l)


def search(
    init: set[int], conn: dict[int, list[int]], visited: set[int], depth: int
) -> set[int]:

    if depth == 0:
        return init
    assert all(i in conn for i in init), "Start Not In Graph"

    newinit = set()

    for i in init:
        for j in conn[i]:
            if j not in visited:
                newinit.add(j)
                visited.add(j)
    depth -= 1
    return search(newinit, conn, visited, depth)


center = search(searchInit, lightConn, set(searchInit), sizeG - 1)
assert len(center) == 1

# ideally you count the actual connection count instead of '-' + ','
# that avoid the wrong estimation if edges are written twice
# or you search non-stop till 1 candidate left
# but this works anyway

center = center.pop()
print(f"Q1: {center}")

POLAR_STARS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

points = sorted(searchInit)

p0 = points[0]
diag1 = search(set({points[0]}), lightConn, set({points[0]}), sizeG - 1)
p1 = points[1]
diag2 = search(set({points[1]}), lightConn, set({points[1]}), sizeG - 1)

if not diag1 - diag2:
    print("Oops")
    p1 = points[2]
    diag2 = search(set({points[2]}), lightConn, set({points[2]}), sizeG - 1)

TO_FIND = 2026
x_axis = {}
y_axis = {}


def search2(
    init: set[int],
    conn: dict[int, list[int]],
    visited: set[int],
    depth: int,
    container: dict[int, int],
) -> set[int]:

    if not init:
        return

    for lid in {1, 2, 3, TO_FIND}:
        if lid in init:
            # print(lid,depth)
            container[lid] = depth

    assert all(i in conn for i in init), "Start Not In Graph"

    newinit = set()

    for i in init:
        for j in conn[i]:
            if j not in visited:
                newinit.add(j)
                visited.add(j)

    depth += 1

    return search2(newinit, conn, visited, depth, container)


search2(set({p0}), lightConn, set({p0}), 0, x_axis)
search2(set({p1}), lightConn, set({p1}), 0, y_axis)


# Then I open GeoGebra
# You should determine this coord is rotated by one of
# 45/135/225/315 degree
# and mirrored or not

for k in sorted(x_axis.keys() & y_axis.keys()):
    print(f"{k}: {x_axis[k], y_axis[k]}")
