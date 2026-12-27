exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
for ot in ('u32','void*','char*'):
 h='struct Nd { u32 m_0, m_4; Nd* m_8; Nd* m_12; char z[20]; %s m_36; }; struct Tr { u32 z[2]; u32 m_8; union { u32 m_12u; %s m_12; }; %s m_16; u32 m_20; %s* m_24; };\n'%(('u32' if ot=='u32' else 'void*'),'Nd*','Nd*','Nd*')
 for sl in ('Nd** q = &t->m_24[t->m_20]; if (*q) (*q)->m_12 = t->m_12; *q = t->m_12;','Nd** q = &t->m_24[t->m_20]; Nd* o = *q; if (o) o->m_12 = t->m_12; *q = t->m_12;','Nd*& q = t->m_24[t->m_20]; if (q) q->m_12 = t->m_12; q = t->m_12;'):
  for st in ('u32 n = t->m_8; Nd* w = (Nd*)n; t->m_12 = w; w->m_8 = 0;','u32 n = t->m_8; t->m_12u = n; ((Nd*)n)->m_8 = 0;','u32 n = t->m_8; t->m_12 = (Nd*)n; ((Nd*)n)->m_8 = 0;','t->m_12 = (Nd*)t->m_8; u32 n = t->m_8; t->m_12->m_8 = 0;'):
    p=st+' t->m_12->m_12 = 0; t->m_12->m_36 = 0; if (t->m_16) { t->m_16->m_8 = t->m_12; t->m_12->m_12 = t->m_16; } '
    for tl in ('t->m_20++; t->m_16 = t->m_12;','t->m_16 = t->m_12; t->m_20++;'): O.append((h,p+sl+' '+tl+' return n;'))
    O.append((h,p+sl.replace('t->m_20]','t->m_20++]',1)+' t->m_16 = t->m_12; return n;'))
A('00b6b934','Tr* t','P2Tr',O,'u32',900)
