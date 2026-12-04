from pathlib import Path

defaultInput = Path('input4.txt').read_text()
testInput1 = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

def minIns(s: str) -> int:
    l = len(s)
    for i in range(1,l+1):
        for j in range(i):
            v = len({c for c in s[j::i] if c != '?'}) <= 1
            if not v:
                break
        if v:
            return i

ipt = defaultInput
ans1 = 0
for s in ipt.splitlines():
    ans1 += minIns(s)

print(f'Q1: {ans1}')

s2 = "".join(ipt.splitlines())

print(f'Q2: {minIns(s2)}')