import os,sys; sys.path.insert(0,os.environ['S'])
from go import *
s=open('src/game/o3_00b23cfc.cpp').read().split('// as')[0].replace('00b23cfc','00b23e40').replace('f48, f52;','f48, f52, f56;')
A='void i1() volatile {  } void i2() volatile {  } void i3() volatile { f36 = 0; f52 = 0; f40 = 0; f44 = 0; f48 = 0; }'
F=[36,56,40,44,48,52]
J=[]
def w(o): return ' '.join('f%d = 0;'%x for x in o)
for r in range(6):
  o=F[r:]+F[:r]
  for n in range(0,5):
    for cut in range(0,6):
      for base in range(3):
        d=' '.join('void i%d() {}'%k for k in range(n))+' void z() { %s }'%w(o[cut:])
        c=w(o[:cut])+' '+' '.join('i%d();'%k for k in range(n))+' z();'
        x=s.replace(A,d).replace('i1(); i2(); i3();',c)
        if base: x=x.replace('int f10, f14; Ar_00b23e40<int> a18; B0_00b23e40() : f10(0), f14(0) {}','int f10, f14; Ar_00b23e40<int> a18; B0_00b23e40() %s {%s}'%((': f10(0), f14(0)',' this->bi(); ')if base==1 else ('',' f10 = 0; f14 = 0; '))+' void bi() {}')
        J.append((x,(r,n,cut,base)))
R=run('00b23e40','_ZN11Cv_00b23e40C1Ev',J,['-O3'],12)
