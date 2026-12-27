exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
SC='extern "C" int fn_00bc97a0(const char*, const char*);\n'
EQ=['if (!b) return !a; return a && fn_00bc97a0(a, b) == 0;','if (b == 0) return a == 0; if (a == 0) return false; return fn_00bc97a0(a, b) == 0;','if (b) { if (!a) return false; return fn_00bc97a0(a, b) == 0; } return !a;','return b ? a && fn_00bc97a0(a, b) == 0 : !a;','return (!a && !b) || (a && b && fn_00bc97a0(a, b) == 0);','return (!b && !a) || (a && b && fn_00bc97a0(a, b) == 0);','if (!a && !b) return true; if (!a || !b) return false; return fn_00bc97a0(a, b) == 0;','if (!b && !a) return true; if (!b || !a) return false; return fn_00bc97a0(a, b) == 0;','if (!b) { if (!a) return true; } else if (a) { if (fn_00bc97a0(a, b) == 0) return true; } return false;','if (!b) { if (!a) return true; return false; } if (a) { return fn_00bc97a0(a, b) == 0; } return false;']
for a,off in (('00b20f0c',40),('00b212f8',28)):
 O=[]
 h=SC+'struct It { char z[12]; const char* m_12; }; struct Ar { u32 m_0; u32 m_4; It** m_8; It** b() { return m_8; } It** e() { return m_8 + m_4; } }; struct Da { char z[%d]; Ar m; };\nstatic inline bool eq(const char* a, const char* b) { EQ }\n'%off
 for e in EQ:
  for lp in ('for (It** i = m.b(), **e = m.e(); i != e; ++i) { It* t = *i; if (eq(t->m_12, s)) return t; } return 0;','for (It** i = m.b(), **e = m.e(); i != e; ) { It* t = *i++; if (eq(t->m_12, s)) return t; } return 0;'):
   O.append((h.replace('EQ',e),'Ar& m = p->m; '+lp))
 A(a,'Da* p, const char* s','P2DaPKc',O,'It*',500)
O=[]
h=SC+'struct It { u32 a; const char* m_4; u32 b[3]; }; struct Ar { u32 m_0; int m_4; It* m_8; }; struct Da { char z[16]; Ar m; }; struct H2 { int p; H2() : p(0) {} H2(int x) : p(x) {} H2(const H2& o) : p(o.p) {} };\nstatic inline bool eq(const char* a, const char* b) { EQ }\nstatic inline int fi(const Ar& m, const char* s) { for (int i = 0; i != m.m_4; i++) if (eq(m.m_8[i].m_4, s)) return i; return 0; }\nstatic inline int fj(const Ar& m, const char* s) { int n = m.m_4; It* t = m.m_8; for (int i = 0; i != n; i++, t++) if (eq(t->m_4, s)) return i; return 0; }\nstatic inline int fk(const Ar& m, const char* s) { int n = m.m_4; It* t = m.m_8; for (int i = 0; i != n; i++) if (eq(t[i].m_4, s)) return i; return 0; }\n'
for e in EQ:
  H=h.replace('EQ',e)
  for b in ('return H2(fi(p->m, s));','return H2(fj(p->m, s));','return H2(fk(p->m, s));','const Ar& m = p->m; int n = m.m_4; It* t = m.m_8; for (int i = 0; i != n; i++) if (eq(t[i].m_4, s)) return H2(i); return H2(0);','const Ar& m = p->m; for (int i = 0; i != m.m_4; i++) if (eq(m.m_8[i].m_4, s)) return H2(i); return H2(0);'): O.append((H,b))
A('00b21564','Da* p, const char* s','P2DaPKc',O,'H2',900)
