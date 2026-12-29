import re,subprocess,itertools
s0=open('build/try/pq.cpp').read()
P={'conv':'struct P4 { Cp* p; inline operator Cp*() const { return p; } };','get':'struct P4 { Cp* p; inline operator Cp*() { return p; } };','ref':'struct P4 { Cp* p; inline operator Cp* const&() const { return p; } };','plain':''}
C={'c0':'(&c)->r2 != 0 ? &g : 0','c1':'c.r2 ? &g : 0','c2':'(Cp*)c.r2 ? (Bc*)&g : (Bc*)0','c3':'c.r2 != 0 ? &g : (Fb*)0'}
import sys
for pn,pd in P.items():
  for cn,cc in C.items():
   for bl in ('','{ Cp* z = c.r2; if (z) new (&g) Fb(bg, c.cap2); }','if (c.r2 != 0) { Fb* q = new (&g) Fb(bg, c.cap2); }'):
    s=s0.replace('(&c)->r2 != 0 ? &g : 0',cc)
    if pd: s=s.replace('struct Cm {',pd+' struct Cm {',1).replace('Cp* r2;','P4 r2;')
    if bl: s=s.replace('if (c.r2) new (&g) Fb(bg, c.cap2);',bl)
    open('build/try/pr.cpp','w').write(s)
    r=[subprocess.run('python3 tools/try.py build/try/pr.cpp -O3 -fno-strict-aliasing -fno-exceptions %s | tail -1'%x,shell=True,capture_output=True,text=True).stdout.strip()[-20:] for x in ('','-fno-tree-dominator-opts')]
    print(pn,cn,bl[:12],r)
