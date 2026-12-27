import os
s=open(os.environ['S']+'/u2/p2.py').read()
s=s.replace("int m_24; char y[4]; char m_28[4216]","int m_24; char m_28[4216]").replace('g_015305b8_[1] = 0; g_015305b8_[0] = 0;','g_015305b8_[0] = 0; g_015305b8_[1] = 0;').replace('g_015305b8_[1] = r; g_015305b8_[0] = r;','g_015305b8_[0] = r; g_015305b8_[1] = r;')
exec(s[:s.index("# 338e0")])
exec(s[s.index("# 2cec4"):])
O=[]
exec(s[s.index("h='struct Tq"):s.index("O=[]\nB='if (!r)")])
for b in ('if (!q) { r->m_4 = 3; return 3; } if (!q->m_0) { r->m_4 = 29; return 29; } if (!g_01531688_[0]) { r->m_4 = 22; return 22; } if (!q->m_4) goto one; { u32 e = stub_00a2f624(q->m_4, &n); r->m_4 = e; if (e) return e; if (!n) return e; stub_00a33634(q, r); return r->m_4; } one: r->m_4 = 1; return 1;','if (!q) return r->m_4 = 3; if (!q->m_0) return r->m_4 = 29; if (!g_01531688_[0]) return r->m_4 = 22; if (!q->m_4) goto one; r->m_4 = stub_00a2f624(q->m_4, &n); if (r->m_4 == 0 && n) stub_00a33634(q, r); out: return r->m_4; one: r->m_4 = 1; goto out;','if (!q) return r->m_4 = 3; if (!q->m_0) return r->m_4 = 29; if (!g_01531688_[0]) return r->m_4 = 22; u32 k = q->m_4; if (k != 0) { r->m_4 = stub_00a2f624(k, &n); if (r->m_4) return r->m_4; if (!n) return r->m_4; stub_00a33634(q, r); return r->m_4; } return r->m_4 = 1;'):
 for B1 in ('if (!r) return 3; int n = 0; r->m_0 = 1; r->m_4 = 25; ','if (!r) return 3; int n = 0; r->m_4 = 25; r->m_0 = 1; ','int n; if (!r) return 3; n = 0; r->m_0 = 1; r->m_4 = 25; '): O.append((h,B1+b))
A('00a338e0','Tq* q, Rs* r','P2TqP2Rs',O,'u32',900)
exec(s[s.index("# 341d0"):s.index("O=[]\nfor b in ('Gw* g")])
O=[]
for pt in ('u16','int'):
 hh_=h.replace('int (*m_8)(u32, u16,','int (*m_8)(u32, %s,'%pt)
 a='id' if pt=='u16' else '(u16)id'
 for x in ('if (on) { Nd* n = c->m_0[k]; if (!n) return; if (!n->m_32) return; } stub_00a34114(stub_00a2fe9c(), c, k, a, b);','if (on) { Nd* n = c->m_0[k]; if (!n) return; if (!n->m_32) return; stub_00a34114(stub_00a2fe9c(), c, k, a, b); } else stub_00a34114(stub_00a2fe9c(), c, k, a, b);'):
  O.append((hh_,'Gw* g = g_01531664_; if (!g) return; if (g->m_8(c->m_1100, %s, g_014313c0_ + 12, g_014313c0_ + 20)) return; u16 k = id; '%a+x))
  O.append((hh_.replace('static void','static inline void in(int id, void* a, void* b, int on, Cx* c);\nstatic void',1)+'static inline void in(u16 k, void* a, void* b, int on, Cx* c) { %s }\n'%x,'Gw* g = g_01531664_; if (!g) return; if (g->m_8(c->m_1100, %s, g_014313c0_ + 12, g_014313c0_ + 20)) return; in(id, a, b, on, c);'%a))
A('00a341d0','int id, void* a, void* b, int on, Cx* c','iPvS_iP2Cx',[(a.replace('static inline void in(int id, void* a, void* b, int on, Cx* c);\n',''),b) for a,b in O],'void',900)
