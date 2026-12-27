#include "wkc2.h"
struct Sb; extern "C" { void fn_0105b108(void*); void fn_0105b068(void*); void fn_00b2f4a0(Sb*); extern u32 g_01550498_[]; }
struct Sb { u32 z[3]; u32 m_12; int m_16; void ad() { fn_0105b108(g_01550498_); m_16++; fn_0105b068(g_01550498_); } };
struct Rf { Sb* p; Rf() : p(0) {} ~Rf() { if (p) { fn_00b2f4a0(p); p = 0; } } void set(Sb* q) { p = q; if (q) q->ad(); } u32 sz() const volatile { return p->m_12; } void ass(volatile Rf& o) { if ((void*)this != (void*)&o) { if (p) { fn_00b2f4a0(p); p = 0; } Sb* q = o.p; p = q; if (q) q->ad(); } } };
struct Rg { u32 cur; volatile u32 beg; u32 end; };
struct Bs { Rg g; mutable u32 m_12; Rf r; u32 gb() const { return g.beg; } void sm(u32 v) { m_12 = v; } void up() const { m_12 = g.beg; } void s1(u32 b, u32 e) { g.beg = b; g.end = e; g.cur = b; } void st( Rf& s, u32 off, u32 n); Bs( Rf& s, u32 off, u32 n); };
inline void Bs::st( Rf& s, u32 off, u32 n) { u32 z = s.sz(); if (z > off) { if (!n) n = z - off; u32 e = n + off; if (z < e) { __asm__ volatile ("tw 31,1,1"); return; } r.ass(s); g.beg = off; g.cur = off; g.end = e; up(); } }
Bs::Bs( Rf& s, u32 off, u32 n) { st(s, off, n); }
// as ._ZN2BsC1ER2Rfjj 00b2f978
