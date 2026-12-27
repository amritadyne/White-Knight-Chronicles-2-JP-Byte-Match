exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
T='#define TRAP __asm__ volatile ("tw 31,1,1")\n'
SC='extern "C" int fn_00bc97a0(const char*, const char*);\n'
for a,off in (('00b20f0c',40),('00b212f8',28)):
 O=[]
 h=SC+'struct It { char z[12]; const char* m_12; }; struct Ar { u32 m_0; u32 m_4; It** m_8; It** b() { return m_8; } It** e() { return m_8 + m_4; } FI }; struct Da { char z[%d]; Ar m; };\nstatic inline bool eq(const char* a, const char* b) { EQ }\n'%off
 for eq in ('return !a || (b && fn_00bc97a0(a, b) == 0);','if (!a) return true; if (!b) return false; return fn_00bc97a0(a, b) == 0;','if (a == 0 || b == 0) return a == b; return fn_00bc97a0(a, b) == 0;','if (a && b) return fn_00bc97a0(a, b) == 0; return a == b;'):
  for lp in ('for (It** i = m.b(), **e = m.e(); i != e; ++i) { It* t = *i; if (eq(t->m_12, s)) return t; } return 0;','for (It** i = m.b(); i != m.e(); i++) { It* t = *i; if (eq(t->m_12, s)) return t; } return 0;','for (It** i = m.b(), **e = m.e(); i != e; ) { It* t = *i++; if (eq(t->m_12, s)) return t; } return 0;'):
   O.append((h.replace('EQ',eq).replace('FI',''),'Ar& m = p->m; '+lp))
 A(a,'Da* p, const char* s','P2DaPKc',O,'It*',400)
O=[]
h=SC+'struct It { u32 a; const char* m_4; u32 b[3]; }; struct Ar { u32 m_0; int m_4; It* m_8; }; struct Da { char z[16]; Ar m; }; struct Hd { It* p; }; struct H2 { int p; H2() : p(0) {} H2(int x) : p(x) {} };\nstatic inline bool eq(const char* a, const char* b) { EQ }\nstatic inline int fi(const Ar& m, const char* s) { for (int i = 0; i != m.m_4; i++) if (eq(m.m_8[i].m_4, s)) return i; return RR; }\n'
P=[]
for eq in ('if (a == 0 || b == 0) return a == b; return fn_00bc97a0(a, b) == 0;','if (a && b) return fn_00bc97a0(a, b) == 0; return a == b;'):
 for rr in ('0','-1'):
  H=h.replace('EQ',eq).replace('RR',rr)
  O.append((H.replace('H2(int x) : p(x) {}','H2(int x) : p(x) {} H2(const H2& o) : p(o.p) {}'),'return H2(fi(p->m, s));'))
  O.append((H,'int r = fi(p->m, s); return H2(r);'))
  O.append((H.replace('H2(int x) : p(x) {}','H2(int x) : p(x) {} H2(const H2& o) : p(o.p) {}'),'const Ar& m = p->m; for (int i = 0; i != m.m_4; i++) if (eq(m.m_8[i].m_4, s)) return H2(i); return H2(0);'))
A('00b21564','Da* p, const char* s','P2DaPKc',O,'H2',900)
O=[]
c='''switch (b) { case 1: switch (a) { case 0: return 0; case 1: return 1; case 2: return 2; case 3: return 3; case 4: return 4; case 5: return 5; } break; case 3: switch (a) { case 1: return 1; case 2: return 0; } break; case 8: switch (a) { } break; case 10: switch (a) { case 3: return 0; case 4: return 1; case 5: return 2; case 6: return 0; } break; } return -1;'''
