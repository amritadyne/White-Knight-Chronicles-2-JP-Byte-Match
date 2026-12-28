import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
b=open(S+'/w51.cpp').read(); J=[(b,'b')]; L=' for (int i = 0; i < 2; ++i) ;'
i=b.index('::endw() {'); H=b[:i]; T=b[i:]
def v(n,*ab):
  t=T
  for u,w in ab: assert u in t,(n,u); t=t.replace(u,w)
  J.append((H+t,n))
import re
for m in re.finditer(r'[;{}](?= )',T): J.append((H+T[:m.end()]+L+T[m.end():],('L',T[max(0,m.end()-18):m.end()])))
v('gt',('0 < n && n != fn','n != 0 && n != fn'))
v('w',('for (;;)','while (wr)')); v('w1',('for (;;)','while (true)'))
v('dow',('for (;;) {','do {'),('return false; } } }','return false; } } while (true); }'))
v('ifs',('if (cvt == 0 || !wr) return true;','if (cvt == 0) return true; if (!wr) return true;'))
v('else',('if (cvt == 0 || !wr) return true;','if (cvt == 0 || !wr) return true; else {'),('return false; } } }','return false; } } } }'))
v('elif',('if (!wr) return true; if (n == 0)','if (!wr) return true; else if (n == 0)'))
v('ord',('case 3: return true;\n    default: return false;','default: return false; case 3: return true;'))
v('ifch',('switch (cvt->','int q = cvt->'),('st, &*s.my(), &*s.my() + s.size(), d)) {','st, &*s.my(), &*s.my() + s.size(), d); switch (q) {'))
v('cont',('s.appendx(8, 0); break; }','s.appendx(8, 0); continue; }'))
v('inc',('Bs<char> s(8, 0);','const int k = 8; Bs<char> s(k, 0);'),('s.appendx(8, 0)','s.appendx(k, 0)'))
s='_ZN11Fb_010264c0IcE4endwEv'
r=run('010264c0',s,J,['-O2']); print([(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in r]); open(S+'/w52.cpp','w').write(J[r[0][2]][0])
