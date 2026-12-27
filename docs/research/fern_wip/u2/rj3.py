from rf1 import *
import itertools
A='00b31d7c'; s=open(S+'/tym/p26_00b31d7c.cpp').read(); V=[]
s=s.replace('u16* m_4;','u32 m_4;').replace('char* m_40','Bk* m_40')
i=s.index('u32 n = 0, t = 0;'); j=s.index(' return n; }')
ST='o->a = b->m_0; o->c = b->m_12; b->m_28 -= d; b->m_0 = e; o->b = b->m_4; b->m_4 = e - h->m_8 + h->m_4; o->d = e - o->a; o++; p->m_32 = e; t += d; n++; '
S2='o->a = b->m_0; b->m_28 -= d; o->c = b->m_12; o->b = b->m_4; b->m_0 = e; b->m_4 = e - h->m_8 + h->m_4; o->d = e - o->a; o++; p->m_32 = e; t += d; n++; '
S3='o->a = b->m_0; o->b = b->m_4; o->c = b->m_12; b->m_28 -= d; b->m_0 = e; b->m_4 = e - h->m_8 + h->m_4; o->d = e - o->a; o++; p->m_32 = e; t += d; n++; '
for st in (ST,S2,S3):
 for lp in ('for (Bk* p = h->m_24; p; p = p->m_36) { Bk* b = p->m_36; if (!b || n >= k) break; if (mx && mx <= t) break; CO }',
  'for (Bk* p = h->m_24; p; p = p->m_36) { Bk* b = p->m_36; if (!b) break; if (n >= k) break; if (mx && mx <= t) break; CO }',
  'Bk* p = h->m_24; while (p) { Bk* b = p->m_36; if (!b || n >= k || (mx && mx <= t)) break; CO p = p->m_36; }',
  'Bk* p = h->m_24; do { Bk* b = p->m_36; if (!b || n >= k || (mx && mx <= t)) break; CO p = p->m_36; } while (p);'):
  for co in ('u32 e = p->m_28; u32 r = e % b->m_8; if (r) e += b->m_8 - r; if (e < p->m_32 && e != b->m_0) { u32 d = b->m_0 - e; MV }','u32 e = p->m_28; u32 r = e % b->m_8; if (r) e += b->m_8 - r; if (e < p->m_32) { u32 q = b->m_0; if (e != q) { u32 d = q - e; MV } }'):
   V.append(s[:i]+'u32 n = 0, t = 0; '+lp.replace('CO',co).replace('MV',st)+s[j:])
try2(A,V,1300)
