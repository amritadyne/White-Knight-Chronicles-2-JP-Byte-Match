import sys;ST=eval(sys.argv[1]);sys.argv=['x','1','1']
from vax import *
import re,difflib
def nr(t): return [re.sub(r'\br([4-9]|[12]\d|3[01])\b','r',re.sub(r'-?\d+\(r1\)','(r1)',x)) for x in t]
T=bat.target('00c38a88'); B=dict((k,0) for k in AX); B.update(ST)
def f(t):
    i,(k,v)=t; c=dict(B); c[k]=v; n=len(ERR); r=compf('8insert_nE',i,ins(c),['-O2'])
    if r=='x': return k,v,'ERR',ERR[-1][-160:]
    N=nr(r[1]);M=nr(T); d=sum(max(b-a,f-e) for g,a,b,e,f in difflib.SequenceMatcher(None,M,N,autojunk=False).get_opcodes() if g!='equal')
    return k,v,d,bat.sc(T,r[1])
L=[(k,v) for k in AX if k!='site' for v in range(len(AX[k]))]
o=ThreadPool(4).map(f,list(enumerate(L)))
for k in AX: print(k,[(x[1],x[2],x[3] if x[2]!='ERR' else '') for x in o if x[0]==k])
print([x for x in o if x[2]=='ERR'][:3])
