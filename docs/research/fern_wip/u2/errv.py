import sys; A_=sys.argv[1:]; sys.argv=['x','1']
from fz import *
f,ax,nm=setup(A_[0]); g=wrap(ext(f)); import swd
for l in open(S+'/b5_00bf1610.txt'):
    k_=ast.literal_eval(l); s=g(k_+(0,)*(len(ax)+9-len(k_)))
    if s: r=compf(nm,1,s,['-O2']); print(r if isinstance(r,str) else len(r[1]),swd.ERR[-1:]); open(S+'/ev.cpp','w').write(s); break
