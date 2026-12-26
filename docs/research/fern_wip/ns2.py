import ns1; from ns1 import *
F.clear()
IN0='static inline void cinit(Cs* c) { %s%s }\n'
IN1='static inline void minit(u32* m) { %s }\nstatic inline void vinit(u32* c, u32 m) { %s }\nstatic inline void cinit(Cs* c) { minit(&c->mx); vinit(&c->cv, c->mx); }\n'
DI='static inline void cdone(Cs* c) { sc1(c->mx, 101); sc1(c->cv, 106); }\n'
m0=MI.replace('KF','ma.k = 0; ma.f = 0;').replace('g.','c->'); c0=CI.replace('CF','ca.k = 0; ca.f = 0;').replace('g.','c->')
m1=MI.replace('KF','ma.k = 0; ma.f = 0;').replace('&g.mx','m'); c1=CI.replace('CF','ca.k = 0; ca.f = 0;').replace('&g.cv','c').replace('g.mx','m')
for df in ('','__asm__("lbl_01551208")'):
 for sh in SH[:2]:
  for inn in (IN0%(m0,c0),IN1%(m1,c1)):
   for dt in (DT,DT.replace('sc1(g.mx, 101); sc1(g.cv, 106);','cdone(&g.c);')):
    s=H2.replace('DEF',df).replace('struct Gg { u32 z0; u32 cv, mx;','struct Cs { u32 cv, mx; };\n'+inn+DI+'struct Gg { u32 z0; Cs c;')+'void f(int a0, int a1) { %s }'%sh.replace('CT',CT+'cinit(&g.c); '+GU[0]).replace('DT',dt.replace('g.mx','g.c.mx').replace('g.cv','g.c.cv'))
    C('00b7a798','ii',s)
if __name__=='__main__': par('00b7a798',F['00b7a798'],90)
