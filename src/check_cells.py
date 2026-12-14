"""Independent finite checks on elementary triangle sets, without the area window.
Uses Roldan v1, Theorem 1 and Proposition 7.1 for n>=3. For n=2 it also
enumerates every convex slab intersection and searches exact covers.
"""
from itertools import product, permutations, combinations
from functools import lru_cache
import sys
import hexagon as h

SYMS = [(s,idx) for s in [-1,1] for idx in permutations(range(3))]


class Cells:
    def __init__(self,n):
        self.n = n
        # Each centroid has coordinates congruent to 1 or 2 modulo 3
        # when the three cube coordinates are multiplied by 3.
        self.points = [(x,y,-x-y) for x in range(-3*n+1,3*n) if x%3
                       for y in range(-3*n+x%3,3*n,3) if abs(x+y)<3*n]
        assert len(self.points)==6*n*n
        self.all = (1<<len(self.points))-1
        self.levels = range(1-n,n)
        self.lt = {(i,u):sum(1<<j for j,c in enumerate(self.points) if c[i]<3*u)
                   for i in range(3) for u in self.levels}
        self.gt = {k:self.all^mask for k,mask in self.lt.items()}
        self.cuts = list(self.lt.values())
        self.apices = [(x,y,-x-y) for x,y in product(self.levels,repeat=2) if abs(x+y)<n]
        self.best = {}
        self.orbits = set()
        self.counts = {}
        self.shape = lru_cache(None)(self._shape)

    def selected(self,p):
        while p:
            b=p&-p
            yield self.points[b.bit_length()-1]
            p ^= b

    def _shape(self,p):
        # Normalize actual point clouds; no polygon vertices or Euclidean distances.
        points = list(self.selected(p))
        def transform(s,idx):
            pts = sorted((s*u[idx[0]],s*u[idx[1]]) for u in points)
            a,b = pts[0]
            return tuple((x-a,y-b) for x,y in pts)
        return min(transform(*sym) for sym in SYMS)

    def orbit(self,pcs):
        sets = [list(self.selected(p)) for p in pcs]
        def rot(s,idx):
            return tuple(sorted(tuple(sorted((s*u[idx[0]],s*u[idx[1]]) for u in c))
                                for c in sets))
        return min(rot(*sym) for sym in SYMS)

    def mask_for_polygon(self,p):
        # For convex lattice polygons, the six support inequalities suffice.
        m=self.all
        for i in range(3):
            a,b = min(v[i] for v in p),max(v[i] for v in p)
            assert -self.n<=a<b<=self.n
            if a>-self.n:
                m &= self.gt[i,a]
            if b<self.n:
                m &= self.lt[i,b]
        return m

    def check_witness(self,pcs,defect):
        bits = tuple(self.mask_for_polygon(p) for p in pcs)
        assert sum(b.bit_count() for b in bits)==6*self.n**2
        assert all(not (a&b) for a,b in combinations(bits,2))
        assert len({self.shape(p) for p in bits})==len(bits)
        sizes = [b.bit_count() for b in bits]
        assert max(sizes)-min(sizes)==defect
        return bits

    def consider(self,pcs):
        if not all(pcs):
            return
        r=len(pcs)
        self.counts[r]=self.counts.get(r,0)+1
        sizes=[x.bit_count() for x in pcs]
        d=max(sizes)-min(sizes)
        old=self.best.get(r,6*self.n**2)
        if d>old or (r==4 and d==old):
            return
        if any(sizes[i]==sizes[j] and self.shape(pcs[i])==self.shape(pcs[j])
               for i,j in combinations(range(r),2)):
            return
        self.best[r]=d
        if r==3:
            if d<old:
                self.orbits.clear()
            self.orbits.add(self.orbit(pcs))

    def wedges(self,pt):
        return tuple(self.gt[i,pt[i]]&self.lt[j,pt[j]] for i,j in [(0,1),(1,2),(2,0)])

    def bisect(self,p):
        for m in self.cuts:
            a = p&m
            if a and a!=p:
                yield a,p^a

    def search(self):
        for v in self.levels:
            cap,rest = self.gt[1,v],self.lt[1,v]
            for a,b in self.bisect(rest):
                self.consider((cap,a,b))
                for c,d in self.bisect(cap):
                    self.consider((a,b,c,d))
                for fixed,other in ((a,b),(b,a)):
                    for c,d in self.bisect(other):
                        self.consider((cap,fixed,c,d))
            for pt in self.apices:
                if pt[1]<v:
                    self.consider((cap,*(p&rest for p in self.wedges(pt))))
        for pt in self.apices:
            wedges = self.wedges(pt)
            self.consider(wedges)
            # Y with a T on a ray; cutting any one sector suffices.
            for i,p in enumerate(wedges):
                for a,b in self.bisect(p):
                    self.consider((a,b,wedges[i-1],wedges[i-2]))
            # Two Y junctions with the segment in the direction (1,0,-1).
            p,q,z=pt
            for j in range(1,min(self.n-p,self.n+z)):
                a=self.lt[0,p]&self.gt[2,z]
                b=self.gt[0,p+j]&self.lt[2,z-j]
                r=self.all^(a|b)
                self.consider((a,b,r&self.lt[1,q],r&self.gt[1,q]))
        # Three T junctions. Reverse cyclic orientation is obtained by reflection.
        for pt in product(self.levels,repeat=3):
            s=-sum(pt)
            if s>0 and max(pt)+s<self.n:
                a,b,c=self.wedges(pt)
                # The wedges here are xi >= ri, xj <= rj; the complement
                # is the central triangle since no point can satisfy all xi < ri.
                self.consider((a,b,c,self.all^(a|b|c)))

    def n2_cover(self):
        assert self.n==2
        # Every possible convex piece is cut out by six bounding grid lines.
        candidates={self.all}
        for cut in self.cuts:
            candidates |= {p&m for p in candidates for m in (cut,self.all^cut)}
        masks = [p for p in candidates if p and p!=self.all]
        by_cell=[[p for p in masks if p>>j&1] for j in range(24)]
        def covers(left,chosen):
            if len(chosen)==3:
                if left in candidates and left:
                    self.consider((*chosen,left))
                return
            if not left:
                return
            for p in by_cell[(left&-left).bit_length()-1]:
                if p&left==p:
                    covers(left^p,chosen+(p,))
        covers(self.all,())
        return self.best[4]


def checks(limit=24):
    c=Cells(2)
    assert c.n2_cover()==4
    print("n=2 full cover:",c.counts[4],"covers, D4=4")
    total3=total4=0
    for n in range(2,limit+1):
        c=Cells(n)
        c.search()
        d,w = h.four(n)
        c.check_witness(w['pieces'],d)
        assert d==c.best[4],(n,d,c.best)
        if n<4:
            assert (c.best[3],len(c.orbits))==(2*n+2,n-1)
        if n>=4:
            v,classes=h.three(n)
            found = {c.orbit(c.check_witness(pcs,v)) for pcs in classes.values()}
            assert v==c.best[3] and len(found)==len(classes) and found==c.orbits,(n,v,c.best)
            assert h.three_count(n)[:2]==(v,len(found))
        total3+=c.counts[3]
        total4+=c.counts[4]
        print(n,c.best[3],len(c.orbits),c.best[4],w['form'],flush=True)
        c.shape.cache_clear()
    print("Cell enumeration with repetitions:",total3,total4)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Run without -O.")
    checks(int(sys.argv[1]) if len(sys.argv)>1 else 24)
