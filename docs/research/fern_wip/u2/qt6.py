exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
for ty in ('Nd*','u32'):
 N=lambda x: x if ty=='Nd*' else '((Nd*)%s)'%x
 for t36 in ('u32','void*'):
  h='struct Nd { u32 m_0, m_4; %s m_8; %s m_12; char z[20]; %s m_36; }; struct Tr { u32 z[2]; u32 m_8; %s m_12; %s m_16; u32 m_20; %s* m_24; };\n'%(ty,ty,t36,ty,ty,ty)
  T,H='t->m_12','t->m_16'
  for st in ('u32 n = t->m_8; t->m_12 = (%s)n; ((Nd*)n)->m_8 = 0;'%ty,'u32 n = t->m_8; Nd* w = (Nd*)n; t->m_12 = (%s)w; w->m_8 = 0;'%ty,'u32 n = t->m_8; Nd* w = (Nd*)n; w->m_8 = 0; t->m_12 = (%s)w;'%ty):
   for sl in ('%s* q = &t->m_24[t->m_20]; if (*q) %s->m_12 = T; *q = T;'%(ty,N('(*q)')),'%s* q = &t->m_24[t->m_20]; %s o = *q; if (o) %s->m_12 = T; *q = T;'%(ty,ty,N('o')),'%s& q = t->m_24[t->m_20]; if (q) %s->m_12 = T; q = T;'%(ty,N('q'))):
    p=st+' %s->m_12 = 0; %s->m_36 = 0; if (H) { %s->m_8 = T; %s->m_12 = H; } '%(N('T'),N('T'),N('H'),N('T'))
    for tl in ('t->m_20++; H = T;','H = T; t->m_20++;'): O.append((h,(p+sl+' '+tl+' return n;').replace('T;','t->m_12;').replace('(T)','(t->m_12)').replace('T-','t->m_12-').replace('H','t->m_16').replace(')T',')t->m_12')))
    O.append((h,(p+sl.replace('t->m_20]','t->m_20++]',1)+' H = T; return n;').replace('T;','t->m_12;').replace('T-','t->m_12-').replace('H','t->m_16').replace(')T',')t->m_12')))
A('00b6b934','Tr* t','P2Tr',O,'u32',900)
