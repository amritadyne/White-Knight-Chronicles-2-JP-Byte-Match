import sys; AR9=sys.argv[1:]; sys.argv=['x','1']
from swd import *; from concurrent.futures import ThreadPoolExecutor
# dcl.py ADDR FILE FROM TO STEP
a,f,x,y,z=AR9[0],AR9[1],*map(int,AR9[2:5]); T=bat.target(a); s=open(f).read(); H='#include "wkc2.h"\n'; assert H in s
def g(n):
    r=compf('00bd4e7c',n,s.replace(H,H+''.join('extern int d_%d;\n'%i for i in range(n)),1),['-O2']); return (9999 if r=='x' else bat.sc(T,r[1])),n
with ThreadPoolExecutor(4) as ex: Z=sorted(ex.map(g,range(x,y,z)))
from collections import Counter; print(Z[:4],Counter(q[0] for q in Z).most_common(5))
