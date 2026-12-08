import math
from pathlib import Path

defaultInput = Path("input8.txt").read_text()

testInput = """Seed: abcde
Password start: 60
Password length: 8
"""

ipt = defaultInput

seed, minlen, pwdlen = [i.split()[-1] for i in ipt.splitlines()]
seedlen, minlen, pwdlen = len(seed), int(minlen), int(pwdlen)


def letpos(pos: int, seedlen: int) -> int:
    if pos < seedlen:
        return pos
    pos_afterseed = pos - seedlen
    est_low = math.floor(math.sqrt(pos_afterseed * 2 + 0.25) - 0.5)
    groupstart = est_low * (est_low + 1) // 2
    newpos = (est_low * 2 + seedlen - pos) + groupstart
    return letpos(newpos, seedlen)


print(
    f"Q1: {''.join([seed[letpos(i, seedlen)] for i in range(minlen - 1, minlen + pwdlen - 1)])}"
)

minlen += 100000000000000
print(
    f"Q2: {''.join([seed[letpos(i, seedlen)] for i in range(minlen - 1, minlen + pwdlen - 1)])}"
)
