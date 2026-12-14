"""Optional numerical discovery, not used to verify the theorem."""
import ctypes as ct
import sys, time
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import gmres, LinearOperator

lib = ct.CDLL(str(Path(__file__).with_name("search.so").resolve()))
lib.apply.argtypes = [ct.c_int,ct.c_double,ct.c_double,ct.c_void_p,ct.c_void_p,ct.c_int]
lib.apply.restype = ct.c_double
k=int(sys.argv[1]);z=float(sys.argv[2]);A=float(sys.argv[3])
n=1+k*(k+1)//2;calls=0;t=time.time()
def F(x,check=0):
    global calls
    x=np.ascontiguousarray(x,dtype=float)
    y=np.empty(n)
    grad=lib.apply(k,z,A,x.ctypes.data,y.ctypes.data,check)
    if check: print('maximum gradient',grad)
    calls+=1
    return y
b=F(np.zeros(n))
def f(x):return b-F(x)
op=LinearOperator((n,n),matvec=f,dtype=np.float64)
x,info=gmres(op,b,rtol=1e-11,restart=100,maxiter=3)
y=F(x,1)
print('k',k,'z',z,'A',A,'estimated ratio',6*x[0]/(2+z),'L',x[0],
      'residual',max(abs(y)),'calls',calls,'info',info,'time',time.time()-t,flush=True)
if len(sys.argv)>4:
    np.savetxt(sys.argv[4], np.rint(10**12*x[1:]).astype(np.int64), fmt='%d')
