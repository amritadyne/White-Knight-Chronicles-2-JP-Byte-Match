import subprocess,itertools
Z={'loop':'for (int j = 0; j < 3; j++) e[j * 4 + r] = 0.0f;','lp':'float* p = &e[r]; for (int j = 0; j < 3; j++) { *p = 0.0f; p += 4; }','w':'int j = 0; while (j < 3) { e[j * 4 + r] = 0.0f; ++j; }','man':'e[r] = 0.0f; e[r+4] = 0.0f; e[r+8] = 0.0f;'}
U={'one':'if ((k >> (2 * i)) & 3)','sh':'const int s = (k >> (2 * i)) & 3; if (s != 0)'}
LB='{ p->m_96.zr(i); p->m_144.zr(i); p->m_144.e[i * 5] = 1.0f; q->m_96.zr(i); q->m_144.zr(i); }'
LA='{ p->m_96.zr(i); p->m_144.zr(i); p->m_144.e[i * 5] = 1.0f; }'
n=0
for (zn,z),(un,u),e in itertools.product(Z.items(),U.items(),('if (b) { L1 } else { L0 }','if (!b) { L0 } else { L1 }','if (__builtin_expect(b, 0)) { L1 } else { L0 }')):
  L1='for (int i = 0; i < 3; i++) { %s %s }'%(u,LB); L0='for (int i = 0; i < 3; i++) { %s %s }'%(u,LA)
  c='#include "wkc2.h"\nstruct M3 { float e[12]; void zr(int r) { %s } }; struct Ja { u8 z[96]; M3 m_96, m_144; };\nvoid f(const u8& k, char b, Ja* p, Ja* q) { if (k == 0) return; %s }\n// as ._Z1fRKhcP2JaS2_ 00feb578\n'%(z,e.replace('L1',L1).replace('L0',L0))
  fn='build/try/dd/feb%d.cpp'%n; open(fn,'w').write(c); n+=1
  r=subprocess.run(['python3','tools/try.py',fn,'-d','-O3','-fno-strict-aliasing','-fno-exceptions'],capture_output=True,text=True).stdout.split('\n')
  d=[l for l in r if l.startswith('~')]
  print(zn,un,e[:14],r[0],len(d),len(r))
