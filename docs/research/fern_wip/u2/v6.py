import sys,os;sys.argv=['x','1','1']
import re
exec(open(os.environ['S']+'/u2/v5.py').read().split('P=ThreadPool')[0])
c=dict(B0)
def g(t):
    i,(a,k,s)=t; r=compf('8insert_nE',i,s,['-O2']); return a,k,bat.sc(T[a],r[1])
J=[]
for a,v in FL:
    s=src(c,a,v)
    for k in range(0,24): J.append((a,k,s.replace('template <class T> struct Vec {',''.join('struct pad%d_;\n'%x for x in range(k))+'template <class T> struct Vec {',1)))
R=ThreadPool(4).map(g,list(enumerate(J)))
for a,v in FL: print(a,[x[2] for x in R if x[0]==a])
