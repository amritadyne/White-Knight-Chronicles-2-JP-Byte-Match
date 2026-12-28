import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n907 import *
def rt(T0,T1): return rp(('static inline const Mb_A& uf0_A','static inline const %s& uf0_A'%T0),('return *(const Mb_A*)pf;\n}\nstruct Mw','return *(const %s*)pf;\n}\nstruct Mw'%T0),('extern "C" const Mb_A& uf1_A','extern "C" const %s& uf1_A'%T1))
M1='struct M1_A : Mb_A { int x[11]; };\n'
RR={'0':rp(),'mp':rt('Mp_A','Mb_A'),'mpp':rt('Mp_A','Mp_A'),'fc':rt('Fc_A','Fc_A'),'m1':ap(rt('Mp_A','M1_A'),rp(('extern Id id_A;',M1+'extern Id id_A;')))}
SEL={'0':0,'1':1,'2':2,'3':3}
OLD='  const Mb_A* p;\n  if (i) p = &uf1_A(io.getloc()); else p = &uf0_A(io.getloc());'
S2={'s0':rp(),'z':rp(('  const Mb_A* p;\n','  const Mb_A* p = 0;\n')),'t':rp((OLD,'  const Mb_A* p = i ? (const Mb_A*)&uf1_A(io.getloc()) : &uf0_A(io.getloc());')),
'l':rp((OLD,'  const Mb_A* p;\n  if (i) { const Mb_A* q = &uf1_A(io.getloc()); p = q; } else { const Mb_A* q = &uf0_A(io.getloc()); p = q; }')),
'r':rp((OLD,'  const Mb_A& pr = i ? (const Mb_A&)uf1_A(io.getloc()) : (const Mb_A&)uf0_A(io.getloc()); const Mb_A* p = &pr;')),
'c':rp((OLD,'  const Mb_A* p;\n  if (i) p = (const Mb_A*)&(const char&)uf1_A(io.getloc()); else p = (const Mb_A*)&(const char&)uf0_A(io.getloc());'))}
if __name__=='__main__':
  J=[(base(RR[a],S2[b]),a+b) for a in RR for b in S2]
  r=run(NA,YR,J,['-O2']); print([x[:2] for x in r]); open(S+'/w_pm.cpp','w').write(J[r[0][2]][0])
