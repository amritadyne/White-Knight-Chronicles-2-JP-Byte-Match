import sys; WR9=sys.argv[1:]; sys.argv=['x','1']
from qgo import *
a,k,n=WR9[0],eval(WR9[1]),int(WR9[2]); s=src(a,k,n); r=comp(9999,s); T=bat.target(a); print(a,bat.sc(T,r[1]),len(T),len(r[1])); bat.show(a,r[1],5000)
