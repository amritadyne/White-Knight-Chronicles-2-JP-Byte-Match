from alt import *
o=open(S+'/u2/yt6.py').read(); 
s=src('00abf6c4')
D=re.search(r'struct Sl \{.*?\n',s)[0]
D2='struct Bk { int m_4, m_8, m_12; u8 m_16; int m_20, m_24, m_28; }; struct Ky { u8 k; int a, b, c, d; }; '
L=[]
E='p->m_396[i].'
C='Em_0 && Em_4 == a && Em_20 == b && Em_24 == c && Em_28 == d && Em_16 == k'
I='struct Fn { };\nstatic inline Sl* fnd(Da* p, int k, int a, int b, int c, int d) { for (int i = 0; i < 2; i++) { if (%s) return &p->m_396[i]; } return 0; }\nstatic inline int fni(Da* p, int k, int a, int b, int c, int d) { for (int i = 0; i < 2; i++) { if (%s) return i; } return -1; }\n'%((C.replace('Em_',E+'m_'),)*2)
for x in ('for (;;) { Sl* e = fnd(p, k, a, b, c, d); if (!e) return 0; if (e->m_12 == 0) { e->m_8++; return e->m_0; } W }','Sl* e; while ((e = fnd(p, k, a, b, c, d)) != 0) { if (!e->m_12) { e->m_8++; return e->m_0; } W } return 0;','for (;;) { int i = fni(p, k, a, b, c, d); if (i < 0) return 0; Sl* e = &p->m_396[i]; if (e->m_12 == 0) { e->m_8++; return e->m_0; } W }',
 'l: for (int i = 0; i < 2; i++) { if (%s) { if (p->m_396[i].m_12) { W goto l; } p->m_396[i].m_8++; return p->m_396[i].m_0; } } return 0;'%C.replace('Em_',E+'m_')):
 L.append('void* f(Da* p, int k, int a, int b, int c, int d) { %s }'%x.replace('W','fn_00ae00d0(p->m_368, p->m_328, 0);'))
V=[]
for l in L:
  t=re.sub(r'\nvoid\* f\(.*',lambda m:'\n'+I+l,s); V.append(t)
  V.append(t.replace('u8 m_16;','u8 m_16;').replace('int m_8; int m_12; u8 m_16; int m_20','int m_8; int m_12; u8 m_16; int m_20'))
print(D[:200]); run('00abf6c4',V,1100)
