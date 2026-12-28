import sys; A3=sys.argv[1:]; sys.argv=['x']
from qvec import *
a,op,fo=A3[:3]; n0,n1,ns,m0,m1,ms=map(int,A3[3:9]); main(a,op,fo,[(n,m) for n in range(n0,n1,ns) for m in range(m0,m1,ms)])
