import heapq
import math
from collections import deque
from pathlib import Path

defaultInput = Path("input10.txt").read_text()

testInput = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""

ipt = defaultInput


def parseBoards(ipt: str) -> list[list[str]]:
    boards = []

    cur_board = []
    for line in ipt.splitlines():
        if line:
            cur_board.append(line.strip())
        else:
            boards.append(cur_board)
            cur_board = []
    if cur_board:
        boards.append(cur_board)

    return boards


def printB(board: list[str]):
    print("\n".join(board))


def solveBoard(board: list[str]):
    sources = []
    targets = []

    for y, line in enumerate(board):
        sources += [(y, x) for x, letter in enumerate(line) if letter == "@"]
        targets += [(y, x) for x, letter in enumerate(line) if letter == "S"]

    total_steps = 0
    for source in sources:
        total_steps += solveRobot(source, targets, board)
    return total_steps


def solveRobot(
    source: tuple[int, int], targets: list[tuple[int, int]], board: list[str]
):
    H = len(board)
    W = len(board[0])

    v = {source: 0}
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    q = deque([source])
    result = (-1, -1)

    validcoord = lambda c: (0 <= c[0] < H) and (0 <= c[1] < W)

    while q:
        cur = q.popleft()
        cur_dist = v[cur]
        for d in directions:
            nxt_y, nxt_x = cur[0] + d[0], cur[1] + d[1]
            if (
                ((nxt_y, nxt_x) in v)
                or not validcoord((nxt_y, nxt_x))
                or board[nxt_y][nxt_x] == "#"
            ):
                continue
            v[(nxt_y, nxt_x)] = cur_dist + 1
            q.append((nxt_y, nxt_x))
            if (nxt_y, nxt_x) in targets:
                result = (nxt_y, nxt_x)
                return v[result]

    return v[result]


boards = parseBoards(ipt)

print(f"Q1: {math.prod([solveBoard(b) for b in boards])}")


def solveBoardcast(board: list[str], heurs: bool = False):
    sources = []
    targets = []

    for y, line in enumerate(board):
        sources += [(y, x) for x, letter in enumerate(line) if letter == "@"]
        targets += [(y, x) for x, letter in enumerate(line) if letter == "S"]

    sources.sort(key=lambda k: k[1])
    targets.sort(key=lambda k: k[1])
    t = tuple(targets)

    H = len(board)
    W = len(board[0])

    robotNum = len(sources)

    msource = tuple(sources)
    v = {msource: 0}
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    q = deque([msource])
    result = tuple([(-1, -1)] * robotNum)

    validcoord = lambda c: (0 <= c[0] < H) and (0 <= c[1] < W)
    blocked = lambda c: board[c[0]][c[1]] == "#"

    while q:
        cur = q.popleft()
        cur_dist = v[cur]

        for idx, d in enumerate(directions):
            nxt_cand = tuple((c[0] + d[0], c[1] + d[1]) for c in cur)
            nxt = tuple(
                cur[idx] if (blocked(n) or not validcoord(n)) else n
                for idx, n in enumerate(nxt_cand)
            )
            if nxt == cur:
                continue
            if nxt in v:
                v[nxt] = min(v.get(nxt, 100000), cur_dist + 1)
                continue
            v[nxt] = cur_dist + 1
            # After heurstic, not giving best answer :(
            if heurs and idx <= 1:
                q.appendleft(nxt)
            else:
                q.append(nxt)

            if nxt == t:
                result = nxt
                print(f"Solved board:\n{'\n'.join(board)}")
                return v[result]

    return v[result]


# for idx, b in enumerate(boards):
    # if idx == 1:
    #     print(idx, solveBoardcast(b, heurs=False))
    # else:
    #     if idx != 1: print(idx, solveBoardcast(b))
    # pass

# [28,33?,33,88,475]


def mht_dist(p, q, cnt):

    dist = 0
    for i in range(cnt):
        dist += abs(p[i][0] - q[i][0])
        dist += abs(p[i][1] - q[i][1])
    return dist


def max_mht_dist(p, q, cnt):
    maxdist = 0
    for i in range(cnt):
        dist = 0
        dist += abs(p[i][0] - q[i][0])
        dist += abs(p[i][1] - q[i][1])
        maxdist = max(dist, maxdist)
    return maxdist


def solveBoardcast_Astar(board: list[str]):

    sources = []
    targets = []

    for y, line in enumerate(board):
        sources += [(y, x) for x, letter in enumerate(line) if letter == "@"]
        targets += [(y, x) for x, letter in enumerate(line) if letter == "S"]

    sources.sort(key=lambda k: k[1])
    targets.sort(key=lambda k: k[1])

    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

    t = tuple(targets)

    H = len(board)
    W = len(board[0])

    validcoord = lambda c: (0 <= c[0] < H) and (0 <= c[1] < W)
    blocked = lambda c: board[c[0]][c[1]] == "#"

    robotNum = len(sources)

    msource = tuple(sources)

    bfsDist = {loc: 0 for loc in t}
    v = deque([loc for loc in t])

    while v:
        cur = v.popleft()
        cur_dist = bfsDist[cur]
        for d in directions:
            new_coord = (cur[0] + d[0], cur[1] + d[1])
            if (
                validcoord(new_coord)
                and not blocked(new_coord)
                and not new_coord in bfsDist
            ):
                v.append(new_coord)
                bfsDist[new_coord] = cur_dist + 1

    close_set = {msource: 0}
    open_set = [(close_set[msource] + max([bfsDist[p] for p in msource]), msource)]

    result = tuple([(-1, -1)] * robotNum)

    while open_set:
        cur = heapq.heappop(open_set)
        cur = cur[1]
        if cur == t:
            result = cur
            # print(f"Solved board:\n{'\n'.join(board)}")
            return close_set[result]

        cur_dist = close_set[cur]

        for d in directions:
            nxt_cand = tuple((c[0] + d[0], c[1] + d[1]) for c in cur)
            nxt = tuple(
                cur[idx] if (blocked(n) or not validcoord(n)) else n
                for idx, n in enumerate(nxt_cand)
            )
            if nxt == cur:
                continue

            if nxt not in close_set or cur_dist + 1 < close_set[nxt]:
                close_set[nxt] = cur_dist + 1
                heapq.heappush(
                    open_set,
                    (
                        close_set[nxt] + max([bfsDist[p] for p in nxt]),
                        nxt,
                    ),
                )
            # if nxt in v and (v[nxt] + mht_dist(nxt, t, robotNum)/robotNum, nxt) in q:
            # print(q)
            # pass

    return close_set[result]


print(f"Q2: {math.prod([solveBoardcast_Astar(b) for idx, b in enumerate(boards)])}")

# That gave 25 for board[1].... jk i just brute forced down from 28 using near greedy
# (I accidentally used total manhatton dist instead of mean dist or whatever this is)

# ok, fixed by using h(pos) = bfsDist(pos)
# it only takes several secs now
