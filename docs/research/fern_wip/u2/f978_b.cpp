#include "wkc2.h"
struct Sb; extern "C" { void fn_0105b108(void*); void fn_0105b068(void*); void fn_00b2f4a0(Sb*); extern u32 g_01550498_[]; }
struct Sb { u32 z[3]; u32 m_12; int m_16; void ad() { fn_0105b108(g_01550498_); m_16++; fn_0105b068(g_01550498_); } };
struct Rf { Sb* p; Rf() : p(0) {} ~Rf() { if (p) { fn_00b2f4a0(p); p = 0; } } u32 sz() const volatile { return p->m_12; } void ass(volatile Rf& o) { if (this != &o) { if (p) { fn_00b2f4a0(p); p = 0; } Sb* q = o.p; p = q; if (q) q->ad(); } } };
struct Rg { u32 cur; volatile u32 beg; u32 end; void set(u32 b, u32 e) { beg = b; cur = b; end = e; } u32 set2(u32 b, u32 e) { beg = b; cur = b; end = e; return beg; } u32 gb() const { return beg; } };
struct Bs { Rg g;  u32 m_12; Rf r; void sm(u32 v) { m_12 = v; } void up() const {  } void w1() { m_12 = g.beg; } void st( Rf& s, u32 off, u32 n); Bs( Rf& s, u32 off, u32 n); };
inline void Bs::st( Rf& s, u32 off, u32 n) { u32 z = s.sz(); if (z > off) { if (!n) n = z - off; u32 e = n + off; if (z < e) { __asm__ volatile ("tw 31,1,1"); return; } r.ass(s); g.set(off, e); sm(g.beg); } }
Bs::Bs( Rf& s, u32 off, u32 n) { st(s, off, n); }
// as ._ZN2BsC1ER2Rfjj 00b2f978
