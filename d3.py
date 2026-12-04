import itertools as it
from io import StringIO

type Point = tuple[int, int]
# ok so ruff complained here for not using context manager...
# and if you use FileIO which is raw and you encounter CRLFs and other shit
# Discussed with Gemini, here are 2 better ways to manage here
# 1. StringIO also support `with`
# 2. use `pathlib.Path.read_text` and splitlines()

defaultIO = open("input3.txt") #noqa: SIM115
testIO = StringIO("""#######
#######
#######
#######
#######
#######
#######
""")
testIO2 = StringIO("""#.###
.##.#
##.##
.#.#.
.##.#
""")
testIO3 = StringIO("""#.#.#
.....
#.#.#
.....
#.#.#
""")
inputIO = defaultIO

with inputIO as ipt:
    lines = [str(i).strip() for i in inputIO.readlines()]

H = len(lines)
W = len(lines[0])

# print(H, W) -> 141 141
trees = [[] for _ in range(H)]
ans1 = 0
for y, line in enumerate(lines):
    trees[y] = [x for x, v in enumerate(line) if v == "#"]

# print(total_trees := sum([len(t) for t in trees]))
for y in range(H):
    tree_pairs = it.combinations(trees[y], 2)
    for t1, t2 in tree_pairs:
        if abs(t1 - t2) + y >= H:
            continue
        # Check with t1/t2 in trees[y2] is not optimal
        # Though acceptable with small W and relative sparse trees
        # Direct check against lines is better
        if (t1 in trees[abs(t1 - t2) + y]) and (t2 in trees[abs(t1 - t2) + y]):
            ans1 += 1

print(f"Q1: {ans1}")

trees_xy = [[(y, t) for t in ts] for y, ts in enumerate(trees)]
# print(trees[0])
ans2 = set()
trees_xy = list(it.chain.from_iterable(trees_xy))
tree_xy_pairs = it.combinations(trees_xy, 2)


def findNext(t1: Point, t2: Point, clockwise: bool) -> Point:
    """given point 1 and point 2, find the next point on square (clockwise or counterclockwise)"""
    y1, x1 = t1
    y2, x2 = t2
    dx = x2 - x1
    dy = y2 - y1
    (cx, cy) = (dy, -dx) if clockwise else (-dy, dx)

    return (y2 + cy, x2 + cx)


def pointValid(p: Point) -> bool:
    y, x = p

    if not ((y < H and y >= 0) and (x < W and x >= 0)):
        return False

    # for debugging here, if you use raw binary input from `FileIO` you end up weird behavior here
    # try:
        # _d = lines[y][x] == "#"
    # except Exception as e:
        # print(y, x, H, W, lines[y])
        # raise (e)
    return lines[y][x] == "#"


# So, if you use the pair of points as the diagnal instead of side
# You'll be free from clockwise/counter-cw discussion and frozenset dedup
# and if you realize that for each pair of diag, they have to have the same (y+x) % 2 (grid coloring)
# xoxox
# oxoxo
# xoxox
# oxoxo
# you can search in each group (o or x), reduce point-pairing to 1/2 (o-o x-x, no longer o-x or x-o)

# And if you stay on going through pairs as side, 
# given trees_xy is sorted in row-major way
# every square has a unique side with dy>=0 and dx>0
# so we skip if x2<=x1
# and only rotate downward once for each point in pair instead of twice
# we end up with each square uniquely counted
# thus no frozenset and set needed

for t1, t2 in tree_xy_pairs:
    t3 = findNext(t1, t2, True)
    t4 = findNext(t2, t3, True)

    t3c = findNext(t1, t2, False)
    t4c = findNext(t2, t3c, False)

    if pointValid(t3) and pointValid(t4):
        ans2.add(frozenset([t1, t2, t3, t4]))

    if pointValid(t3c) and pointValid(t4c):
        ans2.add(frozenset([t1, t2, t3c, t4c]))

# print(ans2)
print(f"Q2: {len(ans2)}")
