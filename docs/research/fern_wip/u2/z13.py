exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
P1='struct Pm { s8 b[6]; }; struct Pt { char z[56]; Pm m_56[16]; u32 m_152, m_156; }%s; struct Ev { int a, m_4, m_8, m_12; };\n'
P2='struct Pt { char z[56]; s8 b[96]; u32 m_152, m_156; }%s; struct Ev { int a, m_4, m_8, m_12; };\n'
O=[]
c0s=['int q = 0; if (v > -1) { q = v; if (v > 3) q = 3; } v = q;','v = v < 0 ? 0 : v > 3 ? 3 : v;','if (v < 0) v = 0; else if (v > 3) v = 3;']
c1s=['v = v < 0 ? 0 : v;','int q = v; if (v < 0) q = 0; v = q;','if (v < 0) v = 0;']
for al in ('',' __attribute__((aligned(16)))'):
 for h,st in ((P1,'p->m_56[c].b[k] = v;'),(P2,'p->b[c * 6 + k] = v;')):
  for i in range(3):
   for j in range(3):
    if i!=j and i+j!=3: continue
    O.append((h%al,'int c = e->m_4; int k = e->m_8; int v = e->m_12; switch (k) { case 0: { %s break; } case 1: { %s break; } case 2: case 3: case 4: p->m_152 |= 1 << c; if (v == 127) v = -128; break; case 5: p->m_156 |= 1 << c; if (v == 127) v = -128; break; } %s'%(c0s[i],c1s[j],st)))
G('00a835bc','Pt* p, const Ev* e','P2PtPK2Ev',O,w=1200)
sc,D=bat.score('00a835bc',['#include "wkc2.h"\n'+h+'void f(Pt* p, const Ev* e) { %s }\n// as ._Z1fP2PtPK2Ev 00a835bc\n'%b for h,b in O]); print(sc)
ND='''struct Nd { Nd* m_0; Nd* m_4; int m_8; };
struct Vc : Nd { int m_12; struct Pt* m_16; char z[34]; s8 m_54; char z55; s16 m_56[27]; }; struct Pt { char z[24]; Nd m_24; }; extern "C" { void fn_00a8e368(int, int, int, int); void fn_00a88434(int); }
template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }
'''
O=[]
kf='static inline void ko(Vc* v) { for (int i = 0; i < v->m_54; i++) if (v->m_56[i] >= 0) { fn_00a8e368(v->m_56[i], 3, 0, 0); fn_00a88434(v->m_56[i]); v->m_56[i] = -1; } }\n'
for l1 in ('for (int i = 0; i < v->m_54; i++) if (v->m_56[i] >= 0) { if (!(k && v->m_56[i] == h)) fn_00a8e368(v->m_56[i], 3, 0, 0); fn_00a88434(v->m_56[i]); v->m_56[i] = -1; }','for (int i = 0; i < v->m_54; i++) { int c = v->m_56[i]; if (c >= 0) { if (!k || c != h) fn_00a8e368(c, 3, 0, 0); fn_00a88434(v->m_56[i]); v->m_56[i] = -1; } }'):
 for l2 in ('for (Vc* w = nxt<Vc>(&v->m_16->m_24); w; w = nxt<Vc>(w)) if (w != v && w->m_8 == v->m_8) ko(w);','for (Vc* w = nxt<Vc>(&v->m_16->m_24); w; w = nxt<Vc>(w)) { if (w == v) continue; if (w->m_8 == v->m_8) ko(w); }'):
  O.append((ND+kf,l1+' '+l2))
G('00a85fa8','int h, Vc* v, int k','iP2Vci',O,w=900)
