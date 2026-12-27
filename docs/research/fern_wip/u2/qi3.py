exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='''extern "C" { u32 fn_00b2e4dc(u32, u32); void fn_00b2e380(void*, u32); void fn_00bc8580(void*, const void*, u32); }
struct Ar { u16* p; u32 n; void c() { if (p) fn_00b2e380(p, n * 2); p = 0; n = 0; } void a(u32 m) { if (m) { p = (u16*)fn_00b2e4dc(m * 2, 16); n = m; } } void rs(u32 m) { RS } void set(const void* s, int m) { rs(m); fn_00bc8580(p, s, m * 2); } };
struct Tt { char z[16]; int m_16; int m_20; int m_24; Ar m_28; };
'''
for rs in ('if (m == n) return; c(); a(m);','if (m != n) { c(); if (m) { p = (u16*)fn_00b2e4dc(m * 2, 16); n = m; } }','if (m != n) { c(); if (m != 0) { n = m; p = (u16*)fn_00b2e4dc(m * 2, 16); } }'):
 for b in ('if (k != 1) return; p->m_16 = a; p->m_20 = k; p->m_24 = n; p->m_28.set(s, n);','if (k == 1) { p->m_20 = k; p->m_24 = n; p->m_16 = a; p->m_28.set(s, n); }','if (k != 1) return; p->m_20 = 1; p->m_24 = n; p->m_16 = a; p->m_28.set(s, n);','if (k != 1) return; p->m_20 = k; p->m_24 = n; p->m_16 = a; p->m_28.rs(n); fn_00bc8580(p->m_28.p, s, n * 2);','if (k != 1) return; p->m_20 = k; p->m_24 = n; p->m_16 = a; p->m_28.rs(p->m_24); fn_00bc8580(p->m_28.p, s, n * 2);'):
  O.append((h.replace('RS',rs),b))
A('00b0be08','Tt* p, int a, const void* s, int n, s64 k','P2TtiPKvix',O,'void',900)
