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

ipt = testInput2

tiles = {c: (1 << i) for i, c in enumerate("#.|-F7LJ")}
num2title = {(1 << i): c for i, c in enumerate("#.|-F7LJ")}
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


def printG(grid):
    print("\n".join(["".join([num2title[c] for c in l]) for l in grid]))


def solveBoard(grid: list[list[int]], tryhard: bool = False) -> tuple[list[list[int]], bool]:
    newgrid = [[0] * W for _ in range(H)]
    changed = False

    for i in range(H):
        for j in range(W):
            if grid[i][j] ^ tiles["."]:
                newgrid[i][j] = grid[i][j]
                continue
            curValidTraces = validTraces

            if validPos((i - 1, j)) and grid[i - 1][j] & CONNTO["D"]:
                curValidTraces &= CONNTO["U"]
            elif not validPos((i - 1, j)) or not grid[i - 1][j] & (CONNTO["D"] | tiles["."]):
                curValidTraces &= validTraces & ~CONNTO["U"]

            if validPos((i + 1, j)) and grid[i + 1][j] & CONNTO["U"]:
                curValidTraces &= CONNTO["D"]
            elif not validPos((i + 1, j)) or not grid[i + 1][j] & (CONNTO["U"] | tiles["."]):
                curValidTraces &= validTraces & ~CONNTO["D"]

            if validPos((i, j - 1)) and grid[i][j - 1] & CONNTO["R"]:
                curValidTraces &= CONNTO["L"]
            elif not validPos((i, j - 1)) or not grid[i][j - 1] & (CONNTO["R"] | tiles["."]):
                curValidTraces &= validTraces & ~CONNTO["L"]

            if validPos((i, j + 1)) and grid[i][j + 1] & CONNTO["L"]:
                curValidTraces &= CONNTO["R"]
            elif not validPos((i, j + 1)) or not grid[i][j + 1] & (CONNTO["L"] | tiles["."]):
                curValidTraces &= validTraces & ~CONNTO["R"]

            assert curValidTraces, (
                f"No Valid Candidate when solving board:\n{printG(grid)}\n at Pos{(i, j)}"
            )

            if not tryhard:
                if curValidTraces == (curValidTraces & -curValidTraces):
                    newgrid[i][j] = curValidTraces
                    changed = True
                else:
                    newgrid[i][j] = grid[i][j]
            else:

                #shit is getting real
                raise NotImplementedError()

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

printG(grid)
print(f'Q1: {gridCost(grid)}')
# Q1: 7917708420

keepTryHarding = True

while keepTryHarding:
    grid, keepTryHarding = solveBoard(grid, tryhard = True)

printG(grid)
print(f'Q2: {gridCost(grid)}')
