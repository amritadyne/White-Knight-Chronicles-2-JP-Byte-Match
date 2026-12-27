from rf1 import *
import tryd
s0=open(S+'/u2/rk6.py').read(); exec(s0[s0.index("h='''"):s0.index("for nt in")])
V=[]
for nt in ('',' throw()'):
 for n3 in ('',' throw()'):
  for bb in ('u8','bool'):
   for ci in ('{ m_52 = 0; m_56 = 0; m_32 = 0; m_36 = 0; m_44 = 0; m_48 = 0; }',': m_52(0), m_56(0) { m_32 = 0; m_36 = 0; m_44 = 0; m_48 = 0; }'):
    V.append(h.replace('NT',nt).replace('N2','').replace('fn_00b31fa8(void*)','fn_00b31fa8(void*)'+n3).replace('CI',ci).replace('BB',bb)+'extern Gm g_01550498_;\nSb* f0(u32 i) { return g_01550498_.b + i; }\nAl ga; Al2 gb;\nGm g_01550498_;\nZr* u1() { return &St<1>::v; } Zr* u2() { return &St<2>::v; }\n// as ._Z41__static_initialization_and_destruction_0ii 00b2efd8\n')
r=tryd.score('00b2efd8',V); print([x[0] for x in r]); i=min(range(len(r)),key=lambda i:r[i][0]); print(i,'; '.join(r[i][1])[:2500]); open(S+'/u2/efd8.cpp','w').write(V[i])
