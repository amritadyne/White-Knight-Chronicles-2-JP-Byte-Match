exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='''struct E8 { u16 a, b, c, d; };
extern "C" { u32 fn_00b2e4dc(u32, u32); void fn_00b2e380(CV, u32); void fn_00bc8580(CV, CC, u32); }
struct Vt { u32 m_0, m_4; TT m_8; GR PB };
struct Ow { char z[12]; Vt m_12; };
'''
GR={0:'void g(u32 n) { if (m_0 > n) return; E8* q = (E8*)fn_00b2e4dc(n * 8, 16); fn_00bc8580(q, m_8, m_4 * 8); if (m_8) fn_00b2e380(m_8, m_0 * 8); m_8 = q; m_0 = n; }',
1:'bool g(u32 n) { if (n < m_0) return false; E8* q = (E8*)fn_00b2e4dc(n * 8, 16); fn_00bc8580(q, m_8, m_4 * 8); if (m_8) fn_00b2e380(m_8, m_0 * 8); m_8 = q; m_0 = n; return true; }'}
PB={0:'void p(const E8& e) { if (m_4 >= m_0) { g(m_4 + 4); if (m_4 >= m_0) return; } E8* q = m_8 + m_4; if (q) *q = e; m_4++; }',
1:'void p(u16 a, u16 b, u16 c, u16 d) { if (m_4 < m_0) { E8* q = m_8 + m_4; if (q) { q->a = a; q->d = d; q->c = c; q->b = b; } m_4++; } else { g(m_4 + 4); if (m_4 < m_0) { E8* q = m_8 + m_4; if (q) { q->a = a; q->d = d; q->c = c; q->b = b; } m_4++; } } }',
2:'void p(u16 a, u16 b, u16 c, u16 d) { if (m_4 >= m_0) { u32 n = m_4 + 4; if (m_0 > n) return; E8* q = (E8*)fn_00b2e4dc(n * 8, 16); fn_00bc8580(q, m_8, m_4 * 8); if (m_8) fn_00b2e380(m_8, m_0 * 8); m_8 = q; m_0 = n; if (m_4 >= n) return; } E8* q = m_8 + m_4; if (q) { q->a = a; q->d = d; q->c = c; q->b = b; } m_4++; }'}
# placement new form
nw='inline void* operator new(__SIZE_TYPE__, void* p) { return p; }\n'
for gk,g in GR.items():
 for pk,p in PB.items():
  for fx in (0,1):
   hh=h.replace('GR',g).replace('PB',p).replace('CV','void*').replace('CC','const void*').replace('TT','E8*')
   if pk==0:
     if fx: hh=nw+hh.replace('if (q) *q = e;','new (q) E8(e);')
     O.append((hh,'E8 e; e.a = a; e.b = b; e.c = c; e.d = d; p->m_12.p(e);')); O.append((hh.replace('struct E8 { u16 a, b, c, d; };','struct E8 { u16 a, b, c, d; E8(u16 x, u16 y, u16 z, u16 w) : a(x), b(y), c(z), d(w) {} };'),'p->m_12.p(E8(a, b, c, d));'))
   elif not fx: O.append((hh,'p->m_12.p(a, b, c, d);'))
A('00b0bc8c','Ow* p, u16 a, u16 b, u16 c, u16 d','P2Owtttt',O,'void',900)
