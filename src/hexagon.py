"""Exact three- and four-piece defects in a regular lattice hexagon.

Python 3.10+, standard library. A polygon is a tuple of cyclically ordered
cube-coordinate vertices (u,v,z) where u+v+z=0. The area unit is one
small equilateral triangle. No floating point is used in the search.
"""
from itertools import combinations
from math import isqrt


def board(n):
    return ((0,n,-n),(n,0,-n),(n,-n,0),(0,-n,n),(-n,0,n),(-n,n,0))


def clip(poly, axis, level, side=1):
    """Keep side*(coordinate - level) >= 0."""
    out = []
    for a,b in zip(poly,poly[1:]+poly[:1]):
        u = (a[axis]-level)*side
        v = (b[axis]-level)*side
        if u>=0:
            out.append(a)
        if u*v<0:
            c = tuple(x+(y-x)*u//(u-v) for x,y in zip(a,b))
            assert c[axis]==level and sum(c)==0
            out.append(c)
    return tuple(out)


def area(poly):
    return abs(sum(x*v-y*u for (x,y,_),(u,v,_) in zip(poly,poly[1:]+poly[:1])))


def split(poly,axis,level):
    return clip(poly,axis,level),clip(poly,axis,level,-1)


def shape(poly):
    """All pairwise squared distances times two; account for vertex order."""
    def key(p):
        return tuple(sum((x-y)**2 for x,y in zip(a,b))
                     for i,a in enumerate(p) for b in p[:i])
    return min(key(p[j:]+p[:j]) for p in (poly,poly[::-1]) for j in range(len(p)))


def score(pieces):
    sizes = [area(p) for p in pieces]
    if not all(sizes):
        return None
    if any(sizes[i]==sizes[j] and shape(pieces[i])==shape(pieces[j])
           for i,j in combinations(range(len(pieces)),2)):
        return None
    return max(sizes)-min(sizes)


def three(n):
    """Defect and every optimal partition up to the hexagon's dihedral group, n>=4."""
    if n<4:
        raise ValueError("The symmetry classification starts at n=4.")
    x = isqrt(3*n*n)
    options = {}
    for k in (x,x+1):
        m = k-n
        cap,rest = split(board(n),1,n-m)
        for w in sorted({(m+1)//4,(m+2)//4}):
            options['T',k,w]=(cap,*split(rest,0,w))
    cap,rest = split(board(n),1,2*n-x)
    options['parallel',x,x+1]=(cap,*split(rest,1,x+1-2*n))
    values = {key:score(pcs) for key,pcs in options.items()}
    assert None not in values.values()
    best = min(values.values())
    return best,{key:options[key] for key,val in values.items() if val==best}


def three_count(n):
    """Return D3, number of symmetry classes, and whether parallel is optimal."""
    if n<4:
        raise ValueError("n must be at least four")
    x = isqrt(3*n*n)
    def t(k):
        r = abs((k-n+2)%4-2)
        g = (3*n-k)*r
        return max(g,(3*abs(k*k-3*n*n)+g)//2),1+int(r==2)
    a,u = t(x)
    b,v = t(x+1)
    s = 2*x+1
    val = min(s,a,b)
    return val,int(s==val)+u*(a==val)+v*(b==val),s==val


def delta(n):
    k = isqrt(5*n*n//2)
    return min(abs(2*j*j-5*n*n) for j in (k,k+1))


def ceiling(n):
    u = max(delta(n),n*(0,1,2,1)[n%4])
    if n>=5 and n%4:
        u = min(u, (2 if n%4==2 else 3)*n)
    return u


def check_small_exclusions():
    """The finite arithmetic in the four-piece reduction, no geometry search."""
    for n in range(3,101):
        u = ceiling(n)
        lo,hi = 6*n*n-3*u,6*n*n+3*u
        assert 4*n*n<lo and u*u<10*n*n and 4*n-1>u
        assert (u-2)**2<2*lo
        b = (u-1-2*n)//2
        if b>=1:
            assert b<=n-2
            # The maximum in the long direction changes at l=n+b.
            l = min(2*n-2-b,n+b)
            assert 4*(2*b*l-(l-n)**2)<lo
        p = (6*n-3-u+3)//4
        assert 8*(n-1)*(n-p-1)<lo
        for s in range(n+1,(3*n)//2+1):
            if lo<=4*s*s<=hi and s%3:
                assert 4*n-(2*s+1)//3>u


def first_true(l,r,condition):
    """First integer in [l,r] satisfying an increasing predicate, or r+1."""
    r += 1
    while l<r:
        mid = (l+r)//2
        if condition(mid):
            r = mid
        else:
            l = mid+1
    return l


def straight(poly,lo,hi,split_both=False):
    """All singletons that can occur at a straight split. If both sides
    must pass the area test, return an unordered split just once."""
    total = area(poly)
    if split_both:
        lo,hi = max(lo,total-hi),min(hi,total-lo)
    else:
        hi = min(hi,total-2*lo)
    if hi<lo:
        return
    for i in range(3):
        left = min(p[i] for p in poly)+1
        right = max(p[i] for p in poly)-1
        for sign in ((-1,) if split_both else (-1,1)):
            # Search by -sign*level, in increasing order of retained area.
            a,b = (left,right) if sign==-1 else (-right,-left)
            def piece(t):
                return clip(poly,i,-sign*t,sign)
            t = first_true(a,b,lambda z:area(piece(z))>=lo)
            while t<=b:
                part = piece(t)
                if area(part)>hi:
                    break
                rest = clip(poly,i,-sign*t,-sign)
                if split_both or area(rest)<=2*hi:
                    yield part,rest
                t += 1


def y_split(poly,point):
    return tuple(clip(clip(poly,i,point[i]),(i+1)%3,point[(i+1)%3],-1)
                 for i in range(3))


def y_apices(n,k,u,lo,hi):
    h = 2*n-k
    if n<128:
        for v in range(1-n,h):
            for p in range(max(1-n,1-n-v),min(n,n-v)):
                yield p,v,-p-v
        return
    L = n+h
    def g(x):
        # The numerator of 2x G(x).
        return 2*x**3-4*L*x*x+4*n*(n-k)*x+3*L*n*n
    x = first_true((74*n+99)//100,n,lambda z:g(z)<=6*u*z)
    while x<=n and g(x)>=-6*u*x:
        for P in range((lo+2*x-1)//(2*x),hi//(2*x)+1):
            p,v = n-P,x-n
            if 0<p<-v and h-v-p<n:
                yield p,v,-v-p
        x += 1


def four(n):
    """Return exact D4(n), one labelled witness and a count of candidates."""
    if n<2:
        raise ValueError("There is no admissible four-piece partition at n=1.")
    H = board(n)
    u = ceiling(n)
    lo,hi = (6*n*n-3*u+3)//4,(6*n*n+3*u)//4
    best = u+1
    result = None
    examined = 0
    def consider(name,pcs):
        nonlocal best,result,examined
        examined += 1
        sizes = [area(p) for p in pcs]
        if min(sizes)<lo or max(sizes)>hi or max(sizes)-min(sizes)>=best:
            return
        value = score(pcs)
        if value is not None:
            assert sum(sizes)==6*n*n
            result = {'form':name,'areas':sizes,'pieces':pcs}
            best = value

    # A central chord with two pieces on each side.
    upper,lower = split(H,1,0)
    left = list(straight(upper,lo,hi,True))
    right = list(straight(lower,lo,hi,True))
    for a in left:
        for b in right:
            consider('central',a+b)

    # A cap with three pieces on the other side.
    start = max(n+1,1+isqrt(n*n+lo-1))
    stop = min(2*n-1,isqrt(n*n+hi))
    for k in range(start,stop+1):
        cap,R = split(H,1,2*n-k)
        for part,Q in straight(R,lo,hi):
            for a,b in straight(Q,lo,hi,True):
                consider('cap+cuts',(cap,part,a,b))
        for point in y_apices(n,k,u,lo,hi):
            consider('cap+Y',(cap,*y_split(R,point)))
    # At n=2 the sharp lower bound 4 is independently checked by check_cells.py.
    assert result is not None and best<=u
    result['examined'] = examined
    return best,result


if __name__=='__main__':
    import sys,json
    check_small_exclusions()
    for n in map(int,sys.argv[1:] or [2,5,12,15,24,95,456,10**12]):
        d4,w = four(n)
        print(json.dumps({'n':n,'D3':three_count(n)[0] if n>=4 else 2*n+2,
                          'D4':d4,**w}))
