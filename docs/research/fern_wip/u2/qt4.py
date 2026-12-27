exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
for f in ('u32 a; char* b;','char* a; u32 b;','u32 a, b;','char* a; char* b;'):
 for al in ('char* p = (char*)(((u32)m_40 + 7) & ~7); m_40 = p + n; return p;','u32 p = ((u32)m_40 + 7) & ~7; m_40 = (char*)p + n; return (char*)p;','u32 p = ((u32)m_40 + 7) & ~7; m_40 = (char*)(p + n); return (char*)p;'):
  h='struct V4 { %s }; struct Nd { char z[16]; u32 m_16; V4* m_20; }; struct Tr { u32 z[4]; char* m_16; u32 y[5]; char* m_40; char* al(u32 n) { if (!m_40) m_40 = m_16; %s } };\n'%(f,al)
  for lp in ('p->m_20[i].a = 0; p->m_20[i].b = 0;','p->m_20[i].b = 0; p->m_20[i].a = 0;','q[i].a = 0; q[i].b = 0;'):
   O.append((h,'if (n == 0) return; p->m_16 = n; V4* q = (V4*)t->al(n * 8); p->m_20 = q; for (u32 i = 0; i < n; i++) { %s }'%lp))
   O.append((h,'if (n == 0) return; p->m_16 = n; p->m_20 = (V4*)t->al(n * 8); V4* q = p->m_20; for (u32 i = 0; i < n; i++) { %s }'%lp))
A('00b6ba78','Tr* t, Nd* p, u32 n','P2TrP2Ndj',O,'void',700)
O=[]
for al in ('char* p = (char*)(((u32)m_40 + 15) & ~15); m_40 = p + n; return p;','u32 p = ((u32)m_40 + 15) & ~15; m_40 = (char*)p + n; return (char*)p;'):
 for f in ('u32 m_0; char* m_4; u32 m_8, m_12;','char* m_0; char* m_4; u32 m_8, m_12;'):
  ft='u32' if f[0]=='u' else 'char*'
  h='struct Nd { %s }; struct Tr { u32 z[4]; char* m_16; u32 m_20, m_24; %s m_28; u32 m_32; Nd* m_36; char* m_40; char* al(u32 n) { if (!m_40) m_40 = m_16; %s } };\n'%(f,ft,al)
  for st in itertools.permutations(('p->m_8 = t->m_32;','p->m_0 = t->m_28;')):
   for b in ('Nd* p = (Nd*)t->al(sizeof(Nd)); t->m_36 = p; %s p->m_4 = t->al(t->m_32 * 4 + 5);','Nd* p = (Nd*)t->al(sizeof(Nd)); t->m_36 = p; %s char* q = t->al(t->m_32 * 4 + 5); p->m_4 = q;','Nd* p = t->m_36 = (Nd*)t->al(sizeof(Nd)); %s p->m_4 = t->al(4 * t->m_32 + 5);','t->m_36 = (Nd*)t->al(sizeof(Nd)); Nd* p = t->m_36; %s p->m_4 = t->al(4 * t->m_32 + 5);','Nd* p = (Nd*)t->al(16); u32 n = t->m_32; t->m_36 = p; %s p->m_4 = t->al(t->m_32 * 4 + 5);','t->m_36 = (Nd*)t->al(sizeof(Nd)); %s t->m_36->m_4 = t->al(4 * t->m_32 + 5);'):
    s1=' '.join(st)
    if 'p->m_4' not in b.replace('m_36->m_4',''): s1=s1.replace('p->','t->m_36->')
    O.append((h,b%s1))
A('00b6b9e4','Tr* t','P2Tr',O,'void',900)
O=[]
for ot in ('u32','void*','char*'):
 h='struct Nd { u32 m_0, m_4; Nd* m_8; Nd* m_12; char z[20]; %s m_36; }; struct Tr { u32 z[2]; u32 m_8; %s m_12; %s m_16; u32 m_20; %s* m_24; };\n'%(('u32' if ot=='u32' else 'void*'),'Nd*','Nd*','Nd*')
 for sl in ('Nd** q = &t->m_24[t->m_20]; if (*q) (*q)->m_12 = t->m_12; *q = t->m_12;','Nd** q = &t->m_24[t->m_20]; Nd* o = *q; if (o) o->m_12 = t->m_12; *q = t->m_12;','Nd*& q = t->m_24[t->m_20]; if (q) q->m_12 = t->m_12; q = t->m_12;'):
  for st in ('u32 n = t->m_8; Nd* w = (Nd*)n; t->m_12 = w; w->m_8 = 0;','u32 n = t->m_8; t->m_12 = (Nd*)n; ((Nd*)n)->m_8 = 0;','t->m_12 = (Nd*)t->m_8; u32 n = t->m_8; t->m_12->m_8 = 0;'):
    p=st+' t->m_12->m_12 = 0; t->m_12->m_36 = 0; if (t->m_16) { t->m_16->m_8 = t->m_12; t->m_12->m_12 = t->m_16; } '
    for tl in ('t->m_20++; t->m_16 = t->m_12;','t->m_16 = t->m_12; t->m_20++;'): O.append((h,p+sl+' '+tl+' return (void*)n;'))
    O.append((h,p+sl.replace('t->m_20]','t->m_20++]',1)+' t->m_16 = t->m_12; return (void*)n;'))
A('00b6b934','Tr* t','P2Tr',O,'void*',900)
