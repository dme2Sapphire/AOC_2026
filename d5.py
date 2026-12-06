import re
from pathlib import Path

defaultInput = Path('input5.txt').read_text()

ipt = defaultInput

instValid = re.findall(r'\[(\S+)\]',ipt)

def transform(ins: str, opnum: int) -> int:
    if all(ord('a') <= ord(i) <= ord('z') for i in ins):
        match ins:
            case 'bksp':
                return opnum // 10
            case 'oct':
                return int(str(oct(opnum)).split('0o')[1])
            case _:
                assert False

    match ins[0]:
        case '*':
            return opnum * int(ins[1])
        case '/':
            return opnum // int(ins[1])
        case _:
            if len(ins) == 1:
                return 10 * opnum + int(ins)
            else:
                opn1, opn2 = ins.split('->')
                return int(str(opnum).replace(opn1, opn2))

iset = set({0})
for _ in range(3):
    oset = set()
    for num in iset:
        for ins in instValid:
            oset.add(transform(ins, num))
    iset = oset

print(f'Q1: {sum(oset)}')

def transformlimited(ins: str, opnum: int) -> int:
    transformed = transform(ins, opnum)
    return opnum if transformed >= 10000 else transformed

iset = set({0})
while(True):
    oset = set()
    for num in iset:
        for ins in instValid:
            oset.add(transformlimited(ins, num))
    if iset == oset: break
    iset = oset

print(f'Q2: {sum(oset)}')