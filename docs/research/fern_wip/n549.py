import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run; from hv import *
S='/tmp/claude-0/s/551377546439/scratchpad'; a='0104ebb4'; sy='_Z11fn_%sPK11Co_%sPKcS3_'%(a,a)
P0='''#include "wkc2.h"
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef char E;
extern "C" u32 xfrm_0104ebb4(E* a, const E* b, u32 n, u32 h) __asm__("fn_00bbf840");
struct Co_0104ebb4 { char p[8]; u32 h; };
static inline u32 lxfrm(E* f1, E* l1, const E* f2, const E* l2, const u32& h) {
  %s
  if (l2[-1] != 0) { s.assign(f2, l2); f2 = s.cstr(); }
  %s
}
Bs<E> fn_0104ebb4(const Co_0104ebb4* t, const E* f, const E* l) {
  u32 c; Bs<E> s;
  %s
  s.resize(c);
  return s;
}
'''
X='xfrm_0104ebb4(f1, f2, n1, h)'
D=['u32 c = 0; u32 n1 = l1 - f1; Bs<E> s;','Bs<E> s; u32 c = 0; u32 n1 = l1 - f1;','u32 c = 0; Bs<E> s; u32 n1 = l1 - f1;']
L=['for (;;) { u32 n = %s + 1; c += n; if (n1 < n) %%s u32 m = Tr<E>::len(f2) + 1; if (n1 <= m) %%s f1 += n; f2 += m; n1 -= n; }'%X,
 'u32 n, m; for (; ; f1 += n, f2 += m, n1 -= n) { n = %s + 1; c += n; if (n1 < n) %%s m = Tr<E>::len(f2) + 1; if (n1 <= m) %%s }'%X,
 'for (;;) { u32 n = %s; n++; c += n; if (n1 < n || n1 <= (n_ = Tr<E>::len(f2) + 1)) %%s f1 += n; f2 += n_; n1 -= n; }'%X,
 'while (true) { u32 n = %s + 1; c += n; if (n <= n1) { u32 m = Tr<E>::len(f2) + 1; if (m < n1) { f1 += n; f2 += m; n1 -= n; } else %%s } else %%s }'%X,
 'u32 n, m; do { n = %s + 1; c += n; if (n1 < n) %%s m = Tr<E>::len(f2) + 1; if (m < n1) { f1 += n; f2 += m; n1 -= n; } else %%s } while (true);'%X]
E_=['return c;','break;']
C='lxfrm(s.my(), s.my() + s.size(), f, l, t->h)'
F=['for (c = l - f; 0 < c; ) { s.resize(c); c = %s; if (c <= s.size()) break; }'%C,
 'for (c = l - f; 0 < c; ) { s.resize(c); if ((c = %s) <= s.size()) break; }'%C,
 'for (c = l - f; 0 < c; ) { s.resize(c); if (s.size() >= (c = %s)) break; }'%C,
 'for (c = l - f; 0 < c; ) { s.resize(c); c = %s; if (s.size() >= c) break; }'%C,
 'for (c = l - f; 0 < c; ) { s.resize(c); c = %s; if (s.size() < c) continue; break; }'%C,
 'u32 k; for (c = l - f; 0 < c; ) { s.resize(c); k = %s; c = k; if (k <= s.size()) break; }'%C]
J=[]
for (i,d),(j,x),(k,e),(m,f),o in itertools.product(enumerate(D),enumerate(L),enumerate(E_),enumerate(F),('','l','m','lm')):
  y=x.replace('%s',e)+(' return c;' if k else '')
  if j==2: y='u32 n_; '+y
  s=P0%(d,y,f)
  h=H
  for q in o: h=OPT[q](h)
  J.append((s.replace(inc,h),'%d%d%d%d%s'%(i,j,k,m,o)))
if __name__=="__main__":
  from sh import shape; r=shape(a,sy,J,["-O2"]); print([x for x in r if int(x[1].split(":")[1])>335][:24]); print(r[-1]); open(S+"/cy_%s.cpp"%a,"w").write(J[r[0][2]][0])
