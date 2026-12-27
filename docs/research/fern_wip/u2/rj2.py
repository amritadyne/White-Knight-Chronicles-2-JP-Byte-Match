from rf1 import *
A='00b31d7c'; V=[]
h='''#include "wkc2.h"
struct Qi { u32 a, b, c, d; };
struct Bk { u32 m_0, m_4; u16 m_8, m_10; u32 m_12, m_16, m_20, m_24, m_28, m_32; Bk* m_36; Bk* m_40; };
struct Hp { u32 m_0, m_4, m_8, m_12, m_16, m_20; Bk* m_24; };
'''
MV='o->a = b->m_0; b->m_28 -= d; o->b = b->m_4; o->c = b->m_12; b->m_0 = e; b->m_4 = e - h->m_8 + h->m_4; o->d = e - o->a; o++; p->m_32 = e; t += d; n++; '
CO=['u32 e = p->m_28; u32 r = e % b->m_8; if (r) e += b->m_8 - r; if (e < p->m_32) { u32 d = b->m_0 - e; if (d) { MV } } ','u32 e = p->m_28; u32 r = e % b->m_8; if (r) e = e + (b->m_8 - r); if (p->m_32 > e && b->m_0 != e) { u32 d = b->m_0 - e; MV } ']
LP=['u32 n = 0, t = 0; for (Bk* p = h->m_24; p->m_36; p = p->m_36) { if (n >= k) break; if (mx && mx <= t) break; Bk* b = p->m_36; CO } return n;','u32 n = 0, t = 0; Bk* p = h->m_24; for (; p->m_36 && n < k && (mx == 0 || mx > t); p = p->m_36) { Bk* b = p->m_36; CO } return n;','Bk* p = h->m_24; u32 n = 0, t = 0; for (Bk* b = p->m_36; b && n < k && (!mx || mx > t); b = p->m_36) { CO p = b; } return n;',
'u32 n = 0, t = 0; for (Bk* p = h->m_24; p->m_36 && n < k; p = p->m_36) { Bk* b = p->m_36; if (mx && mx <= t) break; CO } return n;',
'u32 n = 0, t = 0; Bk* p = h->m_24; while (p->m_36) { if (n >= k) break; Bk* b = p->m_36; if (mx && t >= mx) break; CO p = p->m_36; } return n;']
for l in LP:
 for c in CO:
  for m in ('o->a = b->m_0; t += d; o->c = b->m_12; n++; o->b = b->m_4; b->m_0 = e; b->m_28 -= d; b->m_4 = e - h->m_8 + h->m_4; o->d = e - o->a; o++; p->m_32 = e; ','o->a = b->m_0; o->b = b->m_4; o->c = b->m_12; b->m_0 = e; b->m_28 -= d; b->m_4 = e - h->m_8 + h->m_4; o->d = e - o->a; o++; p->m_32 = e; t += d; n++; ',MV,MV.replace('u32 d','u32 d').replace('t += d; n++;','n++; t += d;'),'o->a = b->m_0; t += d; n++; o->c = b->m_12; b->m_28 -= d; o->b = b->m_4; b->m_0 = e; b->m_4 = e - h->m_8 + h->m_4; o->d = e - o->a; o++; p->m_32 = e; '):
   for g in ('if (!o || !k || !h->m_24) return 0; ','if (!o) return 0; if (!k) return 0; if (!h->m_24) return 0; '):
    V.append(h+'u32 f(Hp* h, Qi* o, u32 k, u32 mx) { '+g+l.replace('CO',c).replace('MV',m)+' }\n// as ._Z1fP2HpP2Qijj 00b31d7c\n')
try2(A,V,1800)
