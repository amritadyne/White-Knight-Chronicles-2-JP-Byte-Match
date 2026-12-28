import os,sys; sys.path.insert(0,os.environ['S'])
from go import *
s=open('src/game/o3_00b23cfc.cpp').read().split('// as')[0].replace('00b23cfc','00b23e40').replace('f48, f52;','f48, f52, f56;')
A='void i1() volatile {  } void i2() volatile {  } void i3() volatile { f36 = 0; f52 = 0; f40 = 0; f44 = 0; f48 = 0; }'
F=[36,56,40,44,48,52]
J=[]
def w(o): return ' '.join('f%d = 0;'%x for x in o)
for o in (F,F[1:]+F[:1]):
 for vo in range(4):
  for lv in range(5):
   for bs in range(3):
    for cb in range(3):
     V=['volatile' if vo&1 else '','volatile' if vo&2 else '']
     d='void i1() %s {} void z() %s { %s }'%(V[0],V[1],w(o[cb:]))
     c=w(o[:cb])+' i1(); z();'
     x=s.replace(A,d).replace('i1(); i2(); i3();',c)
     # extra levels between
     pre=''; b='B0_00b23e40'
     for k in range(lv):
        pre+='struct M%d_ : %s { M%d_() {} virtual ~M%d_() {} };\n'%(k,b,k,k); b='M%d_'%k
     x=x.replace('struct Cv_00b23e40 : B0_00b23e40 {',pre+'struct Cv_00b23e40 : %s {'%b)
     if bs==1: x=x.replace('int f10, f14; Ar','int f10, f14; void q() volatile {} Ar').replace(': f10(0), f14(0) {}',': f10(0), f14(0) { q(); }')
     if bs==2: x=x.replace('struct Cv_00b23e40 : ','struct Mm { int f36; Mm() : f36(0) {} };\nstruct Cv_00b23e40 : ').replace('{ int f36, f40','{ int f36; int f40')
     J.append((x,(o[0],vo,lv,bs,cb)))
T=bat.target('00b23e40')
R=run('00b23e40','_ZN11Cv_00b23e40C1Ev',J,['-O3'],1)
seen={}
for r in R:
    if r[0] not in seen: seen[r[0]]=r; print(r)
