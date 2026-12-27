#include "wkc2.h"
struct Sb_00b2f5a8; extern "C" { void fn_0105b108(void*); void fn_0105b068(void*); static void __attribute__((noinline)) stub_00b2f4a0(Sb_00b2f5a8*) { __asm__ volatile ("" : : : "memory"); } extern u32 g_01550498_[]; }
struct Sb_00b2f5a8 { u32 z[3]; u32 m_12; int m_16; void ad() { fn_0105b108(g_01550498_); m_16++; fn_0105b068(g_01550498_); } };
struct Rf_00b2f5a8 { Sb_00b2f5a8* p; Rf_00b2f5a8() : p(0) {} ~Rf_00b2f5a8() { if (p) { stub_00b2f4a0(p); p = 0; } } void set(Sb_00b2f5a8* q) { p = q; if (q) q->ad(); } u32 sz() const volatile { return p->m_12; } void ass(volatile Rf_00b2f5a8& o) { if ((u32)this != (u32)&o) { if (p) { stub_00b2f4a0(p); p = 0; } Sb_00b2f5a8* q = o.p; p = q; if (q) q->ad(); } } };
struct Rg_00b2f5a8 { u32 cur; volatile u32 beg; u32 end; };
struct Bs_00b2f5a8 { Rg_00b2f5a8 g; mutable u32 m_12; Rf_00b2f5a8 r; u32 gb() const { return g.beg; } void sm(u32 v) { m_12 = v; } void up() const { m_12 = g.beg; } void s1(u32 b, u32 e) { g.beg = b; g.end = e; g.cur = b; } void st( Rf_00b2f5a8& s, u32 off, u32 n); Bs_00b2f5a8( Rf_00b2f5a8& s, u32 off, u32 n); };
void Bs_00b2f5a8::st( Rf_00b2f5a8& s, u32 off, u32 n) { u32 z = s.p->m_12; if (off < z) { if (!n) n = z - off; u32 e = n + off; if (z < e) { __asm__ volatile ("tw 31,1,1"); return; } r.ass(s); g.beg = off; g.cur = off; g.end = e; up(); } }
// as ._ZN11Bs_00b2f5a82stER11Rf_00b2f5a8jj 00b2f5a8
