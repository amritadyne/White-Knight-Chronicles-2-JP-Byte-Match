exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
h='struct Nd { u32 m_0, m_4; Nd* m_8; Nd* m_12; char z[20]; TT m_36; }; struct Tr { u32 z[2]; Nd* m_8; Nd* m_12; Nd* m_16; u32 m_20; Nd** m_24; };\n'
for tt in ('u32','void*'):
 l='if (t->m_16) { t->m_16->m_8 = t->m_12; t->m_12->m_12 = t->m_16; }'
 for sl in ('Nd** q = &t->m_24[t->m_20]; if (*q) (*q)->m_12 = t->m_12; *q = t->m_12;','Nd** q = &t->m_24[t->m_20]; Nd* o = *q; if (o) o->m_12 = t->m_12; *q = t->m_12;','Nd*& q = t->m_24[t->m_20]; if (q) q->m_12 = t->m_12; q = t->m_12;','if (t->m_24[t->m_20]) t->m_24[t->m_20]->m_12 = t->m_12; t->m_24[t->m_20] = t->m_12;'):
  for st in ('Nd* n = t->m_8; t->m_12 = n; n->m_8 = 0;','Nd* n = t->m_8; t->m_12 = n; t->m_12->m_8 = 0;','Nd* n = t->m_12 = t->m_8; n->m_8 = 0;','t->m_12 = t->m_8; Nd* n = t->m_12; n->m_8 = 0;'):
    p=st+' t->m_12->m_12 = 0; t->m_12->m_36 = 0; '+l+' '
    for tl in ('t->m_20++; t->m_16 = t->m_12;','t->m_16 = t->m_12; t->m_20++;'): O.append((h.replace('TT',tt),p+sl+' '+tl+' return n;'))
    O.append((h.replace('TT',tt),p+sl.replace('t->m_20]','t->m_20++]',1)+' t->m_16 = t->m_12; return n;'))
A('00b6b934','Tr* t','P2Tr',O,'Nd*',700)
O=[]
for al in ('if (m_40 == 0) m_40 = m_16; u32 p = (m_40 + 15) & ~15; m_40 = p + n; return p;','if (!m_40) m_40 = m_16; m_40 = (m_40 + 15) & ~15; u32 p = m_40; m_40 += n; return p;','if (!m_40) m_40 = m_16; u32 p = (m_40 + 15) & ~15; m_40 = p; m_40 += n; return p;'):
  h='struct Nd { u32 m_0, m_4, m_8, m_12; }; struct Tr { u32 z[4]; u32 m_16, m_20, m_24, m_28, m_32; Nd* m_36; u32 m_40; u32 al(u32 n) { %s } };\n'%al
  for b in ('t->m_36 = (Nd*)t->al(16); t->m_36->m_8 = t->m_32; t->m_36->m_0 = t->m_28; t->m_36->m_4 = t->al(t->m_32 * 4 + 5);','Nd* p = (Nd*)t->al(sizeof(Nd)); t->m_36 = p; p->m_8 = t->m_32; p->m_0 = t->m_28; p->m_4 = t->al(t->m_32 * 4 + 5);','Nd* p = t->m_36 = (Nd*)t->al(sizeof(Nd)); p->m_0 = t->m_28; p->m_8 = t->m_32; p->m_4 = t->al(t->m_32 * 4 + 5);','Nd* p = (Nd*)t->al(sizeof(Nd)); t->m_36 = p; p->m_8 = t->m_32; p->m_0 = t->m_28; u32 q = t->al(t->m_32 * 4 + 5); p->m_4 = q;'):
   O.append((h,b))
A('00b6b9e4','Tr* t','P2Tr',O,'void',900)
O=[]
for v in ('struct V4 { u32 a, b; };','struct V4 { void* a; u32 b; };','struct V4 { u32 a; void* b; };','struct V4 { u32 a, b; V4() : a(0), b(0) {} };'):
 for al in ('if (!m_40) m_40 = m_16; u32 p = (m_40 + 7) & ~7; m_40 = p + n; return p;','if (m_40 == 0) m_40 = m_16; u32 p = (m_40 + 7) & ~7; m_40 = p + n; return p;'):
  h=v+' struct Nd { char z[16]; u32 m_16; V4* m_20; }; struct Tr { u32 z[4]; u32 m_16; u32 y[5]; u32 m_40; u32 al(u32 n) { %s } };\n'%al
  for lp in ('for (u32 i = 0; i < n; i++) { p->m_20[i].a = 0; p->m_20[i].b = 0; }','V4* q = p->m_20; for (u32 i = 0; i < n; i++) { q[i].a = 0; q[i].b = 0; }','V4* q = p->m_20; for (u32 i = n; i; i--, q++) { q->a = 0; q->b = 0; }','V4* q = p->m_20; u32 i = n; do { q->a = 0; q->b = 0; q++; } while (--i);'):
   for g in ('if (n == 0) return;','if (!n) return;'):
    O.append((h,g+' p->m_16 = n; p->m_20 = (V4*)t->al(n * 8); '+lp)); 
    O.append((h.replace('struct Nd','static inline void* operator new[](unsigned int, void* p) { return p; }\nstruct Nd') if 0 else h,g+' p->m_16 = n; V4* q0 = (V4*)t->al(n * sizeof(V4)); p->m_20 = q0; '+lp.replace('= p->m_20;','= q0;').replace('p->m_20[','q0[')))
A('00b6ba78','Tr* t, Nd* p, u32 n','P2TrP2Ndj',O,'void',700)
