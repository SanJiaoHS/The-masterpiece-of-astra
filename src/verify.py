"""Numerical audits and tables. Python 3.10+, standard library, no network.

Use --tables to save a reproducible CSV and the figure data, --large-y for
cell-centroid cumulative counts independent of the Y polynomial.
"""
from collections import Counter
from pathlib import Path
from math import isqrt
import csv
import json
import sys
import hexagon as h

OUT = Path(__file__).resolve().parents[1]/"data"


def three_audit():
    count, parallel = Counter(),[]
    for n in range(4,1000001):
        d,t,p = h.three_count(n)
        assert t in (1,2)
        count[t,p] += 1
        if t==2 and p:
            parallel.append(n)
        if n<=2500:
            v,choices = h.three(n)
            assert d==v and t==len(choices)
    assert parallel==[95]
    print("D3 frequencies (class count, parallel optimal):",count)
    u,v = 3,1
    print("Cross-type ties:")
    for j in range(102):
        for sign in (1,-1):
            n,a = divmod(u-3*sign,18)
            x,b = divmod(v-3-2*sign,6)
            ok = a==b==0 and (x-n)%4==(1 if sign==1 else 2)
            assert ok == (sign==1 and j%12==5)
            if ok:
                assert h.three_count(n)==(2*x+1,2,True)
                assert len(h.three(n)[1])==2
                if j<30:
                    print(j,n)
        u,v=2*u+3*v,u+2*v
    assert all((z**3+z*z+8*z+9)%13 for z in range(13))


def approximation_audit():
    """Test the three cuts on p.14, using actual polygon intersections."""
    best={}
    tested=0
    for n in range(128,1000001):
        k=(isqrt(10*n*n)+1)//2
        w,rem=divmod(4*k-n,13)
        if rem:
            continue
        ell=(isqrt(6*n*n)+1)//2
        height=2*n-k
        z=ell-height-w
        a,R=h.split(h.board(n),1,height)
        b,Q=h.split(R,0,w)
        last,tri=h.split(Q,2,z)
        pieces=a,b,tri,last
        assert list(map(len,pieces))==[4,5,3,6]
        vals=list(map(h.area,pieces))
        assert vals[:3]==[k*k-n*n,2*(n+height)*(n-w)-height*height,ell*ell]
        assert sum(vals)==6*n*n
        d=max(vals)-min(vals)
        tested+=1
        if n%4 not in best or d*d*best[n%4][0]<n*best[n%4][1]**2:
            best[n%4]=(n,d)
    print("Three-cut checks (n,D of best D/sqrt(n) by residue):",tested,sorted(best.items()))


def mass(n,k):
    """Joint cumulative counts of cells, without the polygon or area formulas."""
    s = 2*n+1
    tables = [[[0]*s for _ in range(s)] for _ in range(3)]
    for u in range(1-3*n,3*n):
        if u%3==0:
            continue
        for v in range(-3*n+u%3,3*(2*n-k),3):
            z=-u-v
            if abs(z)>=3*n:
                continue
            a,b,c=u//3+n,v//3+n,z//3+n
            tables[0][a+1][b+1]+=1
            tables[1][b+1][c+1]+=1
            tables[2][c+1][a+1]+=1
    for arr in tables:
        for i in range(1,s):
            prev,row=arr[i-1],arr[i]
            carry=0
            for j in range(1,s):
                carry+=row[j]
                row[j]=prev[j]+carry
    return tables


def large_y_audit():
    checks,aps,valid=0,0,0
    for n in [*range(128,157),172,184,210,232,256,301,333,450,512]:
        u=h.ceiling(n)
        lo,hi=(6*n*n-3*u+3)//4,(6*n*n+3*u)//4
        for k in range(1+isqrt(n*n+lo-1),isqrt(n*n+hi)+1):
            pred=set(h.y_apices(n,k,u,lo,hi))
            tab=mass(n,k)
            checks+=1
            assert tab[0][-1][-1]==7*n*n-k*k
            for v in range(1-n,2*n-k):
                for p in range(max(1-n,1-n-v),min(n,n-v)):
                    aps+=1
                    if not lo<=tab[0][-1][v+n]-tab[0][p+n][v+n]<=hi:
                        continue
                    q=-p-v
                    if (lo<=tab[1][-1][q+n]-tab[1][v+n][q+n]<=hi
                            and lo<=tab[2][-1][p+n]-tab[2][q+n][p+n]<=hi):
                        valid+=1
                        assert (p,v,q) in pred,(n,k,p,v,q)
    print("Large Y check (cap regions, apices, within window):",checks,aps,valid)


def strips(n):
    """Yield (rhombus, width, number of pieces, shortest height, remainder).

    Use consecutive heights starting at the shortest height and increase the
    largest 'remainder' of them by one. This representation allows iteration
    without materializing every parallelogram.
    """
    if n<4096:
        raise ValueError("The strip construction assumes n >= 4096.")
    k=2*(isqrt(16*n)//13)
    m,r=divmod(n,k)
    W=m+3*k//2+4+int(r>0)
    cap=h.first_true(1,n,lambda v:v*(2*W+v+1)>2*n)-1
    assert cap>=1
    widths=set()
    for i in range(3):
        start=1+i*(k//2+2)
        values=sorted(m+s*d for d in range(start,start+k//2) for s in (-1,1))
        assert sum(values)+r==n
        for j,w in enumerate(values):
            w+=int(j>=k-r)
            assert w>0 and w not in widths
            widths.add(w)
            # ell = floor(5w/(9*n^(1/6))+1/2)
            ell=min(cap,h.first_true(0,w,lambda v:(9*(2*v+1))**6*n>(10*w)**6))
            assert ell>0
            a,b=divmod(n-ell*(ell-1)//2,ell)
            assert a>W and w<=W
            assert ell*a+ell*(ell-1)//2+b==n
            yield i,w,ell,a,b
    # Independently check no height is as short as any width.
    w=max(widths)
    assert w==W
    ell=min(cap,h.first_true(0,w,lambda v:(9*(2*v+1))**6*n>(10*w)**6))
    assert (n-ell*(ell-1)//2)//ell > w


def strip_stats(n):
    rows,lo,hi=0,6*n*n,0
    for _,w,ell,a,b in strips(n):
        rows += ell
        lo=min(lo,2*w*a)
        hi=max(hi,2*w*(a+ell-1+int(b>0)))
    return rows,lo,hi,hi-lo


def worked_examples():
    assert h.three_count(15)==(19,1,False)
    assert h.four(15)[0]==26
    assert h.four(12)[0]==2
    assert h.four(7327)[0]==199
    for n in (8,95):
        a,b=h.three(n)[1].values()
        assert sorted(map(h.area,a))==sorted(map(h.area,b))
    n,k=140,221
    d,sol=h.four(n)
    u=h.ceiling(n)
    lo,hi=(6*n*n-3*u+3)//4,(6*n*n+3*u)//4
    assert (u,lo,hi,d)==(318,29162,29638,311)
    assert sol['areas']==[29241,29376,29552,29431]
    points=list(h.y_apices(n,k,u,lo,hi))
    assert len(points)==6 and (4,-32,28) in points
    assert {n+v for p,v,q in points}=={107,108,109}
    assert sum(1 for v in range(1-n,2*n-k)
               for p in range(max(1-n,1-n-v),min(n,n-v)))==43801
    sizes=set()
    for _,w,ell,a,b in strips(4096):
        heights=[a+j+int(j>=ell-b) for j in range(ell)]
        assert sum(heights)==4096
        for x in heights:
            pair=tuple(sorted((w,x)))
            assert pair not in sizes
            sizes.add(pair)
    assert len(sizes)==1700
    assert strip_stats(4096)==(1700,54250,66586,12336)
    # A regression case for the height cap: swapped side lengths collide.
    uncapped=Counter()
    for _,w,_,_,_ in strips(4096):
        ell=h.first_true(0,w,lambda v:(9*(2*v+1))**6*4096>(10*w)**6)
        a,b=divmod(4096-ell*(ell-1)//2,ell)
        for j in range(ell):
            height=a+j+int(j>=ell-b)
            uncapped[tuple(sorted((w,height)))]+=1
    assert {p:c for p,c in uncapped.items() if c>1}=={
        (167,168):2,(167,169):2,(168,169):2}
    print("Worked examples: OK")


def data(limit=10000):
    OUT.mkdir(exist_ok=True)
    counts=Counter()
    records=[]
    best4=[]
    examples = {}
    for n in range(2,limit+1):
        a,three_orbits,parallel = h.three_count(n) if n>=4 else (2*n+2,n-1,False)
        b,sol=h.four(n)
        assert max(sol['areas'])-min(sol['areas'])==b and sum(sol['areas'])==6*n*n
        assert b>=min(n,(2*h.delta(n)+2)//3)
        rows=sol['form']
        counts[rows]+=1
        records.append((n,a,three_orbits,int(parallel),b,rows,*sol['areas'],sol['examined']))
        if b<=5:
            best4.append((n,b))
        if n<=256:
            three_data = []
            if n>=4:
                for (name,k,z),polys in h.three(n)[1].items():
                    three_data.append(dict(form=name,areas=[h.area(p) for p in polys],pieces=polys))
            examples[n]={'three':three_data,'four':sol}
        if n in (10,100,128,1000,5000,limit):
            print('computed through',n,flush=True)
    with (OUT/"defects.csv").open('w',newline='',encoding='utf-8') as out:
        w=csv.writer(out)
        w.writerow(['n','D3','D3_orbits','parallel_optimal','D4','one_D4_form',
                    'area1','area2','area3','area4','candidates_scored'])
        w.writerows(records)
    (OUT/'examples.json').write_text(json.dumps(examples,separators=(',',':')),encoding='utf-8')
    print("One selected witness per n:",counts)
    print("D4 at most 5:",best4)
    print("Maximum scored, n>=128:", max((r[-1],r[0]) for r in records if r[0]>=128))
    for a,b in [(1,2),(2,3)]:
        small=[n for n,_,_,_,val,*_ in records if val**b<=n**a]
        other=[n for n in small if n%4 or h.delta(n)**b>n**a]
        print(f"D4 <= n^({a}/{b}):",len(small),"without a central witness:",other)
    for n in (4096,10000,100000,10**6,10**8):
        print('strips:',n,strip_stats(n))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Use Python without -O.")
    h.check_small_exclusions()
    worked_examples()
    from fractions import Fraction
    C=Fraction(9,5)
    endpoints=(Fraction(73,104),Fraction(265,104))
    assert 2*max(x*x/C+C*C/x for x in endpoints)<Fraction(978,100)
    for n in range(4096,5100):
        strip_stats(n)
    print('Strip checks for n=4096..5099: OK')
    print('Arithmetic exclusions, n=3..100: OK')
    three_audit()
    if '--large-y' in sys.argv:
        approximation_audit()
        large_y_audit()
    if '--tables' in sys.argv:
        data()
    for n in [10**12,10**60+3,10**100]:
        d,sol=h.four(n)
        print(n,d,sol['form'],sol['examined'])
    print('OK')
