"""Exact cross-check of the Best Fit certificate, using Python 3 only.

python audit.py          Literal capacity comparisons and lifted Bellman tests:
                         all k=6 states, selected boundary states at k=256.
python audit.py --all    Also check all k=256 compressed inequalities.
This file does not import the search code or invoke the C++ verifier.
"""
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
from sys import argv

S = 10**12
A = 2*S//5
SMALL = [
    -292978507549, -292946448444, -296242451007, -302526845694,
    -312666251509, -327447171996, -609423641726, -601866935323,
    -603344659277, -602264596558, -604576805333, -607842617262,
    -609843296239, -613367294055, -618715623056, -623404775987,
    -624882639266, -630363319976, -638289808517, -646344543972,
    -652771825605,
]

def require(ok, msg):
    if not ok:
        raise ArithmeticError(msg)

def masks(k):
    yield ()
    for h in range(1,k+1):
        yield (h,)
    for h in range(2,k+1):
        for x in range(1,h):
            yield (x,h)

def verify(k, P, Z, L, data, audit_all, boundaries):
    D = 3*k*P+Z
    a = dict(zip(masks(k), [0]+data))
    require(len(data)==len(a)-1==k*(k+1)//2, 'certificate length')
    weights = [Z]+[P]*k
    stats = [10**30,-10**30]
    def gradient(num):
        require(num <= A*D, 'gradient failure')
        stats[1] = max(stats[1],num)

    def removals(B):
        start=0
        for i,end in enumerate(B):
            yield 2*P*(end-start),B[:i]+B[i+1:]
            start=end

    @lru_cache(maxsize=1536)
    def row(B):
        # Each dictionary comprises scaled b,c,f,R values.  R = DS(f+Q*).
        h=max(B,default=0)
        H=2*P*h
        lower=[(mass,row(smaller)) for mass,smaller in removals(B)]
        b,c,f,R = [[0]*(k+1) for _ in range(4)]
        J = [0]*(h+1) + [a[(B+(j,))[-2:]]-A*(len(B)==2)
                              for j in range(h+1,k+1)]
        for j in range(k+1):
            add=2*P*max(j-h,0)
            b[j]=((D-H-add)*a[B]+add*J[j]+sum(w*r[0][j] for w,r in lower))//D-L
        # Compute prefix masses independently of the recurrence for Q*.
        pref=Z*b[0]+P*sum(b[1:h+1])
        for t in range(h+1,k+1):
            C=Z+(t-1)*P
            E=D-C-H
            n=D*(C*S-L*(D+C)+E*a[B])+E*pref+sum(w*r[3][t] for w,r in lower)
            f[t]=n//(D**2-C**2)
            qstar=D*(L+f[t])-C*S-E*a[B]-sum(w*r[2][t] for w,r in lower)
            R[t]=D*f[t]+qstar
            pref+=P*b[t]
        tail=0
        for i in range(k,h,-1):
            v=tail+P*J[i]+(Z+(i-1)*P)*a[B]+2*P*(i-h)*f[i]
            c[i]=(v+sum(w*r[1][i] for w,r in lower))//D-L
            tail+=P*(J[i]+2*f[i])
        slack=(D-H)*S+Z*b[0]+P*(sum(b[1:])+2*sum(c))+sum(w*a[M] for w,M in removals(B))-D*(a[B]+L)
        require(slack>=0, 'negative slack')
        stats[0]=min(stats[0],slack)
        if B:
            bl,cl,fl,_=row(B[1:])
            gradient(D*(a[B[1:]]-a[B]))
            gradient(D*max(l-r for l,r in zip(bl,b)))
            if h<k:
                gradient(D*max(cl[i]-c[i] for i in range(h+1,k+1)))
                gradient(D*max(fl[t]-f[t] for t in range(h+1,k+1)))
        else:
            for t in range(1,k+1):
                gradient(D*L+(Z+(t-1)*P)*(max(b[:t])-f[t]))
        return b,c,f,R

    if audit_all:
        for B in masks(k):
            row(B)
        print('Compressed PASS: k=%d, min slack numerator=%d, max gradient numerator=%d, common denominator=%d'
              %(k,*stats,S*D),flush=True)
    if boundaries is None:
        return

    # Exact implicit q values: potentials are now scaled by S*D**3, including
    # two levels of recursive deletions. Each division is checked to be exact.
    Q=D**3
    @lru_cache(maxsize=150000)
    def q(B,t,j):
        b,_,f,_=row(B)
        C=Z+(t-1)*P
        E=D-C-2*P*max(B,default=0)
        v=sum(w*q(M,t,j) for w,M in removals(B))
        require(v%D==0,'inexact q arithmetic')
        return (-D*L+C*f[t]+E*b[j])*D**2+v//D

    # Encode U_i by i>0, V_j by -j<0, and Z by 0.  A state is (B,t,s),
    # where t=0 means no UU pair and s=None means no singleton.
    @lru_cache(maxsize=250000)
    def phi(B,t,s):
        B,d=B[-2:],max(len(B)-2,0)
        b,c,f,_=row(B)
        if t:
            value=f[t]*Q if s is None else q(B,t,-s)
        elif s is None:
            value=a[B]*Q
        else:
            value=(c[s] if s>0 else b[-s])*Q
        return value-A*d*Q

    def symbolic(B,t,s,x):
        if x>0 and B and x<=B[-1]:
            i=next(i for i,r in enumerate(B) if r>=x)
            return B[:i]+B[i+1:],t,s,0
        if t and (x>0 or -x>=t):
            return B,0,s,0
        if s is None:
            return B,t,x,1
        if s>0 and x>0:
            return B,max(s,x),None,0
        if 0<max(s,x)<=-min(s,x):
            return B+(-min(s,x),),0,None,0
        return B,t,None,0

    scale=3**(k-1)
    cap=240*scale
    size={0:120*scale}
    for i in range(1,k+1):
        size[i]=76*scale+3**(i-1)
        size[-i]=88*scale-2*3**(i-1)
        require(2*size[i]+size[-i]==cap,'offline triple')
    require(2*size[0]==cap,'offline pair')

    def brute(config,x):
        # Literal BF: compare integer loads, not thresholds or symbolic rules.
        loads=[sum(size[i] for i in group) for group in config]
        fit=[j for j,l in enumerate(loads) if l+size[x]<=cap]
        bins=list(config)
        if fit:
            ix=max(fit,key=loads.__getitem__)
            bins[ix]=bins[ix]+(x,)
        else:
            bins.append((x,))
        active=[];t=0;s=None
        for group in bins:
            total=sum(size[i] for i in group)
            require(total<=cap,'overfilled bin')
            if total+size[1]>cap:
                continue
            if len(group)==1:
                require(s is None,'two singletons')
                s=group[0]
            elif min(group)>0:
                require(len(group)==2 and not t,'two UU pairs')
                t=max(group)
            else:
                require(len(group)==2 and min(group)<0<max(group),'unexpected live pair')
                active.append(-min(group))
        return tuple(sorted(active)),t,s,int(not fit)

    def contexts(h,all_small):
        def pick(seq):
            if all_small or len(seq)<4:return seq
            return sorted(set((seq[0],seq[1],seq[len(seq)//2],seq[-1])))
        yield 0,None
        for j in pick(range(k+1)):yield 0,-j
        for i in pick(range(h+1,k+1)):yield 0,i
        for t in pick(range(h+1,k+1)):
            yield t,None
            for j in pick(range(t)):yield t,-j

    exhaustive=(boundaries=='all')
    if exhaustive:
        boundaries=[b for n in range(k+1) for b in combinations(range(1,k+1),n)]
    checks=states=weighted=0
    for B in boundaries:
        h=max(B,default=0)
        for t,s in contexts(h,exhaustive):
            states+=1
            if t and s is None:
                kept=B[-2:]
                _,_,f,R=row(kept)
                tot=sum(weights[j]*q(kept,t,j) for j in range(t))
                require(tot>=(R[t]-D*f[t])*Q,'implicit sum below Q*')
                weighted+=1
            pred={x:symbolic(B,t,s,x) for x in size}
            # Test the original, untruncated one-step inequality directly.
            gain=0
            for x,(C,l,r,reward) in pred.items():
                mass=Z if x==0 else P if x<0 else 2*P
                gain+=mass*(reward*S*Q+phi(C,l,r))
            require(gain>=D*(L*Q+phi(B,t,s)),'full Bellman violation')
            keys=B+((t,) if t else ())
            if exhaustive:
                combos=product(*(range(1,j+1) for j in keys))
            else:
                combos=set([tuple(1 for j in keys),keys,tuple((j+1)//2 for j in keys)])
            for lower in combos:
                config=[(i,-j) for i,j in zip(lower,B)]
                if t:config.append((lower[-1],t))
                if s is not None:config.append((s,))
                for x,expect in pred.items():
                    require(brute(config,x)==expect,'literal/symbolic discrepancy')
                    checks+=1
    print('Literal PASS: k=%d, states=%d, capacity transitions=%d, explicit q sums=%d'
          %(k,states,checks,weighted),flush=True)

if __name__=='__main__':
    verify(6,97,54,389086000000,SMALL,True,'all')
    cases=[(),(1,),(2,),(128,),(255,),(256,),(1,2),(1,128),(1,256),
           (127,128),(127,255),(255,256),(1,2,3),(1,127,128),(2,128,255),
           (1,128,256),(1,2,127,128,255,256),tuple(range(1,257))]
    data=list(map(int,Path(__file__).with_name("certificate.txt").read_text().split()))
    verify(256,97,2304,394192166667,data,'--all' in argv,cases)
