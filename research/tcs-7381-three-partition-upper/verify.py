"""Finite consistency tests only, not the source of either asymptotic upper bound.
Python 3 standard library; no external files. Run: python3 verify.py
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb
from fractions import Fraction as F

CAP = 48
ITEMS = (13,15,17,24)

def check(condition):
    if not condition:
        raise ArithmeticError('audit discrepancy')

def good(xs, i, w):
    return xs[i]+xs[i+1]+min(xs[i+2:i+w]) <= CAP

def charges(xs, statuses, completed, w):
    hit=Counter()
    for i in range(len(xs)-w+1):
        if statuses[i] or not good(xs,i,w):
            continue
        j=next((j for j in range(i,i+w) if completed[j]),None)
        check(j is not None)
        check((j-i)%2==statuses[j])
        hit[j]+=1
    for j,mass in hit.items():
        check(mass<=(2 if w==4 or statuses[j]==0 else 1))
    return sum(hit.values())

any_runs=bf_runs=0
def visit(xs=(), bins=(), statuses=(), completed=(), bf=True):
    global any_runs,bf_runs
    n=len(xs)
    now=sum(c==1 for l,c in bins)
    check(now<=1)
    if n>=3:
        any_runs+=1
        T=sum(completed)
        c0=sum(int(d and not s) for s,d in zip(statuses,completed))
        check(len(bins)==(n-T+1)//2)
        check(statuses.count(0)==len(bins)+c0)
        check(charges(xs,statuses,completed,3)<=T+c0)
        if bf:
            bf_runs+=1
            check(charges(xs,statuses,completed,4)<=2*T)
    if n==8:
        return
    for x in ITEMS:
        choices=sorted({state for state in bins if state[0]+x<=CAP})
        if not choices:
            choices=[(0,0)]
        for load,c in choices:
            new=list(bins)
            if c:
                new.remove((load,c))
            new.append((load+x,c+1))
            visit(xs+(x,),tuple(sorted(new)),statuses+(now,),completed+(int(c==2),),
                  bf and load==choices[-1][0])

def orbit_tests():
    triples=[t for t in combinations_with_replacement(ITEMS,3) if sum(t)<=CAP]
    checks=0
    for r,s,t in product(triples,repeat=3):
        for a,b in product(range(3),repeat=2):
            vals=[r[i]+s[(a+i)%3]+t[(b+i)%3] for i in range(3)]
            check(min(vals)<=CAP)
            checks+=1
    return checks

def probability_tests():
    # All labelled m-subsets; for the four-window event also enumerate the
    # six possible unordered pairs of the first two positions within each set.
    counts=0
    for xs in [(13,13,14,16,17,18,23,24),
               (13,14,15,16,17,18,19,20,21,22),
               (13,13,13,13,18,18,18,18),
               (24,)*8,(16,)*8]:
        n=len(xs)
        q,r=[F(sum(good(w,0,k) for w in product(xs,repeat=k)),n**k) for k in [3,4]]
        check(r>=q+q*(1-q)/3)
        for k in [3,4]:
            laws={}
            for cols in combinations(range(n),k):
                arr=[xs[i] for i in cols]
                if k==3:
                    mass=int(sum(arr)<=CAP)
                else:
                    mass=0
                    for i,j in combinations(range(4),2):
                        short=min(arr[h] for h in range(4) if h!=i and h!=j)
                        mass+=int(arr[i]+arr[j]+short<=CAP)
                laws[cols]=mass
            total=comb(n,k)*(1 if k==3 else 6)
            qd=F(sum(laws.values()),total)
            check(abs(qd-(q if k==3 else r))<=F(comb(k,2),n))
            for m in range(k,n+1):
                prob=[]
                for keep in combinations(range(n),m):
                    mass=sum(laws[c] for c in combinations(keep,k))
                    prob.append(F(mass,comb(m,k)*(1 if k==3 else 6)))
                check(sum(prob)==len(prob)*qd)
                check(sum((p-qd)**2 for p in prob)<=len(prob)*F(2*k*k,m))
                counts+=1
    return counts

if __name__=='__main__':
    visit()
    check(bf_runs==sum(4**r for r in range(3,9)))
    print('Any Fit distinct load-history runs:',any_runs)
    print('Best Fit labelled size sequences:',bf_runs)
    print('Three-row orbits:',orbit_tests())
    print('Subset variance cases:',probability_tests())
    print('PASS')
