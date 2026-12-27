from alt import *
s=open(S+'/keep/hz_00a65ee8.cpp').read(); m=re.search(r'(u32|int) m = 0; for \(u16 i = 0; ',s)[0]
run('00a65ee8',[s.replace(m,x) for x in ('u32 m = 0; u16 i; for (i = 0; ','u16 i = 0; u32 m = 0; for (; ','u16 i; u32 m; for (m = 0, i = 0; ','u16 i; u32 m; for (i = 0, m = 0; ')],300)
s=open(S+'/keep/hz_00a61ba4.cpp').read(); m=re.search(r'\n(static inline void lk.*)\n',s)[0]; q=re.search(r'p->m_24 = .*?lk\(.*?\);',s)[0]
V=[]
for t in ('Nd* c = (Nd*)(p + 1); Nd* v = 0; p->m_24 = c; for (int i = 0; i < n; i++) { c->m_0 = v; c->m_4 = 0; if (v) v->m_4 = c; v = c; c = (Nd*)((char*)c + st); }',
 'Nd* c = (Nd*)(p + 1); p->m_24 = c; for (int i = 0; i < n; i++) { Nd* v = i ? (Nd*)((char*)c - st) : 0; c->m_0 = v; c->m_4 = 0; if (v) v->m_4 = c; c = (Nd*)((char*)c + st); }',
 'Nd* c = (Nd*)(p + 1); Nd* v = 0; p->m_24 = c; for (int i = 0; i < n; i++) { c->m_0 = v; c->m_4 = 0; if (v) v->m_4 = c; v = c; c = (Nd*)((char*)(c + 1) + sz); }',
 'Nd* c = (Nd*)(p + 1); Nd* v = 0; p->m_24 = c; int i = 0; while (i < n) { c->m_0 = v; c->m_4 = 0; if (v) v->m_4 = c; v = c; c = (Nd*)((char*)c + sz + 12); i++; }'):
  x=s.replace(m,'\n').replace(q,t); V+= [x, x.replace('p->m_0 = sz','p->m_0 = z2').replace('u32 st =','u32 z2 = sz; u32 st ='),x.replace('sz + 12;','(sz + 12);')]
run('00a61ba4',V,1000)
