import os,sys; sys.path.insert(0,os.environ['S'])
from go import *
s=open('src/game/o3_00b23cfc.cpp').read().split('// as')[0].replace('00b23cfc','00b23e40').replace('f48, f52;','f48, f52, f56;')
A='void i1() volatile {  } void i2() volatile {  } void i3() volatile { f36 = 0; f52 = 0; f40 = 0; f44 = 0; f48 = 0; }'
st='f36 = 0; f56 = 0; f40 = 0; f44 = 0; f48 = 0; f52 = 0;'.split('; '); J=[]
for n in range(0,14):
  for nest in (0,1):
    for cut in range(0,6):
      for v in ('volatile',):
        a='; '.join(st[:cut])+(';' if cut else ''); b='; '.join(st[cut:])
        d=' '.join('void i%d() %s { %s %s }'%(k,v,a if k==n and cut else '',('i%d();'%(k+1) if nest else '') if k<n else b) if k!=n-1 or nest else 'void i%d() %s { %s }'%(k,v,a) for k in range(1,n+1))
        if n: d=d.replace('{ %s '%a+' '+b if cut else '\0','{ '+b)
        c='((volatile Cv_00b23e40*)this)->z();' if n==0 else ('i1();' if nest else ' '.join('i%d();'%k for k in range(1,n+1)))
        if n==0: d='void z() volatile { %s %s }'%(a,b)
        if n==1 and not nest and cut: continue
        J.append((s.replace(A,d).replace('i1(); i2(); i3();',c),(v,n,nest,cut)))
R=run('00b23e40','_ZN11Cv_00b23e40C1Ev',J,['-O3'],12)
