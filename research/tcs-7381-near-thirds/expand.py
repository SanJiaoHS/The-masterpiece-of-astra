"""Lossy grid sampling for discovery; EXACT decoding for verification.

python3 expand.py samples.txt > strict-full.txt
python3 expand.py --pack candidate-768.txt > samples-alternative.txt
Only standard-library integers. Rounding is to nearest, ties toward +infinity.
"""
from math import comb, factorial, prod
from functools import lru_cache
from pathlib import Path
from sys import argv, stdout

K, M = 768, 6

def blocks(h):
    x = 1
    while x < h-1:
        d = min(max(1, x//8), (h-1-x)//M)
        if d==0:
            yield x,h-1,1
            break
        yield x,x+M*d,d
        x+=M*d

@lru_cache(None)
def weights(i,d):
    # Integer numerators of the cardinal Lagrange polynomials on 0,d,...,6d.
    return tuple((-1)**(M-j)*comb(M,j)*prod(i-r*d for r in range(M+1) if r!=j)
                 for j in range(M+1))

def expand(data):
    take=iter(data)
    full=[next(take) for _ in range(K)]
    for h in range(2,K+1):
        row=[next(take)]
        for x,y,d in blocks(h):
            nodes=[row[-1]]+[next(take) for _ in range((y-x)//d)]
            if d==1:
                row.extend(nodes[1:])
                continue
            den=factorial(M)*d**M
            for i in range(1,y-x+1):
                num=sum(w*r for w,r in zip(weights(i,d),nodes))
                row.append((num+den//2)//den)
        if len(row)!=h-1:
            raise ValueError("row length")
        full.extend(row)
    if next(take,None) is not None:
        raise ValueError("extra sample")
    return full

def pack(full):
    if len(full)!=K*(K+1)//2:
        raise ValueError("wrong number of full entries")
    data=full[:K]
    for h in range(2,K+1):
        row=[None]+full[K+(h-1)*(h-2)//2 : K+(h-1)*h//2]
        data.append(row[1])
        for x,y,d in blocks(h):
            data.extend(row[x+d:y+1:d])
    return data

if __name__=='__main__':
    if len(argv) not in (2,3) or (len(argv)==3 and argv[1]!='--pack'):
        raise SystemExit("usage: python3 expand.py [--pack] filename")
    values=list(map(int,Path(argv[-1]).read_text(encoding='ascii').split()))
    result=pack(values) if len(argv)==3 else expand(values)
    stdout.write(''.join(str(x)+'\n' for x in result))
