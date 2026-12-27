from rf1 import *
import subprocess,itertools
s0=open(S+'/u2/rk6.py').read(); exec(s0[s0.index("h='''"):s0.index("for nt in")])
V=[]
for bb in ('u8','bool'):
 for ci in ('{ m_52 = 0; m_56 = 0; m_32 = 0; m_36 = 0; m_44 = 0; m_48 = 0; }',': m_32(0), m_36(0), m_44(0), m_48(0), m_52(0), m_56(0) {}'):
  for u in ('Sb* f0(u32 i) { return g_01550498_.b + i; } ',):
   for ob in ('Al ga; Al2 gb;\nGm g_01550498_;\n',):
    V.append(h.replace('NT','').replace('N2','').replace('CI',ci).replace('BB',bb)+'extern Gm g_01550498_;\n'+u+'\n'+ob+'Zr* u1() { return &St<1>::v; } Zr* u2() { return &St<2>::v; }\n// as ._Z41__static_initialization_and_destruction_0ii 00b2efd8\n')
for i,v in enumerate(V):
  fn='build/try/qx_i%d.cpp'%i; open(fn,'w').write(v)
  for fl in ('-O2','-O3'):
    o=subprocess.run(['python3','tools/try.py',fn,fl],capture_output=True,text=True).stdout; print(i,fl,[l for l in o.split('\n') if '00b2efd8' in l][:1])
