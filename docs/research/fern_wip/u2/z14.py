exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
P1='struct Pm { s8 b[6]; }; struct Pt { char z[56]; Pm m_56[16]; u32 m_152, m_156; }; struct Ev { int a, m_4, m_8, m_12; };\n'
O=[]
C0=['static inline int c0(int v) { int q = 0; if (v > -1) { q = v; if (v > 3) q = 3; } return q; }\n','static inline int c0(int v) { return v < 0 ? 0 : v > 3 ? 3 : v; }\n','static inline int c0(int v) { if (v < 0) return 0; if (v > 3) return 3; return v; }\n','static inline int mn(int v) { return v > 3 ? 3 : v; }\nstatic inline int c0(int v) { return v < 0 ? 0 : mn(v); }\n','static inline int mn(int v) { int q = v; if (v > 3) q = 3; return q; }\nstatic inline int c0(int v) { int q = 0; if (v > -1) q = mn(v); return q; }\n']
C1=['static inline int c1(int v) { return v < 0 ? 0 : v; }\n','static inline int c1(int v) { int q = v; if (v < 0) q = 0; return q; }\n','static inline int c1(int v) { if (v < 0) return 0; return v; }\n']
for a in C0:
 for b in C1:
  for x in ('v = c0(v);','v = v < 0 ? 0 : (v > 3 ? 3 : v);','{ int q = 0; if (v > -1) { int t = v; if (v > 3) t = 3; q = t; } v = q; }'):
   O.append((P1+a+b,'int c = e->m_4; int k = e->m_8; int v = e->m_12; switch (k) { case 0: %s break; case 1: v = c1(v); break; case 2: case 3: case 4: p->m_152 |= 1 << c; if (v == 127) v = -128; break; case 5: p->m_156 |= 1 << c; if (v == 127) v = -128; break; } p->m_56[c].b[k] = v;'%x))
O+=[(h,b.replace('int v = e->m_12;','int w = e->m_12; int v = w;').replace('c0(v)','c0(w)').replace('c1(v)','c1(w)').replace('v < 0','w < 0').replace('v > 3 ? 3 : v','w > 3 ? 3 : w').replace('v == 127','w == 127')) for h,b in O]
G('00a835bc','Pt* p, const Ev* e','P2PtPK2Ev',O,w=1200)
sc,D=bat.score('00a835bc',['#include "wkc2.h"\n'+h+'void f(Pt* p, const Ev* e) { %s }\n// as ._Z1fP2PtPK2Ev 00a835bc\n'%b for h,b in O]); print(sc)
