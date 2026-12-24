import sys,os,itertools,re
import nh5; from nh5 import *
Z=[body(s) for l,s in F['00b84464']]
F.clear()
from mam import main
P=[]
for z in Z:
  if 'u32 h = h0' in z : continue
  for m in (0,1,2):
    t=z.replace('u32 w140, n, w148','Cx* w140; u32 n; u32 w148').replace('init(u32 a, u32 i)','init(Cx* a, u32 i)').replace('struct H { u32 w0;','struct H { Cx* w0;').replace('H(u32 x)','H(Cx* x)').replace('u32 x)','Cx* x)').replace('struct Df {','struct Cx;\nstruct Df {',1).replace('struct Df;','struct Cx;\nstruct Df;',1)
    if m==1: t=t.replace('u32 n; u32 w148','u32 n; int w148')
    if m==2: t=t.replace('w148(0)','w148(0), n(0)')
    P.append(t)
A=[p for p in P if 'void f(' in p]; B=[p for p in P if 'void f(' not in p]
C('00b84464','PvP2Cx',*A); i=len(A)
C('00b84464','X',*B)
F['00b84464'][i:]=[(l,re.sub(r'// as \S+','// as ._ZN1HC1EP2Cx',s)) for l,s in F['00b84464'][i:]]
if __name__=='__main__': main()
