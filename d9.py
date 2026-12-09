from pathlib import Path

defaultInput = Path("input9.txt").read_text()

testInput1 = """...#..
......
F...F.
L..7..
......
...#..
"""

testInput2 = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""

ipt = defaultInput
cntBlocked = ipt.count("#")

tiles = {c: (1 << i) for i, c in enumerate("#.|-F7LJ")}
num2tile = {(1 << i): c for i, c in enumerate("#.\u2502\u2500\u250c\u2510\u2514\u2518")}
validTraces = (
    tiles["|"] | tiles["-"] | tiles["F"] | tiles["7"] | tiles["L"] | tiles["J"]
)
CONNTO = {
    "D": tiles["|"] | tiles["F"] | tiles["7"],
    "U": tiles["|"] | tiles["L"] | tiles["J"],
    "L": tiles["-"] | tiles["7"] | tiles["J"],
    "R": tiles["-"] | tiles["F"] | tiles["L"],
}


def parseBoard(ipt: str) -> tuple[int, int, list[list[int]]]:
    ipt = [l.strip() for l in ipt.splitlines()]

    H = len(ipt)
    W = len(ipt[0])

    grid = [[0] * W for _ in range(H)]

    for i in range(H):
        for j in range(W):
            grid[i][j] = tiles[ipt[i][j]]

    return H, W, grid


H, W, grid = parseBoard(ipt)


def validPos(pos: tuple[int, int]):
    if 0 <= pos[0] < H and 0 <= pos[1] < W:
        return grid[pos[0]][pos[1]] != tiles["#"]
    else:
        return False


def printG(grid: list[list[int]], strict: bool = True):
    if strict:
        n2t = lambda c: num2tile[c]
    else:
        n2t = lambda c: (
            f"{num2tile[c] if not c & tiles['.'] else '.' + f'({c ^ tiles['.']})':<6}"
        )
        print(f"Num to Tile: {num2tile}")
    print("\n".join(["".join([n2t(c) for c in l]) for l in grid]))


def solveBoard(
    grid: list[list[int]], tryhard: bool = False
) -> tuple[list[list[int]], list[tuple[int, int]]]:
    newgrid = [[0] * W for _ in range(H)]
    changed = []

    for i in range(H):
        for j in range(W):
            if not grid[i][j] & tiles["."]:
                newgrid[i][j] = grid[i][j]
                continue
            curValidTraces = validTraces if grid[i][j] == tiles["."] else grid[i][j]

            if (
                validPos((i - 1, j))
                and (grid[i - 1][j] & CONNTO["D"]) == grid[i - 1][j]
            ):
                curValidTraces &= CONNTO["U"]
            elif not validPos((i - 1, j)) or not grid[i - 1][j] & (
                CONNTO["D"] | tiles["."]
            ):
                curValidTraces &= validTraces & ~CONNTO["U"]

            if (
                validPos((i + 1, j))
                and (grid[i + 1][j] & CONNTO["U"]) == grid[i + 1][j]
            ):
                curValidTraces &= CONNTO["D"]
            elif not validPos((i + 1, j)) or not grid[i + 1][j] & (
                CONNTO["U"] | tiles["."]
            ):
                curValidTraces &= validTraces & ~CONNTO["D"]

            if (
                validPos((i, j - 1))
                and (grid[i][j - 1] & CONNTO["R"]) == grid[i][j - 1]
            ):
                curValidTraces &= CONNTO["L"]
            elif not validPos((i, j - 1)) or not grid[i][j - 1] & (
                CONNTO["R"] | tiles["."]
            ):
                curValidTraces &= validTraces & ~CONNTO["L"]

            if (
                validPos((i, j + 1))
                and (grid[i][j + 1] & CONNTO["L"]) == grid[i][j + 1]
            ):
                curValidTraces &= CONNTO["R"]
            elif not validPos((i, j + 1)) or not grid[i][j + 1] & (
                CONNTO["L"] | tiles["."]
            ):
                curValidTraces &= validTraces & ~CONNTO["R"]

            try:
                assert curValidTraces
            except Exception:
                print(
                    f"No Valid Candidate when solving board at Pos{(i, j)} ({curValidTraces})"
                )
                print(f"For ref: {num2tile}")
                printG(grid, False)
                raise
            if not tryhard:
                if curValidTraces == (curValidTraces & -curValidTraces):
                    newgrid[i][j] = curValidTraces
                    changed.append((i, j))
                else:
                    newgrid[i][j] = grid[i][j]
            else:
                newgrid[i][j] = curValidTraces | tiles["."]
                if newgrid[i][j] != grid[i][j]:
                    changed.append((i, j))
                # shit is getting real
                # raise NotImplementedError()

    return newgrid, changed


keepSolving = True

while keepSolving:
    grid, keepSolving = solveBoard(grid)


def gridCost(grid: list[list[int]]):
    posweight = lambda i, j: 1000 * j + i + 1

    traceweight = {
        tiles["|"]: 2,
        tiles["-"]: 3,
        tiles["F"]: 5,
        tiles["7"]: 7,
        tiles["L"]: 11,
        tiles["J"]: 13,
        tiles["."]: 0,
        tiles["#"]: 0,
    }
    totalcost = 0

    for i in range(H):
        for j in range(W):
            totalcost += posweight(i, j) * traceweight[grid[i][j]]
    return totalcost


# printG(grid)
print(f"Q1: {gridCost(grid)}")

class DSU:
    def __init__(self, size: int):
        self.comp_id = list(range(size))
        self.comp_size = [1 for _ in range(size)]

    def find(self, nid: int):
        if self.comp_id[nid] != nid:
            self.comp_id[nid] = self.find(self.comp_id[nid])
        return self.comp_id[nid]

    def unite(self, x: int, y: int):
        x = self.find(x)
        y = self.find(y)
        if x == y:
            return

        x, y = (x, y) if self.comp_size[x] < self.comp_size[y] else (y, x)
        self.comp_id[y] = x
        self.comp_size[x] += self.comp_size[y]


keepTryHarding = True

gridDSU = DSU(H * W)


def To1D(pos: tuple[int, int]):
    i, j = pos
    return W * i + j


def unitePoint(pos: tuple[int, int]):
    i, j = pos
    points = []
    if grid[i][j] == tiles["-"]:
        points = [(i, j - 1), (i, j + 1)]
    if grid[i][j] == tiles["|"]:
        points = [(i - 1, j), (i + 1, j)]
    if grid[i][j] == tiles["F"]:
        points = [(i + 1, j), (i, j + 1)]
    if grid[i][j] == tiles["7"]:
        points = [(i + 1, j), (i, j - 1)]
    if grid[i][j] == tiles["L"]:
        points = [(i - 1, j), (i, j + 1)]
    if grid[i][j] == tiles["J"]:
        points = [(i - 1, j), (i, j - 1)]
    for p in points:
        if validPos(p):
            gridDSU.unite(To1D(pos), To1D(p))


for i in range(H):
    for j in range(W):
        if grid[i][j] == tiles["#"] or grid[i][j] == tiles["."]:
            continue
        unitePoint((i, j))

def iceBreaker(grid: list[list[int]]):
    changed = []
    for i in range(H):
        for j in range(W):
            if grid[i][j] & tiles["."]:
                neib = {
                    CONNTO["U"]: (i - 1, j),
                    CONNTO["D"]: (i + 1, j),
                    CONNTO["L"]: (i, j - 1),
                    CONNTO["R"]: (i, j + 1),
                }
                for direction, pos in neib.items():
                    ip, jp = pos
                    if not (
                        validPos(pos)
                        and grid[ip][jp] & tiles["."]
                        and gridDSU.find(To1D(pos)) == gridDSU.find(To1D((i, j)))
                        and gridDSU.comp_size[gridDSU.find(To1D((i,j)))] != H * W - cntBlocked
                    ):
                        continue
                    else:
                        grid[i][j] &= ~direction
                        if grid[i][j] - 2 == (grid[i][j] - 2) & (2 - grid[i][j]):
                            grid[i][j] &= ~2
                        changed.append((i, j))
                
                if grid[i][j] - 2 == (grid[i][j] - 2) & (2 - grid[i][j]):
                    grid[i][j] &= ~2
                    changed.append((i,j))
    return grid, changed


while keepTryHarding:
    grid, changed = solveBoard(grid, tryhard=True)
    for c in changed:
        unitePoint(c)
    if not changed:
        grid, changed = iceBreaker(grid)
        for c in changed:
            unitePoint(c)
    keepTryHarding = bool(changed)

# printG(grid, False)
print(f"Q2: {gridCost(grid)}")
