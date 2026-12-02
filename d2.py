import itertools as it
from collections import Counter

# roygbv
LEN_CYCLE = 6
CYCLE = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

with open("input2.txt", "r") as ipt:
    moves = ipt.readline().strip()
    count_moves = Counter(moves)

    # We view the waypoints by a cycle of 6
    # if CYCLE[next_move] <= cur_pos % 6
    # then we enter the next cycle
    # otherwise we stay in the same cycle
    # thus we determine the cycle we arrive on (`cur_cyc`)
    # the pos we are on is determined by the last move

    moves = "r" + moves
    pair_mv = it.pairwise(moves)
    cur_cyc = 0
    for p in pair_mv:
        if CYCLE[p[1]] <= CYCLE[p[0]]:
            cur_cyc += 1

    print(f"Q1: {cur_cyc * LEN_CYCLE + CYCLE[moves[-1]]}")

    # To maximize the distance we travel
    # First we need to maximize the cycles we go
    # iff we maximize the time where cur_pos % 6 <= CYCLE[next_move]
    # Cuz we start at zero (r)
    # the optimal is 0...05...54...43...32...21...1
    # effective cycles traveled is the len(moves) - 1 (`05` is not inversed)
    # pos end on is the smallest pos in cycle presented (except 0)

    e_cyc = count_moves.total() - 1 if count_moves.total() != count_moves['r'] else 0

    present_pos = []
    for k in count_moves:
        if CYCLE[k] != 0:
            present_pos.append(CYCLE[k])
    print(f"Q2: {e_cyc * LEN_CYCLE + min(present_pos)}")
